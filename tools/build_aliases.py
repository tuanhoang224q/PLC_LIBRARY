"""Build short, page-cited English aliases from the indexed PLC manuals."""
from __future__ import annotations

from collections import defaultdict
from contextlib import closing
from html import unescape
import json
from pathlib import Path
import re
import sqlite3
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plclib import ROOT
from index_library import pages_from, section_map, split_page, strip_edges

INSTRUCTIONS = ROOT / '20_structured/instructions'
DB = ROOT / '60_index/library.db'
MAX_LENGTH = 300
TITLE = re.compile(r'^\s*(?:#{1,6}\s+\S.*|\*\*.+\*\*)\s*$')
OPTION = re.compile(r'\(([A-Z_0-9]+)\)')


def clean(text: str) -> str:
    text = unescape(re.sub(r'<(?:!--.*?--|/?[a-z][a-z0-9]*(?:\s+[^<>]*)?\s*/?)>', ' ', text, flags=re.I))
    text = re.sub(r'(?m)^\s*#{1,6}\s+', '', text)
    text = re.sub(r'[\ue000-\uf8ff]|`|\*\*|\|+|[-+]{3,}', ' ', text)
    return ' '.join(text.split())


def indexed_chunks(doc_ids: set[str]):
    try:
        db = sqlite3.connect(DB.as_uri() + '?mode=ro', uri=True)
    except sqlite3.OperationalError as error:
        # Reproduce the same chunks if the existing database cannot be opened.
        print(f'SQLite index unavailable ({error}); reconstructing chunks from processed text.', file=sys.stderr)
        for doc_id in sorted(doc_ids):
            for path in sorted((ROOT / '10_processed/text').glob(f'*/{doc_id}.md')):
                meta = json.loads(path.with_suffix('.json').read_text(encoding='utf-8'))
                pages, _ = strip_edges(pages_from(path.read_text(encoding='utf-8')))
                sections = section_map(meta.get('toc', []), int(meta['pages']))
                for page, body in pages:
                    if body:
                        for section, text in split_page(body, sections[page]):
                            yield doc_id, page, page, section, text
        return
    with closing(db):
        for doc_id in sorted(doc_ids):
            for start, end, section, text in db.execute(
                'SELECT page_start, page_end, section, text FROM chunks '
                'WHERE doc_id = ? ORDER BY page_start, page_end, id', (doc_id,)
            ):
                yield doc_id, start, end, section, text


def title_matches(title: str, mnemonic: str, pattern: re.Pattern) -> bool:
    if pattern.search(title):
        return True
    for token in title.upper().split():
        forms = ['']
        for part in re.split(r'(\([A-Z_0-9]+\))', token):
            options = ('', part[1:-1]) if OPTION.fullmatch(part) else (part,)
            forms = [base + option for base in forms for option in options]
        if mnemonic in forms:
            return True
    return False


def shorten(text: str, length: int) -> str:
    if len(text) <= length:
        return text
    # Preserve both the start and the outcome of long manual sentences.
    tail = min(95, length // 2)
    return text[:length - tail - 3].rsplit(' ', 1)[0] + ' … ' + text[-tail:].split(' ', 1)[-1]


def extract(mnemonic: str, section: str, text: str) -> tuple[int, str]:
    pattern = re.compile(r'(?<!\w)' + re.escape(mnemonic) + r'(?!\w)', re.I)
    leaf = clean((section or '').split(' > ')[-1])
    lines = text.splitlines()
    heading = ''
    best = (0, '')
    for index, line in enumerate(lines):
        title = bool(TITLE.fullmatch(line))
        table = line.lstrip().startswith('|')
        stripped = clean(line)
        if title:
            matched = title_matches(stripped, mnemonic, pattern)
        else:
            matched = bool(pattern.search(line))
        if matched:
            if table:
                # Keep a shared table match inside its own row.
                occurrence = pattern.search(line)
                row = clean(line[max(0, occurrence.start() - 45):occurrence.end() + 205])
                if re.search(r'[a-z]{3,}', row):
                    candidate = (2, shorten(row, 250))
                else:
                    candidate = (0, '')
            else:
                following = []
                for next_line in lines[index + 1:]:
                    if not next_line.strip():
                        continue
                    if TITLE.fullmatch(next_line):
                        if following:
                            break
                        continue
                    if next_line.startswith('|') and following and not following[0].startswith('|'):
                        break
                    following.append(next_line)
                match = pattern.search(line)
                rest = clean(line[match.end():] if match and not title else '')
                prose = ' '.join(filter(None, (rest, clean(' '.join(following)))))
                sentence = re.split(r'(?<=[.!?])\s+(?=[A-Z|])', prose, maxsplit=1)[0]
                if following and following[0].startswith('|FB-Name|'):
                    window = clean(' '.join(following))[:250]
                    sentence = window.rsplit(' ', 1)[0]
                if not re.search(r'[a-z]{3,}', sentence):
                    sentence = ''
                parts = dict.fromkeys(p for p in (heading, leaf) if p and len(p) <= 110)
                prefix = ' | '.join(parts)
                room = MAX_LENGTH - len(prefix) - 3 if prefix else MAX_LENGTH
                alias = ' | '.join(filter(None, (prefix, shorten(sentence, room))))
                candidate = (3 if title else 1, alias) if alias else (0, '')
            if candidate[0] > best[0]:
                best = candidate
        if title and not matched:
            heading = stripped
    return best


def main() -> None:
    records = [json.loads(path.read_text(encoding='utf-8'))
               for path in sorted(INSTRUCTIONS.glob('*/*.json'))]
    chunks = defaultdict(list)
    doc_ids = {source['doc_id'] for record in records for source in record['sources']}
    for doc_id, start, end, section, text in indexed_chunks(doc_ids):
        chunks[doc_id].append((start, end, section, text))

    aliases = {}
    for record in records:
        best_rank = 0
        for source in record['sources']:
            doc_id = source['doc_id']
            for start, end, section, text in chunks[doc_id]:
                if end < source['page_start'] or start > source['page_end']:
                    continue
                rank, alias = extract(record['mnemonic'].upper(), section, text)
                if rank > best_rank:
                    best_rank = rank
                    aliases[record['id']] = {'text': alias, 'doc_id': doc_id, 'pages': [start, end]}
    (INSTRUCTIONS / 'aliases_en.json').write_text(
        json.dumps(aliases, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8', newline='\n'
    )
    print(f'English alias coverage: {len(aliases)} / {len(records)}')


if __name__ == '__main__':
    main()
