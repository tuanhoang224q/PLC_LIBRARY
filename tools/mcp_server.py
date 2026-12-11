"""PLC_LIBRARY MCP server – stdio JSON-RPC, no external dependencies.

Read-only over existing data: search index 60_index/library.db, 20_structured/*, 30_templates.
Tools: get_instruction, crossref_lookup, get_error_code, map_address, search_manual, get_template,
validate_code (Ladder-IR + lint + simulated tests), convert_ladder (Ladder-IR -> ST/FX3U IL/PLCopen XML/Siemens LAD).
Never writes files. Responses are English-only and token-lean: compact JSON, one `docs` table per
response instead of per-source titles, summaries by default for searches.

Started by Claude Code via .mcp.json. Manual use:
    python tools/mcp_server.py call list_sources
    python tools/mcp_server.py call get_instruction "{\"mnemonic\": \"ADD\", \"family\": \"FX5\"}"
    python tools/mcp_server.py call map_address "{\"address\": \"X17\", \"family\": \"FX3U\"}"
    python tools/mcp_server.py call search_manual "{\"query\": \"TON timer\", \"vendor\": \"mitsubishi\"}"
    python tools/mcp_server.py call get_template "{\"query\": \"star delta\"}"
    python tools/mcp_server.py call validate_code "{\"template_id\": \"star_delta\"}"
    python tools/mcp_server.py call convert_ladder "{\"template_id\": \"star_delta\", \"targets\": [\"st\", \"il\"]}"
"""
from __future__ import annotations
import json
import sqlite3
import re
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plclib import ROOT  # noqa: E402
import search as _search  # noqa: E402
import plc_templates as _templates  # noqa: E402
import plc_validate as _validate  # noqa: E402
import plc_convert as _convert  # noqa: E402

SERVER = {'name': 'plc-library', 'version': '0.2.0'}
INSTR_DIR = ROOT / '20_structured/instructions'
MAP_DIR = ROOT / '20_structured/memory_maps'
ERROR_DIR = ROOT / '20_structured/error_codes'
CROSSREF_PATH = ROOT / '20_structured/crossref/instruction_equivalents.json'
DB_PATH = ROOT / '60_index/library.db'
NOTE = 'source_checked = manual-checked, no IDE/PLC test. Pages: 1-based PDF; titles: docs.'


def _norm(s: str) -> str:
    """Lowercase, strip diacritics (đ->d), keep a-z0-9 only."""
    s = unicodedata.normalize('NFKD', (s or '').lower().replace('đ', 'd'))
    return re.sub(r'[^0-9a-z]', '', ''.join(c for c in s if not unicodedata.combining(c)))


@lru_cache(maxsize=1)
def _instructions() -> list[dict]:
    out = []
    for f in sorted(INSTR_DIR.glob('*/*.json')):
        rec = json.loads(f.read_text(encoding='utf-8'))
        rec['_group'] = f.parent.name
        rec['_path'] = f.relative_to(ROOT).as_posix()
        out.append(rec)
    return out


@lru_cache(maxsize=1)
def _aliases_en() -> dict[str, str]:
    path = INSTR_DIR / 'aliases_en.json'
    if not path.exists():
        return {}
    return {key: entry['text'] for key, entry in json.loads(path.read_text(encoding='utf-8')).items()}


_EN_STOPWORDS = frozenset(
    'the a of to and or in on for with between based one two value values which what how function instruction block'.split()
)
_EN_EQUIVALENTS = {
    'clamp': 'limit', 'limiter': 'limit', 'minimum': 'min', 'maximum': 'max', 'boolean': 'bool',
    'selection': 'select', 'in0': 'input', 'in1': 'input',
}


def _english_stem(token: str) -> str:
    token = _EN_EQUIVALENTS.get(token, token)
    for suffix in ('ions', 'ing', 'ion', 'es', 'ed', 's'):
        if token.endswith(suffix) and len(token) - len(suffix) >= 3:
            token = token[:-len(suffix)]
            break
    if token == 'comparis':
        return 'compar'
    return token[:-1] if len(token) >= 4 and token.endswith('e') else token


@lru_cache(maxsize=1)
def _maps() -> list[dict]:
    out = []
    for f in sorted(MAP_DIR.glob('*.json')):
        rec = json.loads(f.read_text(encoding='utf-8'))
        rec['_path'] = f.relative_to(ROOT).as_posix()
        out.append(rec)
    return out


@lru_cache(maxsize=1)
def _doc_titles() -> dict:
    """doc_id -> title/path from the registry, for readable citations."""
    import csv
    with open(ROOT / 'tracking/registry.csv', encoding='utf-8-sig', newline='') as f:
        return {r['doc_id']: {'title': r['title'], 'path': r['path']} for r in csv.DictReader(f)}


def _with_titles(sources: list[dict]) -> list[dict]:
    titles = _doc_titles()
    return [{**s, **{k: v for k, v in titles.get(s.get('doc_id'), {}).items()}} for s in sources]


def _family_match(rec: dict, family: str | None) -> bool:
    if not family:
        return True
    hay = _norm(rec.get('family', '') + ' ' + rec.get('_group', '') + ' ' + rec.get('id', ''))
    return _norm(family) in hay


_CROSSREF_VENDOR_KEYS = {
    'iec': 'iec', 'iec611313': 'iec', 'iec61131996': 'iec',
    'mitsubishi': 'fx5', 'fx5': 'fx5', 'iqffx5': 'fx5',
    'siemens': 's7_1200', 's7': 's7_1200', 's71200': 's7_1200',
    'veichi': 'veichi_vc', 'veichivc': 'veichi_vc', 'vc': 'veichi_vc',
    'omron': 'omron_cp1e', 'cp1e': 'omron_cp1e', 'omroncp1e': 'omron_cp1e',
    'panasonic': 'panasonic_fp0r', 'fp0r': 'panasonic_fp0r', 'panasonicfp0r': 'panasonic_fp0r',
    'automationdirect': 'automationdirect_dl405', 'dl405': 'automationdirect_dl405',
    'automationdirectdl405': 'automationdirect_dl405',
}


def _crossref_vendor_key(vendor: str | None) -> str | None:
    return _CROSSREF_VENDOR_KEYS.get(_norm(vendor or ''))


@lru_cache(maxsize=1)
def _crossref_records() -> list[dict]:
    if not CROSSREF_PATH.exists():
        return []
    return json.loads(CROSSREF_PATH.read_text(encoding='utf-8'))


# ---------------------------------------------------------------- tools

