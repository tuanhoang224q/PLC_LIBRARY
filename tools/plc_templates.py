"""Look up PLC templates and read their stored formats."""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import Counter
from copy import deepcopy
from difflib import get_close_matches
from functools import lru_cache
from pathlib import Path

from ladder_ir import expression, st_operand
from plc_io import resolve_template, template_dirs
from plclib import ROOT

FORMATS = ('readme', 'st', 'ladder_ir', 'fx3u_il', 'plcopen_xml',
           'siemens_lad', 'testcases', 'vendor_notes')
_FILENAMES = dict(zip(FORMATS[:-1], (
    'README.md', 'program.st', 'program.ladder.json', 'program.fx3u.il',
    'program.plcopen.xml', 'siemens_lad.md', 'testcases.json',
)))
_DEFAULT_FORMATS = ('st',)
NOTE = ('software_checked: verified with the ST/IL model only; not imported or compiled in an IDE '
        'and not run on a real PLC. Templates are starting points: review safety, I/O mapping '
        'and test on the target system.')

# Equivalent English phrases, matched both ways.
_SYNONYMS = (
    ('star delta', 'wye delta'),
    ('forward reverse', 'fwd rev', 'reversing'),
    ('vfd', 'drive', 'inverter'),
    ('duty standby', 'alternation', 'alternate'),
    ('count', 'counter'),
    ('communication', 'comm'),
    ('pick place', 'pick and place'),
    ('trash rack', 'screen'),
    ('temperature', 'heat'),
)


def _tokens(text: str) -> tuple[str, ...]:
    text = re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', text)
    text = unicodedata.normalize('NFKD', text.lower())
    text = ''.join(c for c in text if not unicodedata.combining(c))
    return tuple(re.findall(r'[a-z0-9]+', text))


def _contains(words: tuple[str, ...], phrase: tuple[str, ...]) -> bool:
    return any(words[i:i + len(phrase)] == phrase
               for i in range(len(words) - len(phrase) + 1))


def _score(query: tuple[str, ...], head: tuple[str, ...],
           purpose: tuple[str, ...], body: tuple[str, ...]) -> tuple[int, int]:
    """Count matching query tokens; title/id wins ties."""
    fields = ((head, 4), (purpose, 2), (body, 1))
    weights = {}
    for words, weight in reversed(fields):
        for word in words:
            weights[word] = weight
    hits = [weights.get(word, 0) for word in query]
    for equivalents in _SYNONYMS:
        phrases = [tuple(p.split()) for p in equivalents]
        for phrase in phrases:
            if not _contains(query, phrase):
                continue
            weight = max((w for words, w in fields
                          if any(_contains(words, p) for p in phrases)), default=0)
            for i in range(len(query) - len(phrase) + 1):
                if query[i:i + len(phrase)] == phrase:
                    for j in range(i, i + len(phrase)):
                        hits[j] = max(hits[j], weight)
    return sum(h > 0 for h in hits), sum(hits) * 2 + sum(word in head for word in query)


@lru_cache(maxsize=1)
def _catalog() -> dict:
    with (ROOT / 'tracking/templates_done.csv').open(
            encoding='utf-8-sig', newline='') as f:
        return {row['name']: row for row in csv.DictReader(f)}


@lru_cache(maxsize=1)
def _titles() -> dict:
    with (ROOT / 'tracking/registry.csv').open(
            encoding='utf-8-sig', newline='') as f:
        return {row['doc_id']: row['title'] for row in csv.DictReader(f)}


def _purpose(readme: str) -> str:
    in_section = False
    for line in readme.splitlines():
        line = line.strip()
        if in_section:
            if line.startswith('#'):
                break
            if line:
                return line
        elif line.casefold() in ('## use cases', '## dùng cho'):
            in_section = True
    return ''


@lru_cache(maxsize=None)
def _read_text(path: Path) -> str:
    return path.read_text(encoding='utf-8')


def _vendor_paths(path: Path) -> dict[str, Path]:
    # Some groups keep vendor notes inside each template folder.
    files = {f.name: f for f in sorted(path.parent.glob('vendor_*.md'))}
    files.update({f.name: f for f in sorted(path.glob('vendor_*.md'))})
    return files


