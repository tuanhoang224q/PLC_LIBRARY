"""Validate the schema, memory region bounds and source pages in extracted text."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from functools import lru_cache
from pathlib import Path

from jsonschema import Draft202012Validator

from plclib import ROOT

MAP_DIR = ROOT / '20_structured/memory_maps'
TEXT_DIR = ROOT / '10_processed/text'
PAGE_MARKER = re.compile(r'<!-- page: ([0-9]+) -->')


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding='utf-8-sig'))


@lru_cache(maxsize=None)
def extracted_pages(path: Path) -> dict[int, str]:
    parts = PAGE_MARKER.split(path.read_text(encoding='utf-8-sig'))
    return {int(number): body for number, body in zip(parts[1::2], parts[2::2])}


def validate_map(path: Path, memory_map: dict, schema: Draft202012Validator, registry: dict) -> dict:
    errors = [f"Schema {error.json_path}: {error.message}" for error in schema.iter_errors(memory_map)]
    warnings = []
    map_id = memory_map.get('id', path.stem) if isinstance(memory_map, dict) else path.stem
    report = {'id': map_id, 'file': path.relative_to(ROOT).as_posix(),
              'errors': errors, 'warnings': warnings}
    if errors:
        return report

    byte_bit = memory_map.get('addressing') == 'byte_bit'
    omron_word = map_id == 'omron_cp1_memory'
    check_source_bounds = byte_bit or omron_word or any(reg.get('addressing') == 'element' for reg in memory_map['regions'])
    source_text = []
    for source in memory_map['sources']:
        doc_id = source['doc_id']
        first, last = source['page_start'], source['page_end']
        entry = registry.get(doc_id)
        if not entry or entry['status'] in {'DUP', 'SKIP', 'OLD_REV'}:
            status = entry['status'] if entry else 'not found in registry'
            errors.append(f'{doc_id}: invalid source ({status}).')
            continue
        doc_path = TEXT_DIR / entry['group'] / doc_id
        try:
            total = read_json(doc_path.with_suffix('.json'))['pages']
            if not isinstance(total, int) or isinstance(total, bool) or total < 1:
                raise ValueError('Page count in metadata must be a positive integer.')
            if not first <= last <= total:
                errors.append(f'{doc_id}: pages {first}–{last} are out of bounds or reversed (document has {total} pages).')
                continue
            if check_source_bounds:
                pages = extracted_pages(doc_path.with_suffix('.md'))
                missing = [page for page in range(first, last + 1) if page not in pages]
                if missing:
                    warnings.append(f'{doc_id}: missing page markers in extracted text: {missing}.')
                source_text.extend(pages.get(page, '') for page in range(first, last + 1))
        except (OSError, ValueError, KeyError, TypeError) as error:
            errors.append(f'{doc_id}: {error}')

    # Match whole numbers, including those adjacent to region identifiers such as I1023.7.
    source_numbers = set(re.findall(r'[0-9]+', '\n'.join(source_text)))
    if omron_word:
        # W451 writes element numbers with leading zeros, e.g. T0000 and TK00.
        source_numbers = {number.lstrip('0') or '0' for number in source_numbers}
    for region in memory_map['regions']:
        if region['start'] > region['end']:
            errors.append(f"{region['name']}: start > end.")
        if byte_bit or omron_word or region.get('addressing') == 'element':
            for bound in ('start', 'end'):
                value = region[bound]
                if str(value) not in source_numbers:
                    warnings.append(f"{region['name']}: decimal {bound}={value} not found in source pages.")
    return report


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--map', dest='map_id', help='ID or filename without the .json extension')
    parser.add_argument('--out', type=Path, help='Write JSON report')
    args = parser.parse_args()
    schema = Draft202012Validator(read_json(ROOT / '20_structured/schemas/memory_map.schema.json'))
    with (ROOT / 'tracking/registry.csv').open(encoding='utf-8-sig', newline='') as stream:
        registry = {row['doc_id']: row for row in csv.DictReader(stream)}

    reports = []
    for path in sorted(MAP_DIR.glob('*.json')):
        try:
            memory_map = read_json(path)
        except (OSError, ValueError) as error:
            if not args.map_id or args.map_id == path.stem:
                reports.append({'id': path.stem, 'errors': [str(error)], 'warnings': []})
            continue
        map_id = memory_map.get('id') if isinstance(memory_map, dict) else None
        if not args.map_id or args.map_id in (map_id, path.stem):
            reports.append(validate_map(path, memory_map, schema, registry))

    errors = [] if reports else [f'No memory map found for {args.map_id!r}.']
    failed = sum(bool(report['errors']) for report in reports)
    for report in reports:
        report['status'] = 'FAIL' if report['errors'] else 'PASS'
        print(f"{report['status']} {report['id']} ({len(report['warnings'])} warnings)")
        for message in report['errors']:
            print(f'  Error: {message}')
        for message in report['warnings']:
            print(f'  Warning: {message}')
    for message in errors:
        print(f'Error: {message}')
    print(f'{len(reports) - failed}/{len(reports)} map PASS.')
    if args.out:
        output = {'status': 'FAIL' if failed or errors else 'PASS', 'errors': errors, 'maps': reports}
        args.out.write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return int(bool(failed or errors))


if __name__ == '__main__':
    raise SystemExit(main())
