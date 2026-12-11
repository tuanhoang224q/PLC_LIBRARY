"""Build page-cited JSONL chunks and an offline SQLite FTS5 index.

python tools/index_library.py --session S05
python tools/index_library.py --rebuild --session S05
Only CLASSIFIED documents advance to INDEXED; terminal documents are excluded.
"""
from __future__ import annotations
import argparse
import collections
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import sqlite3
import sys
import tempfile
from plclib import ROOT, load_csv, REGISTRY_FIELDS, save_csv, now_utc

VERSION = '1.0'
ACTIVE = {'CLASSIFIED', 'INDEXED', 'STRUCTURED', 'VERIFIED'}
PAGE = re.compile(r'^<!-- page: (\d+) -->\s*$', re.M)
MAX_CHARS = 4500

def pages_from(text):
    marks = list(PAGE.finditer(text))
    return [(int(m.group(1)), text[m.end():marks[i+1].start() if i+1 < len(marks) else len(text)].strip())
            for i, m in enumerate(marks)]

def edge_key(line):
    s = line.strip()
    if not s or len(s) > 160 or any(c in s for c in '|=;{}') or s.startswith(('#', '```')):
        return None
    if re.fullmatch(r'(?:Page\s+)?\d+(?:\s*[-/]\s*\d+)?', s, re.I):
        return '<page-number>'
    return s

def strip_edges(pages):
    counts = collections.Counter()
    for _, body in pages:
        lines = body.splitlines()
        nonempty = [i for i, line in enumerate(lines) if line.strip()]
        edges = nonempty[:2] + nonempty[-2:]
        counts.update({key for i in edges if (key := edge_key(lines[i]))})
    repeated = {k for k, n in counts.items() if n >= max(6, math.ceil(len(pages) * .3))}
    out, removed = [], 0
    for page, body in pages:
        lines = body.splitlines()
        nonempty = [i for i, line in enumerate(lines) if line.strip()]
        edges = set(nonempty[:2] + nonempty[-2:])
        drop = {i for i in edges if edge_key(lines[i]) in repeated}
        removed += len(drop)
        out.append((page, '\n'.join(line for i, line in enumerate(lines) if i not in drop).strip()))
    return out, removed

def section_map(toc, page_count):
    events = collections.defaultdict(list)
    for entry in toc:
        if len(entry) >= 3:
            level, title, page = entry[:3]
            if isinstance(page, int) and isinstance(level, int) and 1 <= page <= page_count:
                events[page].append((level, str(title)))
    stack, result = [], {}
    for page in range(1, page_count + 1):
        for level, title in events[page]:
            stack = [(lev, txt) for lev, txt in stack if lev < level]
            stack.append((level, title))
        result[page] = ' > '.join(title for _, title in stack)
    return result

def split_page(body, section):
    # Prefer Markdown headings and paragraph boundaries; never cross source pages.
    heading, buffer = section, ''
    fenced = False
    for block in re.split(r'\n\s*\n', body):
        block = block.strip()
        if not block:
            continue
        is_heading = not fenced and re.match(r'^#{1,6}\s+\S', block)
        if is_heading:
            if buffer:
                yield heading, buffer
                buffer = ''
            heading = ' > '.join(x for x in (section, block.splitlines()[0].lstrip('# ')) if x)
        if buffer and len(buffer) + len(block) + 2 > MAX_CHARS:
            yield heading, buffer
            buffer = ''
        # Oversized tables/code are split on line boundaries where possible.
        while len(block) > MAX_CHARS:
            cut = block.rfind('\n', 0, MAX_CHARS + 1)
            if cut < MAX_CHARS // 3:
                cut = block.rfind(' ', 0, MAX_CHARS + 1)
            if cut < MAX_CHARS // 3:
                cut = MAX_CHARS
            yield heading, block[:cut].strip()
            block = block[cut:].strip()
        buffer = (buffer + '\n\n' + block).strip()
        if block.count('```') % 2:
            fenced = not fenced
    if buffer:
        yield heading, buffer