@lru_cache(maxsize=None)
def _metadata(path: Path) -> dict:
    data = json.loads(_read_text(path / 'program.ladder.json'))
    readme_path = path / 'README.md'
    readme = _read_text(readme_path) if readme_path.is_file() else ''
    tests_path = path / 'testcases.json'
    tests = json.loads(_read_text(tests_path)) if tests_path.is_file() else {}
    row = _catalog().get(path.name, {})
    verified = row.get('verified')
    session = row.get('session')
    if not row and path.parent.name == '00_conformance':
        verified = 'software_checked' if 'software_checked' in readme else None
        match = re.search(r'\bS\d+\b', readme)
        session = match.group() if match else None
    variables = data['variables']
    purpose = _purpose(readme)
    summary = {
        'id': path.name,
        'group': path.parent.name,
        'title': data['title'],
        'profile': data['profile'],
        'purpose': purpose,
        'inputs': [v['name'] for v in variables if v['role'] == 'input'],
        'outputs': [v['name'] for v in variables if v['role'] == 'output'],
        'rungs': len(data['rungs']),
        'verified': verified,
        'session': session,
        'path': path.relative_to(ROOT).as_posix(),
        'sources': [
            {**{k: source.get(k) for k in ('doc_id', 'page_start', 'page_end')},
             'title': _titles().get(source.get('doc_id'), '')}
            for source in data.get('sources', [])
        ],
    }
    bindings = data.get('bindings', {}).get('mitsubishi_fx3u', {})
    detail = {
        **summary,
        'assumptions': data.get('assumptions', []),
        'variables': [{**{k: v[k] for k in ('name', 'type', 'role')},
                       'fx3u': bindings.get(v['name'])} for v in variables],
        'tests': {'cases': [case['name'] for case in tests.get('cases', [])],
                  'invariants': tests.get('invariants', [])},
    }
    return {
        'summary': summary, 'detail': detail,
        'head': _tokens(f"{path.name} {data['title']}"),
        'purpose': _tokens(purpose),
        'body': _tokens(' '.join([readme, path.parent.name, row.get('category', ''),
                                  *(v['name'] for v in variables)])),
    }


def _requested_formats(formats: list[str] | str | None) -> tuple[str, ...]:
    if formats is None:
        return _DEFAULT_FORMATS
    if isinstance(formats, str):
        formats = [formats]
    if not isinstance(formats, list):
        raise ValueError('formats must be a string or a list of strings.')
    for fmt in formats:
        if fmt != 'all' and fmt not in FORMATS:
            raise ValueError(f'Unsupported format: {fmt!r}.')
    return FORMATS if 'all' in formats else tuple(dict.fromkeys(formats))


def normalize_template_id(template_id: str | None) -> str | None:
    """Accept 'G01_star_delta', 'g01_star_delta' and 'G01_basic/star_delta' as 'star_delta'-style ids."""
    if not isinstance(template_id, str):
        return template_id
    tid = template_id.strip().replace(chr(92), '/')
    if '/' in tid and '..' not in tid.split('/'):
        parent, _, name = tid.rpartition('/')
        if re.fullmatch(r'(?i)g\d\d(?:_[a-z0-9_]+)?|00_conformance', parent.split('/')[-1]):
            tid = name
    return re.sub(r'^(G\d\d)_', lambda m: m.group(1).lower() + '_', tid)


def _suggestions(template_id: str) -> list[str]:
    dirs = template_dirs(True)
    query = re.sub(r'^(?:g\d\d|conformance)_', '', template_id.strip().lower())
    return get_close_matches(query, list(dirs), n=5, cutoff=0.3)


def _rung_table(data: dict) -> list[dict]:
    """Preserve rung order, branch logic, action operands and FB pins."""
    rows = []
    for rung in data['rungs']:
        a = rung['action']
        kind = a['kind']
        if kind == 'coil':
            action = f"coil {a['mode']} {a['target']}"
            condition = expression(a['condition'])
        elif kind == 'ton':
            action = f"TON {a['instance']} (PT=T#{a['preset_ms']}ms)"
            condition = 'IN=' + expression(a['input'])
        elif kind == 'ctu':
            action = f"CTU {a['instance']} (PV={a['preset']})"
            condition = f"CU={expression(a['count'])}; RESET={expression(a['reset'])}"
        else:
            operand_keys = {'move': ('src', 'dst'), 'convert': ('src', 'dst'),
                            'math': ('in1', 'in2', 'out'),
                            'limit': ('mn', 'in', 'mx', 'out')}[kind]
            operands = ', '.join(f'{k.upper()}={st_operand(a[k])}' for k in operand_keys)
            action = f"{a.get('operator', kind.upper())} ({operands})"
            condition = expression(a['condition'])
        rows.append({'id': rung['id'], 'action': action, 'condition': condition})
    return rows