@lru_cache(maxsize=1)
def _error_codes() -> list[dict]:
    records = []
    mnemonics = {record['id']: record['mnemonic'] for record in _instructions()}
    for path in sorted(ERROR_DIR.rglob('*.json')):
        record = json.loads(path.read_text(encoding='utf-8'))
        prefix, _, suffix = record['id'].partition('_errorbits_')
        block = mnemonics.get(prefix, prefix.removeprefix('s7pid_')) if suffix else None
        records.append({**record, 'block': block,
                        '_group': path.relative_to(ERROR_DIR).parts[0]})
    return records


def _code_value(code: str, radix: int | None = None) -> int | None:
    value = re.sub(r'[\s_]+', '', code).lower()
    if value.startswith(('16#', '0x', 'dw#16#')):
        value = re.sub(r'^(?:dw#16#|16#|0x)', '', value)
        radix = 16
    if radix is None:
        radix = 16 if len(value) == 8 or re.search(r'[a-f]', value) else 10
    pattern = r'[0-9a-f]+' if radix == 16 else r'[0-9]+'
    return int(value, radix) if re.fullmatch(pattern, value) else None


def get_error_code(code: str, family: str | None = None, block: str | None = None) -> dict:
    candidates = []
    for record in _error_codes():
        if not _family_match(record, family) or (block and _norm(block) != _norm(record['block'])):
            continue
        if record['code_radix'] in (10, 16):
            number = _code_value(record['code'], record['code_radix'])
            if number is not None:
                candidates.append((number, record))

    def results(matches):
        output = []
        for record in matches:
            item = {k: v for k, v in record.items() if k not in ('_group', 'schema_version')}
            item['sources'] = _with_titles(record['sources'])
            verification = record['verification']
            if verification.get('status') == 'source_checked':
                limitations = [v for v in verification.get('limitations', [])
                               if v not in ('Not compiled in TIA Portal.', 'Not run on a PLC.',
                                            'Not verified on a PLC.')]
                item['verification'] = {**verification, 'limitations': limitations}
            output.append(item)
        return output

    value = _code_value(code)
    if value is not None:
        exact = [record for number, record in candidates if number == value]
        if exact:
            return {'code': code, 'value': value, 'results': results(exact), 'note': NOTE}
    if value is not None and value.bit_count() > 1:
        components = [record for number, record in candidates
                      if record['block'] and number.bit_count() == 1 and number & value]
        if components:
            return {'code': code, 'value': value, 'results': results(components),
                    'note': 'ErrorBits: known component bits only. ' + NOTE}
    return {'code': code, 'results': [],
            'hint': 'Code not found. Check family and block; use a 16# or 0x prefix for hex codes.'}


_GAPS = ('Not yet structured: Siemens PID basic functions (CONT_C/CONT_S) and PID Control Function Manual 11.5-11.12, '
         'S7-1500 Motion and address tables, Serialize/Scatter/Variant/Array; Veichi VC2/VC3/VC5 tables and chapter 7 SFC; '
         'Omron CP1E subtract-with-carry/BCD, multiply, divide (p.206-220), floating point (p.265+) and CP1E memory map; '
         'Panasonic FP0R chapter 13+; AutomationDirect DL405 basic instructions and V-memory table; '
         'Inovance has no instruction manual (use search_manual).')


def list_sources(detail: bool = False) -> dict:
    groups: dict[str, dict] = {}
    for r in _instructions():
        g = groups.setdefault(r['_group'], {'vendor': r.get('vendor'), 'family': r.get('family'), 'count': 0, 'categories': set()})
        g['count'] += 1
        g['categories'].add(r.get('category', ''))
    error_groups: dict[str, dict] = {}
    for record in _error_codes():
        counts = error_groups.setdefault(record['_group'], {})
        block = record['block'] or record['family']
        counts[block] = counts.get(block, 0) + 1
    out = {
        'instruction_groups': [{'group': k, 'vendor': v['vendor'], 'family': v['family'], 'count': v['count'],
                                **({'categories': sorted(v['categories'])} if detail else {})} for k, v in groups.items()],
        'error_codes': error_groups,
        'memory_maps': [{'id': m['id'], 'family': m.get('family'), 'regions': len(m.get('regions', []))} for m in _maps()],
        'search_index': DB_PATH.exists(),
        'templates': _templates.get_template(limit=1)['groups'],
        'gaps': _GAPS,
        'crossref': 'IEC, FX5, S7-1200, VC, CP1E, FP0R, DL405 (crossref_lookup)',
        'note': NOTE,
    }
    if not detail:
        out['hint'] = 'detail=true adds instruction categories.'
    return out


def _compact_instruction(r: dict) -> dict:
    """Token-lean record: what is needed to write code. full=true returns the raw JSON record."""
    rec = {k: r[k] for k in ('id', 'mnemonic', 'name', 'vendor', 'family', 'category', 'languages') if r.get(k)}
    ops = []
    for o in r.get('operands', []):
        op = {'name': o.get('name'), 'types': o.get('data_types'), 'dir': o.get('direction')}
        if o.get('description'):
            op['desc'] = o['description']
        if o.get('constraints'):
            op['constraints'] = o['constraints']
        ops.append(op)
    if ops:
        rec['operands'] = ops
    sem = r.get('semantics') or {}
    rec['semantics'] = {k: sem[k] for k in ('description', 'execution', 'stateful', 'reset_behavior') if sem.get(k) not in (None, '')}
    if r.get('constraints'):
        rec['constraints'] = r['constraints']
    seen, examples = set(), []
    for e in r.get('examples', []):
        if e.get('language') not in seen:
            seen.add(e.get('language'))
            examples.append(e)
    if examples:
        rec['examples'] = examples
    rec['verified'] = (r.get('verification') or {}).get('status')
    return rec