def build(root, session='S05', rebuild=False):
    reg_path = root / 'tracking/registry.csv'
    reg = load_csv(reg_path, REGISTRY_FIELDS)
    rows = sorted((r for r in reg if r['status'] in ACTIVE), key=lambda r: r['doc_id'])
    if not rows:
        raise ValueError('No eligible documents')
    fingerprint = hashlib.sha256(VERSION.encode())
    for row in rows:
        fields = {k:v for k,v in row.items() if k not in {'status','session','note'}}
        fingerprint.update(json.dumps(fields, sort_keys=True).encode())
        for ext in ('.md', '.json'):
            f = root / '10_processed/text' / row['group'] / (row['doc_id'] + ext)
            fingerprint.update(f.read_bytes())
    signature = fingerprint.hexdigest()
    db_path = root / '60_index/library.db'
    report_path = root / 'tracking/index_report.json'
    if not rebuild and db_path.exists() and report_path.exists():
        report = json.loads(report_path.read_text(encoding='utf-8'))
        if report.get('input_sha256') == signature and not any(r['status']=='CLASSIFIED' for r in rows):
            with sqlite3.connect(db_path.as_uri() + '?mode=ro', uri=True) as db:
                intact = db.execute('PRAGMA quick_check').fetchone()[0] == 'ok'
                intact &= db.execute('SELECT count(*) FROM documents').fetchone()[0] == len(rows)
            intact &= all((root / '10_processed/chunks' / r['group'] / (r['doc_id'] + '.jsonl')).exists() for r in rows)
            if intact:
                print('UNCHANGED: input fingerprint matches; no files rewritten.')
                return report
    stage = Path(tempfile.mkdtemp(prefix='plclib-index-', dir=root))
    stats = []
    try:
        chunk_dir = stage / 'chunks'; chunk_dir.mkdir()
        db = sqlite3.connect(stage / 'library.db')
        db.executescript('''
            CREATE TABLE documents(doc_id TEXT PRIMARY KEY, title TEXT, source TEXT,
              vendor TEXT, family TEXT, doc_type TEXT, priority TEXT, lang TEXT, pages INTEGER);
            CREATE TABLE chunks(id INTEGER PRIMARY KEY, chunk_id TEXT UNIQUE, doc_id TEXT,
              page_start INTEGER, page_end INTEGER, section TEXT, text TEXT,
              FOREIGN KEY(doc_id) REFERENCES documents(doc_id));
            CREATE INDEX chunks_doc ON chunks(doc_id);
            CREATE VIRTUAL TABLE chunks_fts USING fts5(title, section, text,
              tokenize='unicode61 remove_diacritics 2');
            CREATE TABLE metadata(key TEXT PRIMARY KEY, value TEXT);
        ''')
        count = 0
        for row in rows:
            base = root / '10_processed/text' / row['group'] / row['doc_id']
            meta = json.loads(base.with_suffix('.json').read_text(encoding='utf-8'))
            pages = pages_from(base.with_suffix('.md').read_text(encoding='utf-8'))
            assert [n for n, _ in pages] == list(range(1, int(meta['pages'])+1)), row['doc_id']
            assert meta['doc_id'] == row['doc_id'] and meta['source'] == row['path']
            cleaned, removed = strip_edges(pages)
            sections = section_map(meta.get('toc', []), int(meta['pages']))
            db.execute('INSERT INTO documents VALUES (?,?,?,?,?,?,?,?,?)',
                tuple(row[k] for k in ['doc_id','title','path','vendor','family','doc_type','priority','lang']) + (int(meta['pages']),))
            dest = chunk_dir / row['group'] / (row['doc_id'] + '.jsonl')
            dest.parent.mkdir(exist_ok=True)
            doc_count = 0
            empty = []
            with dest.open('w', encoding='utf-8', newline='\n') as out:
                for page, text in cleaned:
                    if not text:
                        empty.append(page)
                    for part, (section, body) in enumerate(split_page(text, sections[page]), 1):
                        chunk_id = f"{row['doc_id']}:p{page:05d}:{part:03d}"
                        item = {k:row[k] for k in ['doc_id','title','vendor','family','doc_type','priority','lang']}
                        item.update(chunk_id=chunk_id, source=row['path'], page_start=page, page_end=page,
                                    section=section, text=body)
                        out.write(json.dumps(item, ensure_ascii=False) + '\n')
                        cursor = db.execute('INSERT INTO chunks(chunk_id,doc_id,page_start,page_end,section,text) VALUES (?,?,?,?,?,?)',
                            (chunk_id,row['doc_id'],page,page,section,body))
                        db.execute('INSERT INTO chunks_fts(rowid,title,section,text) VALUES (?,?,?,?)',
                            (cursor.lastrowid,row['title'],section,body))
                        count += 1; doc_count += 1
            assert doc_count, f"No searchable text: {row['doc_id']}"
            stats.append({'doc_id':row['doc_id'],'pages':len(pages),'chunks':doc_count,
                          'toc_entries':len(meta.get('toc',[])), 'removed_edge_lines':removed, 'empty_pages':empty})
        db.execute("INSERT INTO metadata VALUES ('input_sha256',?)", (signature,))
        db.execute("INSERT INTO metadata VALUES ('version',?)", (VERSION,))
        db.execute("INSERT INTO chunks_fts(chunks_fts) VALUES ('integrity-check')")
        assert db.execute('PRAGMA integrity_check').fetchone()[0] == 'ok'
        db.commit(); db.close()
        # Publish only after every eligible document and the complete index validate.
        (root / '60_index').mkdir(exist_ok=True)
        target_chunks = root / '10_processed/chunks'
        target_chunks.mkdir(exist_ok=True)
        for f in chunk_dir.rglob('*.jsonl'):
            dest = target_chunks / f.relative_to(chunk_dir)
            dest.parent.mkdir(exist_ok=True)
            os.replace(f, dest)
        os.replace(stage / 'library.db', db_path)
        report = {'version':VERSION,'session':session,'built_utc':now_utc(),'input_sha256':signature,
                  'documents':len(rows),'pages':sum(x['pages'] for x in stats),'chunks':count,
                  'removed_edge_lines':sum(x['removed_edge_lines'] for x in stats),
                  'documents_with_toc':sum(bool(x['toc_entries']) for x in stats), 'details':stats}
        tmp = report_path.with_suffix('.tmp')
        tmp.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        os.replace(tmp, report_path)
        for row in reg:
            if row['status'] == 'CLASSIFIED':
                row.update(status='INDEXED', session=session)
        save_csv(reg_path, REGISTRY_FIELDS, reg)
        print(json.dumps({k:v for k,v in report.items() if k!='details'},ensure_ascii=False))
        return report
    finally:
        shutil.rmtree(stage)

if __name__ == '__main__':
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root', type=Path, default=ROOT)
    ap.add_argument('--session', default='S05')
    ap.add_argument('--rebuild', action='store_true')
    args = ap.parse_args()
    build(args.root.resolve(), args.session, args.rebuild)