def get_template(template_id: str | None = None, query: str | None = None,
                 group: str | None = None, profile: str | None = None,
                 formats: list[str] | str | None = None,
                 include_conformance: bool = False, limit: int = 10) -> dict:
    """Search templates by keyword, or return details and file contents for one id."""
    try:
        requested = _requested_formats(formats)
        if template_id is not None:
            path = resolve_template(normalize_template_id(template_id))
            if path is None:
                return {'error': f'No template "{template_id}".',
                        'suggestions': _suggestions(template_id)}
            paths = {fmt: path / name for fmt, name in _FILENAMES.items()}
            vendor = _vendor_paths(path)
            available = [fmt for fmt, file in paths.items() if file.is_file()]
            if vendor:
                available.append('vendor_notes')
            files = {}
            for fmt in requested:
                if fmt in available:
                    files[fmt] = ({name: _read_text(file) for name, file in vendor.items()}
                                  if fmt == 'vendor_notes' else _read_text(paths[fmt]))
            result = {'template': deepcopy(_metadata(path)['detail']), 'files': files,
                      'available_formats': available, 'note': NOTE}
            if formats is None:
                result['rung_table'] = _rung_table(json.loads(_read_text(paths['ladder_ir'])))
            return result

        words = _tokens(query or '')
        ranked = []
        for path in template_dirs(include_conformance).values():
            rec = _metadata(path)
            summary = rec['summary']
            if group and group.casefold() not in summary['group'].casefold():
                continue
            if profile and profile.casefold() != summary['profile'].casefold():
                continue
            score = _score(words, rec['head'], rec['purpose'], rec['body'])
            if words and not score[0]:
                continue
            ranked.append((score, summary))
        ranked.sort(key=lambda pair: (-pair[0][0], -pair[0][1], pair[1]['group'],
                                      pair[1]['id']))
        if words and ranked:  # keep only the best-matching token count: no weak partial matches
            best = ranked[0][0][0]
            ranked = [pair for pair in ranked if pair[0][0] >= best]
            ranked = [pair for pair in ranked if pair[0][1] * 2 >= ranked[0][0][1]]  # drop body-only weak hits
        groups = dict(sorted(Counter(r['group'] for _, r in ranked).items()))
        results = [{k: deepcopy(v) for k, v in r.items() if k != 'sources'} for _, r in ranked[:max(0, limit)]]
        return {'count': len(results), 'results': results, 'groups': groups,
                'hint': ('Pass template_id to get details, sources and files.'
                         if results else 'No results; try other keywords or filters.'),
                'note': NOTE}
    except (OSError, ValueError, TypeError) as exc:
        return {'error': f'Cannot read PLC template: {exc}'}


def _self_test() -> int:
    failures = []

    def check(ok: bool, label: str) -> None:
        if not ok:
            failures.append(label)
            print(f'FAIL: {label}')

    queries = (
        ('star delta', {'star_delta'}),
        ('duty standby pump', {'pump_duty_standby'}),
        ('forward reverse', {'forward_reverse'}),
        ('product counter', {'product_counter', 'box_pallet_counter'}),
        ('modbus', {'comm_error_diagnostics', 'comm_heartbeat',
                    'meter_dint_word_order', 'tcp_client_cyclic', 'rtu_master_poll_cycle'}),
        ('recipe', {'recipe_select_load', 'recipe_edit_validate'}),
        ('pulse axis scaling', {'pulse_axis_scaling'}),
        ('traffic light', {'traffic_light', 'traffic_crossroad'}),
        ('temperature control', {'temperature_onoff'}),
    )
    for query, expected in queries:
        result = get_template(query=query, limit=3)
        ids = [r['id'] for r in result.get('results', [])]
        check(bool(expected.intersection(ids)), f'{query}: {ids}')

    dirs = template_dirs()
    check(len(dirs) == 76, f'Main template count: {len(dirs)}')
    for tid, path in dirs.items():
        result = get_template(template_id=tid, formats='all')
        expected = {fmt: (path / filename).read_text(encoding='utf-8')
                    for fmt, filename in _FILENAMES.items() if (path / filename).is_file()}
        vendor = {f.name: f.read_text(encoding='utf-8')
                  for parent in (path.parent, path)
                  for f in sorted(parent.glob('vendor_*.md'))}
        if vendor:
            expected['vendor_notes'] = vendor
        check(result.get('files') == expected, f'{tid}: file contents')
        check(result.get('available_formats') == list(expected), f'{tid}: formats')
        check(result.get('template', {}).get('id') == tid, f'{tid}: metadata')
        alias = _catalog()[tid]['template_id']
        check(get_template(template_id=alias, formats=[]).get('template', {}).get('id') == tid,
              f'{alias}: id CSV')

    check(get_template(limit=100)['count'] == 76, 'List main templates')
    check(get_template(include_conformance=True, limit=100)['count'] == 82, 'Conformance')
    check(get_template(group='G04', profile='analog_v1', limit=100)['count'] == 9,
          'Group and profile filter')
    check(get_template(query='  !!!  ', limit=100)['count'] == 76, 'Empty query')
    for tid in ('khong_co_mau_xyz', '../x', ''):
        check('error' in get_template(template_id=tid), f'Bad id: {tid!r}')
    for fmt in ('unknown', ['all', 'unknown']):
        check('error' in get_template(template_id='star_delta', formats=fmt),
              f'Bad format: {fmt!r}')

    if failures:
        print(f'FAIL: {len(failures)} failures.')
        return 1
    print(f'PASS: {len(queries)} queries, {len(dirs)} templates (all formats), '
          'CSV ids, filters, conformance and bad inputs.')
    return 0


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace', newline='\n')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description='Look up PLC templates.')
    parser.add_argument('--id', dest='template_id')
    parser.add_argument('--query')
    parser.add_argument('--group')
    parser.add_argument('--profile')
    parser.add_argument('--formats', nargs='+')
    parser.add_argument('--include-conformance', action='store_true')
    parser.add_argument('--limit', type=int, default=10)
    parser.add_argument('--self-test', action='store_true')
    args = vars(parser.parse_args())
    if args.pop('self_test'):
        sys.exit(_self_test())
    print(json.dumps(get_template(**args), ensure_ascii=False, indent=2))