def get_instruction(mnemonic: str = '', family: str | None = None, query: str | None = None, limit: int | None = None, full: bool | None = None) -> dict:
    recs = [r for r in _instructions() if _family_match(r, family)]
    aliases = _aliases_en()
    hits = []
    if mnemonic:
        key = _norm(mnemonic)
        hits = [r for r in recs if _norm(r.get('mnemonic', '')) == key or _norm(r.get('id', '')).endswith(key)]
        hits = [r for r in hits if _norm(r.get('mnemonic', '')) == key] or hits
        # _norm drops symbols (ST↑, ST/, LD>= all become letters); prefer a literal match when one exists.
        exact = mnemonic.replace(' ', '').casefold()
        hits = [r for r in hits if r.get('mnemonic', '').replace(' ', '').casefold() == exact] or hits
    by_mnemonic = bool(hits)
    if not hits and (query or mnemonic):
        raw = [t.lower() for t in re.findall(r'\w+', query or mnemonic)]
        english = bool(query and raw and all(t.isascii() for t in raw))
        if english:
            raw = [t for t in raw if t not in _EN_STOPWORDS] or raw
        words = [(t, _norm(t)) for t in raw if _norm(t)]
        rawtoks = lambda s: {t.lower() for t in re.findall(r'\w+', s or '')}

        def score(r):  # (matched words, points): exact name 4, name sans diacritics 3, alias 2, category/description 1
            head_raw = rawtoks(r.get('mnemonic', '') + ' ' + r.get('name', ''))
            head = {_norm(t) for t in head_raw}
            body = {_norm(t) for t in rawtoks(r.get('category', '').replace('_', ' ') + ' ' + r.get('semantics', {}).get('description', ''))}
            alias_tokens = {
                _english_stem(t) for t in re.findall(r'[a-z0-9]+', aliases.get(r['id'], '').lower())
                if t not in _EN_STOPWORDS
            } if english else set()
            hit = [4 if t in head_raw else 3 if w in head else
                   2 if _english_stem(t) in alias_tokens else 1 if w in body else 0 for t, w in words]
            mnemonic_length = len(r.get("mnemonic", "")) if 2 in hit else 0
            return sum(1 for h in hit if h), sum(hit), -mnemonic_length
        scored = sorted(((score(r), r) for r in recs), key=lambda x: x[0], reverse=True)
        hits = [r for s, r in scored if s[0] == len(words)] or [r for s, r in scored if s[0] > 0]
    total = len(hits)
    if limit is None:
        limit = 10 if by_mnemonic else 5
    hits = hits[:max(1, min(int(limit), 30))]
    compact = full is None and by_mnemonic and len(hits) <= 3  # exact mnemonic -> compact record; full=true -> everything
    if full is None:
        full = compact
    out = []
    for r in hits:
        if compact:
            rec = _compact_instruction(r)
        elif full:
            rec = {k: v for k, v in r.items() if not k.startswith('_')}
            rec['json_path'] = r['_path']
            rec['alias_en'] = aliases.get(r['id'])
        else:
            rec = {k: r.get(k) for k in ('id', 'mnemonic', 'name', 'family', 'category')}
            description = (r.get('semantics') or {}).get('description')
            if description:
                rec['description'] = description[:160]
        rec['sources'] = _with_titles(r.get('sources', []))
        out.append(rec)
    result = {'count': len(out), 'results': out,
              'hint': None if out else 'No structured record. Use search_manual for the original manual; if still nothing, tell the user, do not guess.',
              'note': NOTE}
    if total > len(out):
        result['total_matches'] = total
    if out and not full:
        result['hint'] = 'Summary only. Repeat with an exact mnemonic plus family (or full=true) for operands, semantics and examples.'
    return result


def _instruction_summary(record: dict, detail: bool = False) -> dict:
    if detail:
        fields = ('id', 'mnemonic', 'name', 'vendor', 'family', 'category',
                  'operands', 'semantics', 'verification')
        summary = {key: record[key] for key in fields if key in record}
    else:  # brief: enough to choose; call get_instruction(id) for the full record
        summary = {key: record.get(key) for key in ('id', 'mnemonic', 'name', 'family')}
        summary['operands'] = [o.get('name') for o in record.get('operands', [])]
        description = (record.get('semantics') or {}).get('description')
        if description:
            summary['description'] = description[:160]
    summary['sources'] = _with_titles(record.get('sources', []))
    return summary


def crossref_lookup(source_id: str | None = None, mnemonic: str | None = None,
                    source_vendor: str | None = None, source_family: str | None = None,
                    target_vendor: str = '', target_family: str | None = None,
                    include_related: bool = False, limit: int = 10, detail: bool = False) -> dict:
    """Find equivalent instructions by id/mnemonic and vendor, with notes and sources."""
    if not (source_id or mnemonic):
        return {'error': 'Pass source_id or mnemonic.'}

    target_key = _crossref_vendor_key(target_vendor)
    if not target_key:
        return {'error': f"Unsupported target vendor: {target_vendor!r}.",
                'supported_vendors': ['IEC', 'Mitsubishi/FX5', 'Siemens/S7-1200',
                                      'Veichi VC', 'Omron CP1E', 'Panasonic FP0R',
                                      'AutomationDirect DL405']}

    source_key_filter = None
    if source_vendor:
        source_key_filter = _crossref_vendor_key(source_vendor)
        if not source_key_filter:
            return {'error': f"Unsupported source vendor: {source_vendor!r}.",
                    'supported_vendors': ['IEC', 'Mitsubishi/FX5', 'Siemens/S7-1200',
                                          'Veichi VC', 'Omron CP1E', 'Panasonic FP0R',
                                          'AutomationDirect DL405']}

    try:
        limit = max(1, min(int(limit), 30))
    except (TypeError, ValueError):
        return {'error': 'limit must be an integer from 1 to 30.'}

    instructions = _instructions()
    source_matches = []
    if source_id:
        source_id_key = _norm(source_id)
        source_matches = [record for record in instructions
                          if _norm(record.get('id', '')) == source_id_key]
    if not source_matches:
        mnemonic_query = mnemonic or source_id or ''
        mnemonic_key = _norm(mnemonic_query)
        source_matches = [record for record in instructions
                          if _norm(record.get('mnemonic', '')) == mnemonic_key]

    if source_key_filter:
        source_matches = [record for record in source_matches
                          if _crossref_vendor_key(record.get('vendor')) == source_key_filter]
    if source_family:
        source_matches = [record for record in source_matches
                          if _family_match(record, source_family)]
    if not source_matches:
        return {'count': 0, 'results': [],
                'hint': 'No source instruction matches the given id/mnemonic, vendor and family.'}

    crossrefs = _crossref_records()
    if not crossrefs:
        return {'error': f'Cannot read cross-reference data: {CROSSREF_PATH}'}

    instruction_by_id = {record.get('id'): record for record in instructions}
    candidates = []
    for source in source_matches:
        source_key = _crossref_vendor_key(source.get('vendor'))
        if not source_key:
            continue
        source_instruction_id = source.get('id')
        for row_index, mapping in enumerate(crossrefs):
            if mapping.get(source_key) != source_instruction_id:
                continue

            target_ids = []
            direct_id = mapping.get(target_key)
            if direct_id:
                target_ids.append((direct_id, 'direct', 0))
            if include_related:
                target_ids.extend((target_id, 'related', 1)
                                  for target_id in mapping.get(f'{target_key}_related', []))

            concept = mapping.get('concept', '')
            concept_rank = 0 if concept and _norm(source_instruction_id).endswith(_norm(concept)) else 1
            for target_id, relation, relation_rank in target_ids:
                target = instruction_by_id.get(target_id)
                if not target or _crossref_vendor_key(target.get('vendor')) != target_key:
                    continue
                if target_family and not _family_match(target, target_family):
                    continue
                candidates.append((relation_rank, concept_rank, row_index,
                                   source, target, mapping, relation))

    candidates.sort(key=lambda item: (item[0], item[1], item[2], _norm(item[4].get('id', ''))))
    results = []
    seen = set()
    for _, _, _, source, target, mapping, relation in candidates:
        result_key = (source.get('id'), target.get('id'), relation)
        if result_key in seen:
            continue
        seen.add(result_key)

        source_summary = _instruction_summary(source, detail)
        target_summary = _instruction_summary(target, detail)
        source_sources = [{**item, 'role': 'source'} for item in source_summary.pop('sources')]
        target_sources = [{**item, 'role': 'target'} for item in target_summary.pop('sources')]
        for summary in (source_summary, target_summary):
            if (summary.get('description') and
                    summary['description'].rstrip('.') == summary.get('name', '').rstrip('.')):
                del summary['description']
        results.append({
            'id': target.get('id'),
            'concept': mapping.get('concept'),
            'match_type': relation,
            'source': source_summary,
            'target': target_summary,
            'note': mapping.get('note'),
            'sources': source_sources + target_sources,
        })
        if len(results) >= limit:
            break

    return {
        'source_query': {'source_id': source_id, 'mnemonic': mnemonic,
                         'vendor': source_vendor, 'family': source_family},
        'target_query': {'vendor': target_vendor, 'family': target_family},
        'count': len(results),
        'results': results,
        'hint': None if results else
                'No equivalent in the target vendor/family according to the cross-reference data.',
        'crossref_path': CROSSREF_PATH.relative_to(ROOT).as_posix(),
        'note': 'Functional match only; check differences and operands before conversion. Sources have source/target roles. detail=true adds semantics. ' + NOTE,
    }


