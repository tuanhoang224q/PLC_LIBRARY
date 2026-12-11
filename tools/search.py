"""Offline manual search, with physical source-page citations.

python tools/search.py "TON timer" --vendor mitsubishi --family FX5
python tools/search.py "read holding registers" --vendor modbus --json
Plain queries require all words; --fts enables explicit FTS5 syntax.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import sqlite3
import sys
from plclib import ROOT

def clean_snippet(text, tokens, limit=220):
    # FTS uses distinct markers so literal brackets in the manual survive.
    text = text.replace('\x01', '').replace('\x02', '')
    text = re.sub(r'(?m)^\s*#{1,6}\s+', '', text)
    text = re.sub(r'\*\*([^*\n]+)\*\*', r'\1', text)
    text = re.sub(r'(?m)^\s*\|(?:\s*:?-+:?\s*\|)+\s*$', '', text)
    text = re.sub(r'(?m)^\s*\||\|\s*$', '', text)
    text = re.sub(r'(?<=\s)\|(?=\s)', ';', text)
    text = ' '.join(text.split())
    if len(text) <= limit:
        return text
    matches = list(re.finditer(r'\b(?:' + '|'.join(map(re.escape, tokens)) + r')\b', text, re.I)) if tokens else []
    center = (matches[0].start() + matches[0].end()) // 2 if matches else 0
    start = max(0, min(center - limit // 2, len(text) - limit + 2))
    end = min(len(text), start + limit - 2)
    if start and text[start - 1] != ' ':
        boundary = text.find(' ', start, min(end, start + 30))
        if boundary != -1:
            start = boundary + 1
    if end < len(text) and text[end] != ' ':
        boundary = text.rfind(' ', max(start, end - 30), end)
        if boundary != -1:
            end = boundary
    return ('…' if start else '') + text[start:end].strip() + ('…' if end < len(text) else '')

def search(db_path, query, vendor=None, family=None, priority=None, doc_type=None,
           limit=5, fts=False):
    tokens = re.findall(r'\w+', query, flags=re.UNICODE)
    if not tokens:
        return []
    match = query if fts else ' AND '.join('"' + t.replace('"','""') + '"' for t in tokens)
    where, params = ['chunks_fts MATCH ?'], [match]
    for column, value in [('vendor',vendor),('priority',priority),('doc_type',doc_type)]:
        if value:
            where.append(f'lower(d.{column}) = lower(?)'); params.append(value)
    if family:
        where.append('instr(lower(d.family),lower(?)) > 0'); params.append(family)
    sql = '''SELECT c.chunk_id,c.doc_id,d.title,d.source,d.vendor,d.family,d.priority,d.doc_type,
             c.page_start,c.page_end,c.section,
             snippet(chunks_fts,2,char(1),char(2),' … ',48) AS snippet,
             bm25(chunks_fts,0.3,2.0,1.0) AS score
             FROM chunks_fts JOIN chunks c ON c.id=chunks_fts.rowid
             JOIN documents d ON d.doc_id=c.doc_id WHERE ''' + ' AND '.join(where) + ' ORDER BY score,c.chunk_id LIMIT ?'
    params.append(limit)
    with sqlite3.connect(Path(db_path).resolve().as_uri() + '?mode=ro', uri=True) as db:
        db.row_factory = sqlite3.Row
        rows = [dict(row) for row in db.execute(sql, params)]
        for row in rows:
            row['snippet'] = clean_snippet(row['snippet'], tokens)
        return rows

if __name__ == '__main__':
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('query')
    ap.add_argument('--db', type=Path, default=ROOT/'60_index/library.db')
    for name in ['vendor','family','priority','doc-type']:
        ap.add_argument('--'+name)
    ap.add_argument('--limit', type=int, default=5)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--fts', action='store_true')
    args = ap.parse_args()
    if not 1 <= args.limit <= 100:
        ap.error('--limit must be between 1 and 100')
    try:
        results = search(args.db,args.query,args.vendor,args.family,args.priority,args.doc_type,args.limit,args.fts)
    except sqlite3.Error as exc:
        ap.exit(2, f'Search failed: {exc}\nRun tools/index_library.py first; check --fts syntax if enabled.\n')
    if args.json:
        print(json.dumps(results,ensure_ascii=False,indent=2))
    elif not results:
        print('No results. Try fewer terms or broader filters.')
    else:
        for i, row in enumerate(results, 1):
            print(f"{i}. {row['title']} [{row['doc_id']}, page {row['page_start']}]\n"
                  f"   {row['vendor']} | {row['family']} | {row['priority']}\n"
                  f"   {row['section']}\n   {row['snippet']}\n   {row['source']}\n")
