"""PLC_LIBRARY MCP server (GĐ 8.0) – stdio JSON-RPC, không cần thư viện ngoài.

Chỉ đọc dữ liệu đã có: chỉ mục 60_index/library.db, 20_structured/instructions, 20_structured/memory_maps.
GĐ 8.1 (S42): get_template (30_templates), validate_code (Ladder-IR + lint + test mô phỏng), convert_ladder
(Ladder-IR -> ST/FX3U IL/PLCopen XML/mô tả Siemens LAD). Không ghi file.

Chạy bởi Claude Code qua .mcp.json. Thử tay:
    python tools/mcp_server.py call list_sources
    python tools/mcp_server.py call get_instruction "{\"mnemonic\": \"ADD\", \"family\": \"FX5\"}"
    python tools/mcp_server.py call map_address "{\"address\": \"X17\", \"family\": \"FX3U\"}"
    python tools/mcp_server.py call search_manual "{\"query\": \"TON timer\", \"vendor\": \"mitsubishi\"}"
    python tools/mcp_server.py call get_template "{\"query\": \"sao tam giac\"}"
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
DB_PATH = ROOT / '60_index/library.db'
NOTE = ('Dữ liệu ở mức verification.status ghi trong bản ghi (thường là source_checked: '
        'đã đối chiếu manual, CHƯA biên dịch trong IDE hoặc chạy trên PLC). Số trang là số thứ tự trang PDF, bắt đầu từ 1.')


def _norm(s: str) -> str:
    """Chữ thường, bỏ dấu tiếng Việt (đ→d), chỉ giữ a-z0-9."""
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
    """doc_id -> (title, path) từ registry, để trích nguồn dễ đọc."""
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
        return [{**record, 'sources': _with_titles(record['sources'])} for record in matches]

    value = _code_value(code)
    if value is not None:
        exact = [record for number, record in candidates if number == value]
        if exact:
            return {'code': code, 'value': value, 'results': results(exact)}
    if value is not None and value.bit_count() > 1:
        components = [record for number, record in candidates
                      if record['block'] and number.bit_count() == 1 and number & value]
        if components:
            return {'code': code, 'value': value, 'results': results(components),
                    'note': 'ErrorBits là tổ hợp OR. Kết quả gồm các bit thành phần đã có dữ liệu.'}
    return {'code': code, 'results': [],
            'hint': 'Không tìm thấy mã. Kiểm tra family, block và dùng 16# hoặc 0x để chỉ rõ mã hex.'}


def list_sources() -> dict:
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
    return {
        'instruction_groups': [{'group': k, **{**v, 'categories': sorted(v['categories'])}} for k, v in groups.items()],
        'error_codes': error_groups,
        'memory_maps': [{'id': m['id'], 'vendor': m.get('vendor'), 'family': m.get('family'), 'regions': len(m.get('regions', []))} for m in _maps()],
        'search_index': DB_PATH.exists(),
        'not_covered_yet': 'Siemens đã có PID_Compact, PID_3Step và PID_Temp. Chưa có PID basic functions, các hàm 11.5–11.12 của PID Control Function Manual, Motion S7-1500, bảng địa chỉ S7-1500 và Serialize/Scatter/Variant/Array. Veichi VC có 264 lệnh (toàn bộ chương 5 và 6, tới 6.23 DUTY) và bảng soft element VC1S/VC1; chưa có bảng VC2/VC3/VC5 và chương 7 SFC tutor; mã lỗi VC (65 mã: hệ thống, Modbus, bit SD) tra bằng get_error_code. Omron: 320 lệnh CP1E (tr.41–205 và 221–264: tiếp điểm, OUT/KEEP/SET/RSET/SETB, sequence control, timer/counter, mọi tiếp điểm so sánh, so sánh thời gian/CMP/ZCP, data movement/shift, ++/-- nhị phân và BCD, cộng, trừ nhị phân không carry, conversion, logic word, special math; chưa có trừ có carry/BCD, nhân, chia tr.206–220 và số thực tr.265 trở đi) và bảng vùng nhớ CP1H/CP1L (chưa có CP1E). Panasonic FP0R: 166 lệnh (chương 2–12: sequence, timer/counter, control, step ladder, subroutine, interrupt, SYS1/SYS2, so sánh, transfer, số học nhị phân và BCD; chưa có chương 13 trở đi) và bảng vùng nhớ FP0R C10–C32/T32/F32 (map_address: R10F, WR10, DT90000; family FP0R/C32/T32). AutomationDirect DL405: 100 IBox (hết manual IBox, tr.10–240); chưa có lệnh cơ bản và bảng V-memory. Inovance chưa có manual lệnh, chỉ tra qua search_manual.',
        'templates': {**_templates.get_template(limit=1)['groups'],
                      'tools': 'get_template (tìm/lấy mẫu), validate_code (kiểm Ladder-IR + lint + test mô phỏng), convert_ladder (IR -> ST/FX3U IL/PLCopen XML/Siemens LAD)',
                      'level': 'software_checked: mô hình ST + FX3U IL, chưa import/compile IDE, chưa chạy PLC thật'},
        'crossref': '20_structured/crossref/instruction_equivalents.json (IEC ↔ FX5 ↔ S7-1200 ↔ Veichi VC ↔ Omron CP1E ↔ Panasonic FP0R ↔ AD DL405)',
        'note': NOTE,
    }


def get_instruction(mnemonic: str = '', family: str | None = None, query: str | None = None, limit: int = 10, full: bool = True) -> dict:
    recs = [r for r in _instructions() if _family_match(r, family)]
    aliases = _aliases_en()
    hits = []
    if mnemonic:
        key = _norm(mnemonic)
        hits = [r for r in recs if _norm(r.get('mnemonic', '')) == key or _norm(r.get('id', '')).endswith(key)]
        hits = [r for r in hits if _norm(r.get('mnemonic', '')) == key] or hits
        # _norm bỏ ký hiệu (ST↑, ST/, LD>= đều thành chữ); ưu tiên khớp nguyên văn nếu có.
        exact = mnemonic.replace(' ', '').casefold()
        hits = [r for r in hits if r.get('mnemonic', '').replace(' ', '').casefold() == exact] or hits
    if not hits and (query or mnemonic):
        raw = [t.lower() for t in re.findall(r'\w+', query or mnemonic)]
        english = bool(query and raw and all(t.isascii() for t in raw))
        if english:
            raw = [t for t in raw if t not in _EN_STOPWORDS] or raw
        words = [(t, _norm(t)) for t in raw if _norm(t)]
        rawtoks = lambda s: {t.lower() for t in re.findall(r'\w+', s or '')}

        def score(r):  # (số từ khớp, điểm): tên đúng dấu 4, tên bỏ dấu 3, nhóm/mô tả 1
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
    hits = hits[:max(1, min(limit, 30))]
    out = []
    for r in hits:
        rec = {k: v for k, v in r.items() if not k.startswith('_')} if full else {
            k: r.get(k) for k in ('id', 'mnemonic', 'name', 'family', 'category')}
        rec['sources'] = _with_titles(r.get('sources', []))
        rec['json_path'] = r['_path']
        rec['alias_en'] = aliases.get(r['id'])
        out.append(rec)
    return {'count': len(out), 'results': out,
            'hint': None if out else 'Không có bản ghi cấu trúc. Dùng search_manual để tra manual gốc; nếu vẫn không có thì báo người dùng, không đoán.',
            'note': NOTE}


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
        return {'error': f'Địa chỉ Omron không hợp lệ: {address!r}.'}
    prefix, number, bit = match.groups()
    prefix = (prefix or 'CIO').upper()
    value = int(number)
    bit = int(bit) if bit is not None else None
    if bit is not None and (prefix not in ('CIO', 'W', 'H', 'A') or bit > 15):
        return {'error': 'Omron word.bit chỉ áp dụng CIO, W, H, A với bit 00–15.'}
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
                        'verification': mp['verification']})
    result = {'address': canonical, 'count': len(results), 'results': results, 'parsed': parsed,
              'hint': None if results else 'Ngoài dải vùng nhớ Omron của model đã chọn.', 'note': NOTE}
    if prefix in ('T', 'C'):
        result['address_note'] = 'Cùng số hiệu cho PV 16 bit và Completion Flag 1 bit; operand quyết định cách truy cập.'
    elif prefix == 'D' and model in ('', 'cp1', 'cp1l', 'omron', 'omroncp1memory', 'cp1hcp1l'):
        result['address_note'] = 'CP1L L và CP1L M có dải DM khác nhau; chọn model cụ thể.'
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
                'verification': mp['verification']} for reg in regions]
    result = {'address': canonical, 'count': len(results), 'results': results, 'parsed': parsed,
              'hint': None if results else 'Outside documented FP0R range for the selected model.',
              'note': NOTE}
    if prefix in ('T', 'C'):
        result['address_note'] = 'Factory allocation only. System register 5 sets counter start; SV/EV are 16-bit words.'
    return result


def map_address(address: str, family: str | None = None) -> dict:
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
        err = {'error': f'Địa chỉ không hợp lệ: {address!r}. Dạng hợp lệ: X17, D200, I0.0, IW64, Q0.1:P, DB5.DBX2.1, AIW16, T37.'}
        if suffix_match and suffix_match[1].upper() == 'M' and not has_suffix_map:
            if maps and all(mp['id'] == 'siemens_s7_200_smart_memory' for mp in maps):
                err['hint'] = ('S7-200 SMART dùng byte.bit hoặc B/W/D, ví dụ M10.0 hoặc MB10. '
                               'Chọn byte trong dải M0.0–M31.7.')
            else:
                err['hint'] = ('Siemens địa chỉ theo byte: thêm bit (M100.0) hoặc độ rộng B/W/D (MB100, MW100, MD100). '
                               'M100 kiểu Mitsubishi là bit thứ 100, không tương đương MB100.')
        return err
    if not maps:
        return {'error': f'Chưa có bảng vùng nhớ cho {family!r}.', 'available': [mp['family'] for mp in _maps()]}

    extra = {}
    byte_bit_hint = None
    if byte_bit:
        canonical, parsed = byte_bit
        extra['parsed'] = parsed
        area, byte, bit, width, db_number, physical, element = (
            parsed.get(key) for key in ('area', 'byte', 'bit', 'width_bits', 'db_number', 'physical', 'element')
        )
        if bit is not None and bit > 7:
            return {'error': f'Địa chỉ không hợp lệ: bit {bit} nằm ngoài dải 0–7.', **extra}
        region_prefix = f'{area}:P' if physical else area
        if area in ('AI', 'AQ') and byte % 2:
            return {'error': f'Địa chỉ không hợp lệ: {area}W phải bắt đầu tại byte chẵn.', **extra}
        value = element if element is not None else db_number if area == 'DB' else byte
        last = value
        if element is None and area not in ('DB', 'AI', 'AQ'):
            last += max(1, width // 8) - 1
        if area == 'DB' and byte is not None:
            extra['address_note'] = 'Operand tuyệt đối DBX/DBB/DBW/DBD dùng với Standard block access. Xác nhận thuộc tính và offset trong DB của dự án.'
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
                                    'sources': _with_titles(mp['sources']), 'verification': mp['verification']})
            if area == 'DB':
                byte_bit_hint = ('Manual không nêu dải số hiệu DB trong các trang nguồn; chỉ nhận diện cú pháp.'
                                 if not regions else f'Số hiệu DB {db_number} nằm ngoài dải của bảng vùng nhớ.')
                if not regions:
                    extra['sources'] = _with_titles(mp['sources'])
            elif element is not None:
                byte_bit_hint = f'Số hiệu phần tử {region_prefix}{value} nằm ngoài phạm vi đã lập cho dòng CPU này.'
            elif regions:
                byte_bit_hint = f'Dải byte {value}–{last} vượt biên vùng {region_prefix} trong bảng vùng nhớ.'
            else:
                byte_bit_hint = f'Bảng vùng nhớ không có vùng địa chỉ tuyệt đối {region_prefix}.'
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
                results.append({'family': mp['family'], 'region': reg['name'], 'error': f'Hậu tố {suffix} không hợp lệ ở hệ cơ số {radix}.'})
                continue
            if reg['start'] <= value <= reg['end']:
                results.append({'family': mp['family'], 'map_id': mp['id'], 'value': value, 'region': reg,
                                'sources': _with_titles(mp.get('sources', [])), 'verification': mp.get('verification')})
    in_range = [r for r in results if 'error' not in r]
    return {'address': canonical, 'count': len(in_range), 'results': results,
            'hint': None if in_range else byte_bit_hint or 'Không thuộc vùng nào trong các bảng đã có (hoặc sai hệ cơ số). Kiểm tra đúng dòng CPU.',
            'note': NOTE, **extra}


def search_manual(query: str, vendor: str | None = None, family: str | None = None, doc_type: str | None = None,
                  priority: str | None = None, limit: int = 5) -> dict:
    if not DB_PATH.exists():
        return {'error': '60_index/library.db chưa có. Chạy: python tools/index_library.py --session Sxx --rebuild'}
    try:
        rows = _search.search(DB_PATH, query, vendor=vendor, family=family, priority=priority, doc_type=doc_type,
                              limit=max(1, min(limit, 20)))
    except sqlite3.Error as exc:
        return {'error': f'Không mở được 60_index/library.db ({exc}).',
                'fallback': 'Tra tracking/registry.csv lấy doc_id, rồi tìm trực tiếp trong 10_processed/text/<nhóm>/<doc_id>.md '
                            '(marker <!-- page: N --> cho số trang). Ghi rõ đã dùng đường dự phòng này.'}
    return {'count': len(rows), 'results': rows,
            'hint': None if rows else 'Không có kết quả. Các từ được nối AND: bớt từ, dùng thuật ngữ tiếng Anh của manual.',
            'note': 'Tìm kiếm từ khóa FTS5 (AND). page_start/page_end là số trang PDF, có thể khác số in trong sách.'}


_SEVERITY = {'info': 0, 'warning': 1, 'error': 2}


def get_template(template_id: str | None = None, query: str | None = None, group: str | None = None,
                 profile: str | None = None, formats=None, include_conformance: bool = False, limit: int = 10) -> dict:
    return _templates.get_template(template_id=template_id, query=query, group=group, profile=profile, formats=formats,
                                   include_conformance=include_conformance, limit=max(1, min(int(limit), 72)))


def validate_code(ladder_ir=None, template_id: str | None = None, testcases=None, run_lint: bool = True,
                  st_code: str | None = None, lint_level: str = 'warning',
                  interface=None) -> dict:
    out = _validate.validate_code(ladder_ir=ladder_ir, template_id=template_id, testcases=testcases,
                                  run_lint=run_lint, st_code=st_code, interface=interface)
    floor = _SEVERITY.get(lint_level, 1)
    hidden = [f for f in out.get('lint', []) if _SEVERITY.get(f.get('severity'), 0) < floor]
    if hidden:
        out['lint'] = [f for f in out['lint'] if _SEVERITY.get(f.get('severity'), 0) >= floor]
        out['lint_hidden'] = f'{len(hidden)} phát hiện dưới mức {lint_level} đã ẩn (lint_level=info để xem).'
    return out


def convert_ladder(ladder_ir=None, template_id: str | None = None, targets=None) -> dict:
    return _convert.convert_ladder(ladder_ir=ladder_ir, template_id=template_id, targets=targets)


STR = {'type': 'string'}
IR_ARG = {'description': 'Ladder-IR (object JSON hoặc chuỗi JSON) theo 20_structured/schemas/ladder_ir.schema.json, profile core_scan_v1 hoặc analog_v1.'}
TOOLS = {
    'list_sources': (list_sources, 'Liệt kê dữ liệu cấu trúc đang có (nhóm lệnh, bảng vùng nhớ) và phạm vi CHƯA có. Gọi trước khi trả lời để biết nên tra tool nào.',
                     {'type': 'object', 'properties': {}}),
    'get_instruction': (get_instruction, 'Search using English terms or a mnemonic. Tra lệnh PLC đã chuẩn hóa (IEC 61131-3, PLCopen Motion, Mitsubishi FX5): toán hạng, kiểu dữ liệu, ngữ nghĩa, ví dụ, nguồn doc_id + trang. Một mnemonic có thể có nhiều chữ ký.',
                        {'type': 'object', 'properties': {
                            'mnemonic': {**STR, 'description': 'VD: ADD, DMOV, TON, MC_MoveAbsolute'},
                            'family': {**STR, 'description': 'Lọc chuỗi con: FX5, iec, plcopen'},
                            'query': {**STR, 'description': 'Từ khóa khi không biết mnemonic (tên, nhóm, mô tả)'},
                            'limit': {'type': 'integer', 'default': 10},
                            'full': {'type': 'boolean', 'default': True, 'description': 'false = chỉ trả tóm tắt'}}}),
    'get_error_code': (get_error_code, 'Tra mã lỗi PLC và nguồn. Với ErrorBits tổ hợp, trả các bit thành phần.',
                       {'type': 'object', 'required': ['code'], 'properties': {
                           'code': {**STR, 'description': 'VD: 16#0000_0001, 0000 0001, 1 hoặc 0x1'},
                           'family': STR, 'block': {**STR, 'description': 'VD: PID_Compact'}}}),
    'map_address': (map_address, 'Tra vùng nhớ Mitsubishi FX, Siemens S7-1200, S7-200 SMART, Veichi VC và Omron CP1H/CP1L. Mitsubishi X/Y dùng hệ bát phân. Siemens dùng byte.bit và B/W/D. S7-1200 có :P và DBn.DBXb.bit. SMART có AIW/AQW và phần tử T/C/HC/AC. Omron dùng word.bit (00–15) hoặc word; CP1L L/M có dải DM khác nhau.',
                    {'type': 'object', 'required': ['address'], 'properties': {
                        'address': {**STR, 'description': 'VD: X17, I0.0, IW64, Q0.1:P, DB5.DBX2.1, VD100, AIW16, T37, CIO 0.00, W5.03, D200, A500.12'},
                        'family': {**STR, 'description': 'VD: FX3U, FX1S, FX1N, FX2N, S7-1200, S7-200 SMART, SR20, CR40, VC1S, CP1H, CP1L, CP1L L, CP1L M'}}}),
    'search_manual': (search_manual, 'Tìm toàn văn trong 514 manual đã chỉ mục, trả đoạn trích + doc_id + trang. Từ khóa nối AND, nên dùng thuật ngữ tiếng Anh.',
                      {'type': 'object', 'required': ['query'], 'properties': {
                          'query': STR, 'vendor': {**STR, 'description': 'mitsubishi, siemens, omron, panasonic, veichi, inovance, automationdirect, plcopen, codesys…'},
                          'family': {**STR, 'description': 'Chuỗi con của family, VD FX5, S7-1200'},
                          'doc_type': STR, 'priority': {**STR, 'description': 'A, B hoặc C'},
                          'limit': {'type': 'integer', 'default': 5}}}),
    'get_template': (get_template, 'Tìm và lấy mẫu code PLC đã kiểm thử phần mềm (76 mẫu: cơ bản, timer/counter, tuần tự, analog, Modbus, biến tần, motion, hệ thống, dự án tích hợp, dự án từ giáo trình). Không có template_id: tìm theo query (tiếng Việt hoặc Anh) và trả danh sách. Có template_id: trả bảng biến, giả định, nguồn và nội dung các định dạng ST, Ladder-IR, FX3U IL, PLCopen XML, mô tả Siemens LAD, testcases.',
                     {'type': 'object', 'properties': {
                         'template_id': {**STR, 'description': 'VD: star_delta hoặc g01_star_delta'},
                         'query': {**STR, 'description': 'VD: sao tam giác, bơm luân phiên, modbus timeout, recipe'},
                         'group': {**STR, 'description': 'Chuỗi con của nhóm: G01..G10, analog, motion, projects, textbook...'},
                         'profile': {**STR, 'description': 'core_scan_v1 hoặc analog_v1'},
                         'formats': {'description': "Danh sách trong readme, st, ladder_ir, fx3u_il, plcopen_xml, siemens_lad, testcases, vendor_notes; hoặc 'all'. Mặc định readme, st, ladder_ir, fx3u_il",
                                     'anyOf': [STR, {'type': 'array', 'items': STR}]},
                         'include_conformance': {'type': 'boolean', 'default': False},
                         'limit': {'type': 'integer', 'default': 10}}}),
    'validate_code': (validate_code, 'Kiểm tra Ladder-IR: schema + ngữ nghĩa (liệt kê mọi lỗi kèm đường dẫn), lint tĩnh (double coil, thiếu khoá chéo, DIV không chặn 0, SET thiếu RESET...), và chạy testcases trên mô hình ST + FX3U IL. ok=true nghĩa là đạt ở mức phần mềm, CHƯA phải đã biên dịch trong IDE hay chạy PLC thật. ST tự viết (st_code) được parse + kiểm ngữ nghĩa (tập con ST của CODESYS Standard) và chạy testcases bằng trình thông dịch; lỗi báo tiếng Việt kèm dòng:cột.',
                      {'type': 'object', 'properties': {
                          'ladder_ir': IR_ARG,
                          'template_id': {**STR, 'description': 'Kiểm tra lại một mẫu có sẵn (thay cho ladder_ir)'},
                          'testcases': {'description': 'Object/chuỗi JSON định dạng testcases.json của 30_templates (cases[].steps[].in/expect, invariants)'},
                          'run_lint': {'type': 'boolean', 'default': True},
                          'lint_level': {**STR, 'enum': ['info', 'warning', 'error'], 'default': 'warning'},
                          'st_code': {**STR, 'description': 'ST tự viết (PROGRAM … END_PROGRAM). Dùng thay cho ladder_ir; thêm testcases để chạy mô phỏng'},
                          'interface': {'description': 'Tuỳ chọn cho st_code: danh sách biến bắt buộc {name,type,role} hoặc testcases.json'}}}),
    'convert_ladder': (convert_ladder, 'Chuyển Ladder-IR hợp lệ sang ST (CODESYS), mnemonic FX3U IL (GX Works), PLCopen XML LD (CODESYS) và mô tả network Siemens LAD (dựng tay trong TIA). Kiểm tra IR trước; IR sai thì không sinh code. Trả thêm bảng địa chỉ FX3U và cảnh báo chuyển đổi.',
                       {'type': 'object', 'properties': {
                           'ladder_ir': IR_ARG,
                           'template_id': {**STR, 'description': 'Chuyển một mẫu có sẵn (thay cho ladder_ir)'},
                           'targets': {'description': 'st, fx3u_il, plcopen_xml, siemens_lad (hoặc alias mitsubishi, il, codesys, xml, siemens, tia). Mặc định tất cả',
                                       'anyOf': [STR, {'type': 'array', 'items': STR}]}}}),
}


def call_tool(name: str, args: dict) -> dict:
    if name not in TOOLS:
        raise KeyError(f'Tool không tồn tại: {name}')
    return TOOLS[name][0](**(args or {}))


# ---------------------------------------------------------------- JSON-RPC stdio

def _reply(id_, result=None, error=None):
    msg = {'jsonrpc': '2.0', 'id': id_}
    msg['error' if error else 'result'] = error or result
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + '\n')
    sys.stdout.flush()


def handle(msg: dict) -> None:
    method, id_ = msg.get('method'), msg.get('id')
    if id_ is None:  # notification
        return
    params = msg.get('params') or {}
    if method == 'initialize':
        _reply(id_, {'protocolVersion': params.get('protocolVersion', '2025-06-18'),
                     'capabilities': {'tools': {}}, 'serverInfo': SERVER,
                     'instructions': 'Thư viện tri thức PLC. Gọi list_sources trước; luôn trích doc_id + trang từ kết quả.'})
    elif method == 'ping':
        _reply(id_, {})
    elif method == 'tools/list':
        _reply(id_, {'tools': [{'name': n, 'description': d, 'inputSchema': s} for n, (_, d, s) in TOOLS.items()]})
    elif method == 'tools/call':
        try:
            data = call_tool(params.get('name'), params.get('arguments') or {})
            _reply(id_, {'content': [{'type': 'text', 'text': json.dumps(data, ensure_ascii=False, indent=1)}],
                         'isError': 'error' in data})
        except Exception as e:  # trả lỗi cho model thay vì làm sập server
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
        # Đối số JSON: chuỗi, '@file.json' (tránh PowerShell làm mất dấu nháy) hoặc '-' (đọc stdin)
        raw = sys.argv[3] if len(sys.argv) > 3 else '{}'
        if raw == '-':
            raw = sys.stdin.read()
        elif raw.startswith('@'):
            raw = Path(raw[1:]).read_text(encoding='utf-8-sig')
        print(json.dumps(call_tool(sys.argv[2], json.loads(raw)), ensure_ascii=False, indent=1))
    else:
        serve()