_ADDR = re.compile(r'^\s*([A-Za-z]+)\s*([0-9A-Fa-f]+)\s*$')
_BYTE_BIT_ADDR = re.compile(
    r'%?\s*(?P<area>SM|AI|AQ|[IQMVSL])\s*(?:(?P<size>[BWD])\s*(?P<wide_byte>[0-9]+)'
    r'|(?P<byte>[0-9]+)\s*\.\s*(?P<bit>[0-9]+))\s*(?P<physical>:\s*P)?',
    re.IGNORECASE,
)
_DB_ADDR = re.compile(
    r'%?\s*DB\s*(?P<number>[0-9]+)(?:\s*\.\s*DB(?P<size>[XBWD])\s*(?P<byte>[0-9]+)'
    r'(?:\s*\.\s*(?P<bit>[0-9]+))?)?',
    re.IGNORECASE,
)
_WIDTH_BITS = {'X': 1, 'B': 8, 'W': 16, 'D': 32}
_ELEMENT_ADDR = re.compile(r'%?\s*(HC|AC|T|C)\s*([0-9]+)', re.IGNORECASE)
_CPU_GROUP = re.compile(r'\(CPU ([^)]+)\)$')
_OMRON_ADDR = re.compile(r'\s*(CIO|TR|IR|DR|TK|[WHATCD])?\s*([0-9]+)(?:\.([0-9]{1,2}))?\s*', re.IGNORECASE)


def _parse_byte_bit(address: str) -> tuple[str, dict] | None:
    canonical = address.strip().upper()
    element = _ELEMENT_ADDR.fullmatch(canonical)
    if element:
        area, number = element.groups()
        return area + number, {'area': area, 'element': int(number)}
    db = _DB_ADDR.fullmatch(canonical)
    if db:
        area, physical = 'DB', False
        number, size, byte, bit = db.group('number', 'size', 'byte', 'bit')
        if (size == 'X') != (bit is not None):
            return None
    else:
        match = _BYTE_BIT_ADDR.fullmatch(canonical)
        if not match:
            return None
        area, size, wide_byte, byte, bit, direct = match.groups()
        if area in ('AI', 'AQ') and size != 'W':
            return None
        physical = direct is not None
        if physical and area not in ('I', 'Q'):
            return None
        number, byte = None, byte or wide_byte
    parsed = {
        'area': area, 'byte': int(byte) if byte is not None else None,
        'bit': int(bit) if bit is not None else None,
        'width_bits': 1 if bit is not None else _WIDTH_BITS.get(size),
        'db_number': int(number) if number is not None else None,
        'physical': physical,
    }
    return re.sub(r'\s+', '', canonical).lstrip('%'), parsed


def _map_omron_address(address: str, mp: dict, model: str) -> dict:
    match = _OMRON_ADDR.fullmatch(address or '')
    if not match:
        return {'error': f'Invalid Omron address: {address!r}.'}
    prefix, number, bit = match.groups()
    prefix = (prefix or 'CIO').upper()
    value = int(number)
    bit = int(bit) if bit is not None else None
    if bit is not None and (prefix not in ('CIO', 'W', 'H', 'A') or bit > 15):
        return {'error': 'Omron word.bit applies only to CIO, W, H, A with bit 00-15.'}
    is_element = prefix in ('T', 'C', 'TR', 'IR', 'DR', 'TK')
    parsed = {'area': prefix, 'element' if is_element else 'word': value,
              'bit': bit}
    if prefix not in ('T', 'C'):
        parsed['width_bits'] = 1 if bit is not None else {'TR': 1, 'TK': 1, 'IR': 32}.get(prefix, 16)
    canonical = f'{prefix}{value:04d}' if prefix in ('T', 'C') else (
        f'TK{value:02d}' if prefix == 'TK' else f'{prefix}{" " if prefix == "CIO" else ""}{value}')
    if bit is not None:
        canonical += f'.{bit:02d}'
    results = []
    for reg in mp['regions']:
        if reg['prefix'] != prefix or not reg['start'] <= value <= reg['end']:
            continue
        if prefix == 'D':
            if (model.startswith('cp1h') or model.startswith('cp1lm')) and reg['name'].endswith('(CP1L L)'):
                continue
            if model.startswith('cp1ll') and reg['name'].endswith('(CP1H, CP1L M)'):
                continue
        results.append({'family': mp['family'], 'map_id': mp['id'], 'value': value,
                        'region': reg, 'parsed': parsed, 'sources': _with_titles(mp['sources']),
                        'verification': _verification_brief(mp['verification'])})
    result = {'address': canonical, 'count': len(results), 'results': results, 'parsed': parsed,
              'hint': None if results else 'Outside the Omron memory range of the selected model.', 'note': NOTE}
    if prefix in ('T', 'C'):
        result['address_note'] = 'The same number addresses the 16-bit PV and the 1-bit Completion Flag; the operand decides which.'
    elif prefix == 'D' and model in ('', 'cp1', 'cp1l', 'omron', 'omroncp1memory', 'cp1hcp1l'):
        result['address_note'] = 'CP1L L and CP1L M have different DM ranges; pass a specific model.'
    return result


_FP0R_MODELS = {'c10', 'c14', 'c16', 'c32', 't32', 'f32'}
_FP0R_ADDR = re.compile(r'\s*(WX|WY|WR|WL|DT|LD|SV|EV|[XYRLTCI])\s*([0-9A-F]+)\s*', re.IGNORECASE)


def _map_fp0r_address(address: str, mp: dict, model: str) -> dict:
    match = _FP0R_ADDR.fullmatch(address or '')
    if not match:
        return {'error': f'Invalid FP0R device address: {address!r}.'}
    prefix, suffix = (part.upper() for part in match.groups())
    if prefix in ('X', 'Y', 'R', 'L'):
        if suffix[:-1] and not suffix[:-1].isdigit():
            return {'error': 'FP0R relay address uses a decimal word and one hexadecimal bit digit.'}
        word, bit = int(suffix[:-1] or '0'), int(suffix[-1], 16)
        value = word * 16 + bit
        parsed = {'area': prefix, 'word': word, 'bit': bit, 'width_bits': 1}
        canonical = f'{prefix}{word if word else ""}{bit:X}'
    elif prefix == 'I':
        if len(suffix) != 1:
            return {'error': 'FP0R index register uses one hexadecimal digit (I0–ID).'}
        value = int(suffix, 16)
        parsed = {'area': prefix, 'element': value, 'width_bits': 16}
        canonical = f'I{value:X}'
    else:
        if not suffix.isdigit():
            return {'error': 'FP0R word and timer/counter numbers are decimal.'}
        value = int(suffix)
        parsed = {'area': prefix, 'element' if prefix in ('T', 'C') else 'word': value,
                  'width_bits': 1 if prefix in ('T', 'C') else 16}
        canonical = f'{prefix}{value}'
    regions = []
    for reg in mp['regions']:
        if reg['prefix'] != prefix or not reg['start'] <= value <= reg['end']:
            continue
        group = re.search(r'\(([CTF]\d+(?:/[CTF]\d+)*)\)$', reg['name'])
        if group and model in _FP0R_MODELS and model.upper() not in group[1].split('/'):
            continue
        regions.append(reg)
    # Specific documented special devices override the conservative enclosing region.
    if any(reg['access'] != 'reserved' for reg in regions):
        regions = [reg for reg in regions if reg['access'] != 'reserved']
    results = [{'family': mp['family'], 'map_id': mp['id'], 'value': value,
                'region': reg, 'parsed': parsed, 'sources': _with_titles(mp['sources']),
                'verification': _verification_brief(mp['verification'])} for reg in regions]
    result = {'address': canonical, 'count': len(results), 'results': results, 'parsed': parsed,
              'hint': None if results else 'Outside documented FP0R range for the selected model.',
              'note': NOTE}
    if prefix in ('T', 'C'):
        result['address_note'] = 'Factory allocation only. System register 5 sets counter start; SV/EV are 16-bit words.'
    return result


def _verification_brief(verification):
    """Status only; the constant limitations live in NOTE / the skill."""
    return {'status': verification.get('status')} if isinstance(verification, dict) else verification


_ADDRESS_RULES = (
    ('mitsubishi', 'X/Y device numbers are octal (X10 follows X7). Timer time base depends on the number range; '
                   'check retentive/latch ranges for the exact model. Cite the manual of the asked family (FX5U != FX3U != FX2N).'),
    ('siemens_s7_1200', 'Byte-based addressing: I0.0, IW64, MD20, I0.3:P, DB5.DBX2.1. Mitsubishi-style M100 is not MB100.'),
    ('siemens_s7_200', 'VB/VW/VD, AIW (even bytes), SM, T37/C10/HC0/AC0. Pass the CPU model as family (e.g. SR30).'),
    ('veichi', 'X/Y are octal; pass family VC1S or VC1. T0-209 = 100 ms, T210-251 = 10 ms, T252-255 = 1 ms.'),
)


def map_address(address: str, family: str | None = None) -> dict:
    out = _map_address_core(address, family)
    results = out.get('results') if isinstance(out, dict) else None
    seen_sources = {}
    for index, result in enumerate(results or []):
        if 'sources' in result:
            key = json.dumps(result['sources'], sort_keys=True)
            if key in seen_sources:
                result['sources_from_result'] = seen_sources[key]
                del result['sources']
            else:
                seen_sources[key] = index
        if result.get('parsed') is not None and result['parsed'] == out.get('parsed'):
            del result['parsed']
    if results and 'rule' not in out:
        map_id = results[0].get('map_id', '')
        for prefix, text in _ADDRESS_RULES:
            if map_id.startswith(prefix):
                out['rule'] = text
                break
    return out


def _map_address_core(address: str, family: str | None = None) -> dict:
    model = _norm(family)
    fp0r = next((mp for mp in _maps() if mp['id'] == 'panasonic_fp0r_devices'), None)
    fp_model = re.sub(r'^(?:panasonic)?fp0r(?:cpu)?', '', model)
    if fp0r and (model in ('panasonic', 'fp0r', 'panasonicfp0rdevices', 'fp0rc10c14c16c32t32f32')
                 or fp_model in _FP0R_MODELS or model == 'panasonicfp0r'):
        return _map_fp0r_address(address, fp0r, fp_model)
    omron = next((mp for mp in _maps() if mp['id'] == 'omron_cp1_memory'), None)
    if omron and (model in ('omron', 'cp1', 'cp1hcp1l', 'omroncp1memory')
                  or model.startswith(('cp1h', 'cp1l'))):
        return _map_omron_address(address, omron, model)
    legacy = _map_address_legacy(address, family)
    if family:
        return legacy
    additional = []
    if omron:
        additional.append(_map_omron_address(address, omron, ''))
    if fp0r:
        additional.append(_map_fp0r_address(address, fp0r, ''))
    for result in additional:
        if not result.get('count'):
            continue
        if not legacy.get('count'):
            legacy = result
        else:
            legacy['results'].extend(result['results'])
            legacy['count'] += result['count']
    return legacy


def _map_address_legacy(address: str, family: str | None = None) -> dict:
    maps = []
    model = _norm(family)
    for mp in _maps():
        if mp['id'] in ('omron_cp1_memory', 'panasonic_fp0r_devices'):
            continue
        if mp['id'] == 'veichi_vc_devices' and model in {'vc1s', 'vc1'}:
            other_model = 'VC1' if model == 'vc1s' else 'VC1S'
            regions = [reg for reg in mp['regions'] if not reg['name'].endswith(f'({other_model})')]
            maps.append({**mp, 'regions': regions})
        elif not family or model in _norm(mp.get('family', '') + mp['id']):
            maps.append(mp)
        elif mp['id'] == 'siemens_s7_200_smart_memory':
            model = re.sub(r'^(?:s7200smart)?(?:cpu)?', '', _norm(family))
            groups = [_CPU_GROUP.search(reg['name']) for reg in mp['regions']]
            models = [{_norm(cpu) for cpu in group[1].split(', ')} if group else set()
                      for group in groups]
            if any(model in group for group in models):
                regions = [reg for reg, group in zip(mp['regions'], models) if not group or model in group]
                maps.append({**mp, 'regions': regions})
    suffix_match = _ADDR.match(address or '')
    byte_bit = _parse_byte_bit(address or '') if any(mp.get('addressing') == 'byte_bit' for mp in maps) else None
    has_suffix_map = any(mp.get('addressing') != 'byte_bit' for mp in maps)
    if not byte_bit and not (suffix_match and (has_suffix_map or not maps)):
        err = {'error': f'Invalid address: {address!r}. Valid forms: X17, D200, I0.0, IW64, Q0.1:P, DB5.DBX2.1, AIW16, T37.'}
        if suffix_match and suffix_match[1].upper() == 'M' and not has_suffix_map:
            if maps and all(mp['id'] == 'siemens_s7_200_smart_memory' for mp in maps):
                err['hint'] = ('S7-200 SMART uses byte.bit or B/W/D, e.g. M10.0 or MB10. '
                               'Pick a byte in M0.0-M31.7.')
            else:
                err['hint'] = ('Siemens addresses are byte-based: add a bit (M100.0) or a width B/W/D (MB100, MW100, MD100). '
                               'Mitsubishi-style M100 is bit 100 and is not equivalent to MB100.')
        return err
    if not maps:
        return {'error': f'No memory map for {family!r}.', 'available': [mp['family'] for mp in _maps()]}

    extra = {}
    byte_bit_hint = None
    if byte_bit:
        canonical, parsed = byte_bit
        extra['parsed'] = parsed
        area, byte, bit, width, db_number, physical, element = (
            parsed.get(key) for key in ('area', 'byte', 'bit', 'width_bits', 'db_number', 'physical', 'element')
        )
        if bit is not None and bit > 7:
            return {'error': f'Invalid address: bit {bit} is outside 0-7.', **extra}
        region_prefix = f'{area}:P' if physical else area
        if area in ('AI', 'AQ') and byte % 2:
            return {'error': f'Invalid address: {area}W must start at an even byte.', **extra}
        value = element if element is not None else db_number if area == 'DB' else byte
        last = value
        if element is None and area not in ('DB', 'AI', 'AQ'):
            last += max(1, width // 8) - 1
        if area == 'DB' and byte is not None:
            extra['address_note'] = 'Absolute DBX/DBB/DBW/DBD operands need Standard block access. Confirm attributes and offsets in your project DB.'
    else:
        prefix, suffix = suffix_match.groups()
        canonical = f'{prefix.upper()}{suffix}'

    results = []
    for mp in maps:
        if mp.get('addressing') == 'byte_bit':
            if not byte_bit:
                continue
            regions = [reg for reg in mp['regions'] if reg['prefix'].upper() == region_prefix
                       and (reg.get('addressing') == 'element') == (element is not None)]
            for reg in regions:
                if reg['start'] <= value <= last <= reg['end']:
                    results.append({'family': mp['family'], 'map_id': mp['id'], 'value': value, 'region': reg,
                                    'sources': _with_titles(mp['sources']), 'verification': _verification_brief(mp['verification'])})
            if area == 'DB':
                byte_bit_hint = ('The manual pages give no DB number range; only the syntax is recognised.'
                                 if not regions else f'DB number {db_number} is outside the memory map range.')
                if not regions:
                    extra['sources'] = _with_titles(mp['sources'])
            elif element is not None:
                byte_bit_hint = f'Element number {region_prefix}{value} is outside the range recorded for this CPU family.'
            elif regions:
                byte_bit_hint = f'Byte range {value}-{last} crosses the {region_prefix} region boundary in the memory map.'
            else:
                byte_bit_hint = f'The memory map has no absolute {region_prefix} region.'
            continue
        if not suffix_match:
            continue
        prefix, suffix = suffix_match.groups()
        prefix = prefix.upper()
        for reg in mp.get('regions', []):
            if reg.get('prefix', '').upper() != prefix:
                continue
            radix = int(reg.get('radix', 10))
            try:
                value = int(suffix, radix)
            except ValueError:
                results.append({'family': mp['family'], 'region': reg['name'], 'error': f'Suffix {suffix} is invalid in radix {radix}.'})
                continue
            if reg['start'] <= value <= reg['end']:
                results.append({'family': mp['family'], 'map_id': mp['id'], 'value': value, 'region': reg,
                                'sources': _with_titles(mp.get('sources', [])), 'verification': _verification_brief(mp.get('verification'))})
    in_range = [r for r in results if 'error' not in r]
    shared = {}
    if len(results) > 1:
        for key in ('sources', 'verification'):
            first = results[0].get(key)
            if first is not None and all(r.get(key) == first for r in results):
                shared[key] = first
                for r in results:
                    del r[key]
    return {'address': canonical, 'count': len(in_range), 'results': results, **shared,
            'hint': None if in_range else byte_bit_hint or 'Not in any recorded region (or wrong radix). Check the CPU family.',
            'note': NOTE, **extra}


def search_manual(query: str, vendor: str | None = None, family: str | None = None, doc_type: str | None = None,
                  priority: str | None = None, limit: int = 5) -> dict:
    if not DB_PATH.exists():
        return {'error': '60_index/library.db is missing. Run: python tools/index_library.py --session Sxx --rebuild'}
    try:
        rows = _search.search(DB_PATH, query, vendor=vendor, family=family, priority=priority, doc_type=doc_type,
                              limit=max(1, min(limit, 20)))
    except sqlite3.Error as exc:
        return {'error': f'Cannot open 60_index/library.db ({exc}).',
                'fallback': 'Look up the doc_id in tracking/registry.csv, then search 10_processed/text/<group>/<doc_id>.md directly '
                            '(<!-- page: N --> markers give page numbers). State that you used this fallback.'}
    fields = ('doc_id', 'page_start', 'page_end', 'vendor', 'family', 'section', 'snippet')
    results = [{key: row[key] for key in fields} for row in rows]
    return {'count': len(results), 'results': results,
            'hint': None if results else 'No results. Terms are ANDed: drop words or use the exact English manual term.',
            'note': 'Page numbers are PDF pages, which may differ from printed pages.'}


_SEVERITY = {'info': 0, 'warning': 1, 'error': 2}


def get_template(template_id: str | None = None, query: str | None = None, group: str | None = None,
                 profile: str | None = None, formats=None, include_conformance: bool = False, limit: int = 10) -> dict:
    return _templates.get_template(template_id=_templates.normalize_template_id(template_id), query=query, group=group, profile=profile, formats=formats,
                                   include_conformance=include_conformance, limit=max(1, min(int(limit), 72)))


def validate_code(ladder_ir=None, template_id: str | None = None, testcases=None, run_lint: bool = True,
                  st_code: str | None = None, lint_level: str = 'warning',
                  interface=None) -> dict:
    out = _validate.validate_code(ladder_ir=ladder_ir, template_id=_templates.normalize_template_id(template_id), testcases=testcases,
                                  run_lint=run_lint, st_code=st_code, interface=interface)
    floor = _SEVERITY.get(lint_level, 1)
    hidden = [f for f in out.get('lint', []) if _SEVERITY.get(f.get('severity'), 0) < floor]
    if hidden:
        out['lint'] = [f for f in out['lint'] if _SEVERITY.get(f.get('severity'), 0) >= floor]
        out['lint_hidden'] = f'{len(hidden)} findings below {lint_level} hidden (lint_level=info shows them).'
    # Passing cases are represented by their count; keep actionable failures.
    out['tests']['cases'] = [c for c in out['tests']['cases'] if c['status'] != 'pass']
    out.pop('not_tested', None)
    out['note'] = out['note'].replace(_validate.NOTE, 'Model checks only; verify safety, IDE build and real PLC timing/I/O.')
    if 'st' in out:
        # ST diagnostics are also reported in errors or lint; keep the latter as canonical.
        out['st'].pop('diagnostics', None)
    return out


def convert_ladder(ladder_ir=None, template_id: str | None = None, targets=None) -> dict:
    out = _convert.convert_ladder(ladder_ir=ladder_ir, template_id=_templates.normalize_template_id(template_id), targets=targets)
    if 'outputs' in out:
        if 'fx3u_il' not in out['outputs']:
            out.pop('bindings_fx3u', None)
        for output in out['outputs'].values():
            output.pop('lines', None)
        out['note'] = 'Generated from IR; templates software-checked (ST/IL). Conversion scan/XSD/IDE/PLC untested; review safety and test on target.'
    return out


STR = {'type': 'string'}
IR_ARG = {'description': 'Ladder-IR object/string (20_structured/schemas/ladder_ir.schema.json; core_scan_v1 or analog_v1).'}
TOOLS = {
    'list_sources': (list_sources, 'List instruction groups, maps, templates and coverage gaps. Call first.',
                     {'type': 'object', 'properties': {'detail': {'type': 'boolean', 'default': False, 'description': 'true = include instruction categories'}}}),
    'get_instruction': (get_instruction, 'Look up a normalized PLC instruction (IEC 61131-3, PLCopen Motion, Mitsubishi FX5, Siemens S7-1200, Veichi VC, Omron CP1E, Panasonic FP0R, AutomationDirect DL405): operands, data types, semantics, examples, source doc_id + page. Use English terms or a mnemonic. An exact mnemonic returns compact records (operands, semantics, 1 example per language); a keyword query returns summaries; full=true returns raw JSON.',
                        {'type': 'object', 'properties': {
                            'mnemonic': {**STR, 'description': 'e.g. ADD, DMOV, TON, MC_MoveAbsolute'},
                            'family': {**STR, 'description': 'substring filter: FX5, iec, plcopen, s7-1200, omron'},
                            'query': {**STR, 'description': 'English keywords when the mnemonic is unknown (name, category, description)'},
                            'limit': {'type': 'integer', 'description': 'default 10 for mnemonic, 5 for query'},
                            'full': {'type': 'boolean', 'description': 'true = full record, false = summary; default depends on the lookup'}}}),
    'crossref_lookup': (crossref_lookup, 'Equivalents across IEC, FX5, S7-1200, VC, CP1E, FP0R, DL405; differences and citations for both sides. detail=true adds operands/semantics.',
                        {'type': 'object', 'required': ['target_vendor'],
                         'anyOf': [{'required': ['source_id']}, {'required': ['mnemonic']}],
                         'properties': {
                             'source_id': {**STR, 'description': 'e.g. iec1996_and'},
                             'mnemonic': {**STR, 'description': 'e.g. AND, R_TRIG'},
                             'source_vendor': STR,
                             'source_family': STR,
                             'target_vendor': STR,
                             'target_family': STR,
                             'include_related': {'type': 'boolean', 'default': False},
                             'detail': {'type': 'boolean', 'default': False},
                             'limit': {'type': 'integer', 'default': 10},
                         }}),
    'get_error_code': (get_error_code, 'Error code, recovery and citations; combined ErrorBits return known bits.',
                       {'type': 'object', 'required': ['code'], 'properties': {
                           'code': {**STR, 'description': 'e.g. 16#0000_0001, 0000 0001, 1 or 0x1'},
                           'family': STR, 'block': {**STR, 'description': 'e.g. PID_Compact'}}}),
    'map_address': (map_address, 'Memory regions and citations for FX, S7-1200/200 SMART, VC, CP1H/CP1L, FP0R. X/Y octal on FX/VC; Siemens byte.bit or B/W/D; Omron word.bit (0-15). Specify CPU/model. sources_from_result is a zero-based results index; shared parsed data is at top level.',
                    {'type': 'object', 'required': ['address'], 'properties': {
                        'address': {**STR, 'description': 'e.g. X17, I0.0, IW64, Q0.1:P, DB5.DBX2.1, VD100, AIW16, T37, CIO 0.00, W5.03, D200, A500.12'},
                        'family': {**STR, 'description': 'e.g. FX3U, FX1S, FX1N, FX2N, S7-1200, S7-200 SMART, SR20, CR40, VC1S, CP1H, CP1L, CP1L L, CP1L M, FP0R'}}}),
    'search_manual': (search_manual, 'Full-text search over the 514 indexed manuals; returns snippets with doc_id + page. Keywords are ANDed; use English manual terms or a mnemonic.',
                      {'type': 'object', 'required': ['query'], 'properties': {
                          'query': STR, 'vendor': {**STR, 'description': 'mitsubishi, siemens, omron, panasonic, veichi, inovance, automationdirect, plcopen, codesys...'},
                          'family': {**STR, 'description': 'family substring, e.g. FX5, S7-1200'},
                          'doc_type': STR, 'priority': {**STR, 'description': 'A, B or C'},
                          'limit': {'type': 'integer', 'default': 5}}}),
    'get_template': (get_template, 'Search software-checked PLC templates or fetch by template_id. Default detail includes metadata, source pages, ST and an ordered rung_table for Ladder rendering. AND/OR represent series/parallel, NOT represents NC. TON/CTU are called every scan; CTU reset has priority.',
                     {'type': 'object', 'properties': {
                         'template_id': {**STR, 'description': 'e.g. star_delta, g01_star_delta, G01_basic/star_delta'},
                         'query': {**STR, 'description': 'e.g. star delta, pump duty standby, modbus timeout, recipe'},
                         'group': {**STR, 'description': 'group substring: G01..G10, analog, motion, projects, textbook...'},
                         'profile': {**STR, 'description': 'core_scan_v1 or analog_v1'},
                         'formats': {'description': "Explicit files: readme, st, ladder_ir, fx3u_il, plcopen_xml, siemens_lad, testcases, vendor_notes; or 'all'. Omit for ST and rung_table.",
                                     'anyOf': [STR, {'type': 'array', 'items': STR}]},
                         'include_conformance': {'type': 'boolean', 'default': False},
                         'limit': {'type': 'integer', 'default': 10}}}),
    'validate_code': (validate_code, 'Check Ladder-IR schema, semantics, lint and ST/FX3U IL model tests; or handwritten CODESYS Standard ST with line:column diagnostics and interpreter tests. Cases list failures/errors only; lint_level=info shows all warnings. Software checks only; no IDE/PLC test.',
                      {'type': 'object', 'properties': {
                          'ladder_ir': IR_ARG,
                          'template_id': {**STR, 'description': 'Re-check an existing template (instead of ladder_ir)'},
                          'testcases': {'description': 'Object or JSON string in the 30_templates testcases.json format (cases[].steps[].in/expect, invariants)'},
                          'run_lint': {'type': 'boolean', 'default': True},
                          'lint_level': {**STR, 'enum': ['info', 'warning', 'error'], 'default': 'warning'},
                          'st_code': {**STR, 'description': 'Hand-written ST (PROGRAM ... END_PROGRAM), used instead of ladder_ir; add testcases to simulate'},
                          'interface': {'description': 'Optional for st_code: required variables {name,type,role} or a testcases.json object'}}}),
    'convert_ladder': (convert_ladder, 'Validate IR and emit requested ST (CODESYS), FX3U IL (GX Works), PLCopen LD XML or Siemens LAD (manual TIA networks), with warnings and FX3U bindings when requested.',
                       {'type': 'object', 'properties': {
                           'ladder_ir': IR_ARG,
                           'template_id': {**STR, 'description': 'Convert an existing template (instead of ladder_ir)'},
                           'targets': {'description': 'st, fx3u_il, plcopen_xml, siemens_lad (or aliases mitsubishi, il, codesys, xml, siemens, tia). Default: all',
                                       'anyOf': [STR, {'type': 'array', 'items': STR}]}}}),
}


def _compact(data):
    """Deduplicate citation titles and omit optional empty metadata without mutating input."""
    docs: dict[str, str] = {}
    optional = {'hint', 'note', 'alias_en', 'block', 'description', 'limitations',
                'warnings', 'diagnostics', 'constraints', 'recovery_steps', 'origin',
                'source_id', 'mnemonic', 'vendor', 'family',
                'bit', 'byte', 'db_number', 'width_bits'}

    def walk(node):
        if isinstance(node, dict):
            node = dict(node)
            if 'doc_id' in node and 'page_start' in node:
                title = node.pop('title', None)
                node.pop('path', None)
                if title:
                    docs.setdefault(node['doc_id'], title)
            return {key: walk(value) for key, value in node.items()
                    if not (key in optional and (value is None or value == '' or value == [] or value == {}))}
        elif isinstance(node, list):
            return [walk(value) for value in node]
        return node

    data = walk(data)
    if docs and isinstance(data, dict):
        data['docs'] = {**data.get('docs', {}), **docs}
    return data


def dumps(data) -> str:
    return json.dumps(data, ensure_ascii=False, separators=(',', ':'))


_VI_RE = re.compile('[ạảãàáâấầẩẫậắằẳẵặẹẻẽèéêếềểễệỉĩịọỏõòóôốồổỗộơớờởỡợụủũùúưứừửữựỳýỷỹỵđ]', re.I)


def _has_vi(v) -> bool:
    return isinstance(v, str) and bool(_VI_RE.search(v))


def call_tool(name: str, args: dict) -> dict:
    if name not in TOOLS:
        raise KeyError(f'Unknown tool: {name}')
    res = TOOLS[name][0](**(args or {}))
    bad = [k for k in ('query', 'mnemonic', 'template_id', 'group') if _has_vi((args or {}).get(k))]
    if bad and isinstance(res, dict):
        res['language_warning'] = 'Non-English text in ' + ', '.join(bad) + '. The library is English-only: retry with English manual terms.'
    return _compact(res)


# ---------------------------------------------------------------- JSON-RPC stdio

def _reply(id_, result=None, error=None):
    msg = {'jsonrpc': '2.0', 'id': id_}
    msg['error' if error else 'result'] = error or result
    sys.stdout.write(dumps(msg) + '\n')
    sys.stdout.flush()


def handle(msg: dict) -> None:
    method, id_ = msg.get('method'), msg.get('id')
    if id_ is None:  # notification
        return
    params = msg.get('params') or {}
    if method == 'initialize':
        _reply(id_, {'protocolVersion': params.get('protocolVersion', '2025-06-18'),
                     'capabilities': {'tools': {}}, 'serverInfo': SERVER,
                     'instructions': 'PLC knowledge library (English-only). Call list_sources first; always cite doc_id + page from results (titles are in `docs`).'})
    elif method == 'ping':
        _reply(id_, {})
    elif method == 'tools/list':
        _reply(id_, {'tools': [{'name': n, 'description': d, 'inputSchema': s} for n, (_, d, s) in TOOLS.items()]})
    elif method == 'tools/call':
        try:
            data = call_tool(params.get('name'), params.get('arguments') or {})
            _reply(id_, {'content': [{'type': 'text', 'text': dumps(data)}],
                         'isError': 'error' in data})
        except Exception as e:  # return the error to the model instead of crashing the server
            _reply(id_, {'content': [{'type': 'text', 'text': f'{type(e).__name__}: {e}'}], 'isError': True})
    else:
        _reply(id_, error={'code': -32601, 'message': f'Method not found: {method}'})


def serve() -> None:
    sys.stdin.reconfigure(encoding='utf-8')
    sys.stdout.reconfigure(encoding='utf-8', newline='\n')
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            _reply(None, error={'code': -32700, 'message': 'Parse error'})
            continue
        handle(msg)


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'call':
        sys.stdout.reconfigure(encoding='utf-8')
        # JSON argument: a string, '@file.json' (avoids PowerShell quote loss) or '-' (read stdin)
        raw = sys.argv[3] if len(sys.argv) > 3 else '{}'
        if raw == '-':
            raw = sys.stdin.read()
        elif raw.startswith('@'):
            raw = Path(raw[1:]).read_text(encoding='utf-8-sig')
        print(dumps(call_tool(sys.argv[2], json.loads(raw))))
    else:
        serve()
