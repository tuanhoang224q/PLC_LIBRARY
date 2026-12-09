"""Kiểm tra tĩnh Ladder-IR, không thay thế kiểm tra schema và ngữ nghĩa."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import re

import ladder_ir
import plc_io


RULES: dict[str, dict] = {
    'L001': {'severity': 'error', 'title': 'Trùng coil normal'},
    'L002': {'severity': 'warning', 'title': 'Trộn coil normal và SET/RESET'},
    'L003': {'severity': 'warning', 'title': 'Thiếu SET hoặc RESET'},
    'L004': {'severity': 'error', 'title': 'Ghi biến input'},
    'L005': {'severity': 'warning', 'title': 'Output không được ghi'},
    'L006': {'severity': 'info', 'title': 'Biến không sử dụng'},
    'L007': {'severity': 'error', 'title': 'Gọi FB nhiều lần'},
    'L008': {'severity': 'info', 'title': 'Đọc FB trước khi gọi'},
    'L009': {'severity': 'warning', 'title': 'DIV thiếu bảo vệ mẫu số'},
    'L010': {'severity': 'warning', 'title': 'So sánh bằng trên REAL'},
    'L011': {'severity': 'info', 'title': 'Đọc trước lần ghi đầu tiên'},
    'L012': {'severity': 'warning', 'title': 'Thiếu khoá chéo output'},
    'L013': {'severity': 'warning', 'title': 'Đảo cực tín hiệu khoẻ'},
    'L014': {'severity': 'info', 'title': 'Tải thiếu điều kiện cho phép'},
    'L015': {'severity': 'warning', 'title': 'Thiếu khoá chéo Heat/Cool'},
    'L016': {'severity': 'warning', 'title': 'Preset ngoài miền kiểm tra'},
    'L017': {'severity': 'info', 'title': 'Timer luôn được cấp điện'},
    'L018': {'severity': 'warning', 'title': 'Điều kiện không thể đúng'},
    'L019': {'severity': 'info', 'title': 'Đọc bit nội không được ghi'},
    'L020': {'severity': 'warning', 'title': 'Counter không thể reset'},
    'L021': {'severity': 'warning', 'title': 'Nhánh tự giữ bỏ qua dừng'},
    'L022': {'severity': 'warning', 'title': 'Ghi nhớ cạnh quá sớm'},
    'L023': {'severity': 'warning', 'title': 'Đổi REAL sang số nguyên thiếu giới hạn'},
    'L024': {'severity': 'warning', 'title': 'Giới hạn LIMIT bị đảo'},
}

DEST = {'coil': 'target', 'ton': 'instance', 'ctu': 'instance',
        'move': 'dst', 'math': 'out', 'convert': 'dst', 'limit': 'out'}
OPERANDS = {'move': ('src',), 'convert': ('src',), 'math': ('in1', 'in2'),
            'limit': ('mn', 'in', 'mx')}
EXPRS = ('condition', 'input', 'count', 'reset')
PAIRS = (('Fwd', 'Rev'), ('Up', 'Down'), ('Open', 'Close'), ('In', 'Out'))


def healthy_inputs(data):
    return {v['name'] for v in data['variables'] if v['role'] == 'input'
            and v['type'] == 'BOOL' and v['name'].lower().endswith('ok')
            and any(s in v['name'].lower() for s in ('stop', 'overload'))}


def motion_output(name):
    return bool(re.search(r'(motor|pump|conveyor|belt|rake|jog|move|cylinder|servo|fan|drvrun)', name, re.I)) and not bool(re.search(r'(fault|alarm|ready|done|reset|feedback|status|allowed|speed|target|enable|running)', name, re.I))


def output_pairs(names, pairs=PAIRS + (('Heat', 'Cool'),)):
    lookup = {name.lower(): name for name in names}
    for name in sorted(names):
        for first, second in pairs:
            if name.lower().endswith(first.lower()):
                prefix = name[:-len(first)]
                other = lookup.get((prefix + second).lower())
                if other and (prefix or (first, second) == ('Heat', 'Cool')):
                    yield name, other


def _constant(expr, fixed=None):
    """Chứng minh hằng BOOL; compare chưa biết được coi là biến độc lập."""
    fixed = fixed or {}
    def key(leaf):
        return leaf['ref'] if leaf['op'] == 'contact' else json.dumps(leaf, sort_keys=True)
    keys = sorted({key(leaf) for leaf in _leaves(expr)} - fixed.keys())
    if len(keys) > 8:
        return None
    def value(node, env):
        op = node['op']
        if op == 'series':
            return all(value(c, env) for c in node['children'])
        if op == 'parallel':
            return any(value(c, env) for c in node['children'])
        return env[key(node)] != node.get('negated', False)
    results = set()
    for bits in product((False, True), repeat=len(keys)):
        results.add(value(expr, dict(zip(keys, bits)) | fixed))
        if len(results) == 2:
            return None
    return results.pop()


def _advanced(data, variables, writers, coils, add, scan_ms):
    rungs = data['rungs']
    healthy = healthy_inputs(data)
    unwritten = {n: False for n, v in variables.items() if v['type'] == 'BOOL'
                 and v['role'] == 'internal' and n not in writers}
    seen = set()
    def contact(expr, ref, negated):
        return expr['op'] == 'contact' and expr['ref'] == ref and expr['negated'] == negated
    for i, rung in enumerate(rungs):
        a = rung['action']; kind = a['kind']; rid = rung['id']; target = a[DEST[kind]]
        for field in EXPRS:
            if field not in a:
                continue
            expr = a[field]
            for leaf in _leaves(expr):
                ref = leaf.get('ref')
                if ref in unwritten and ref not in seen:
                    seen.add(ref)
                    add('L019', rid, ref, 'bit nội luôn FALSE sau cold start; bổ sung rung ghi hoặc bỏ tiếp điểm.')
            if field != 'reset' and _constant(expr) is False:
                add('L018', rid, target, f'biểu thức {field} mâu thuẫn; rà lại các nhánh và cực tiếp điểm.')
        if kind == 'coil' and a['mode'] != 'reset':
            cond = a['condition']
            refs = {l.get('ref') for l in _leaves(cond)}
            self_hold = target in refs
            if variables[target]['role'] == 'output' and motion_output(target):
                for h in sorted(healthy & refs):
                    if _required(cond, lambda e: contact(e, h, True)):
                        add('L013', rid, target, f'{h} khoẻ khi TRUE nhưng tải yêu cầu FALSE; kiểm tra cực và đổi sang NO nếu đúng quy ước.')
                if healthy and not self_hold and not (healthy & refs) and all(variables.get(ref, {}).get('role') == 'input' for ref in refs):
                    add('L014', rid, target, 'tải chỉ đọc input trực tiếp, thiếu tín hiệu StopOK/OverloadOK; xác nhận và thêm permissive liên quan.')
            if self_hold and not re.search(r'(fault|alarm|stop|trip|error|reject)', target, re.I):
                for h in sorted(healthy & refs):
                    if any(contact(e, h, False) for e in _leaves(cond)) and _constant(cond, {target: True, h: False}) is not False and not _required(cond, lambda e: contact(e, h, False)):
                        add('L021', rid, target, f'nhánh tự giữ có thể bỏ qua {h}; đưa điều kiện khoẻ ra nối tiếp mọi nhánh.')
            for leaf in _leaves(cond):
                mem = leaf.get('ref')
                if not leaf.get('negated') or mem not in coils or len(coils[mem]) != 1 or variables[mem]['role'] != 'internal':
                    continue
                j = coils[mem][0]; previous = rungs[j]['action']
                p = previous['condition']
                if j < i and previous['mode'] == 'normal' and p['op'] == 'contact' and not p['negated'] and variables.get(p['ref'], {}).get('role') == 'input' and _required(cond, lambda e: contact(e, p['ref'], False)) and _required(cond, lambda e: contact(e, mem, True)):
                    add('L022', rid, target, f'{mem} đã ghi input {p["ref"]} trước khi so cạnh; cập nhật bit nhớ sau rung phát hiện cạnh.')
        if kind in ('ton', 'ctu'):
            preset = a['preset_ms'] if kind == 'ton' else a['preset']
            if preset <= 0 or (kind == 'ton' and (preset < scan_ms or preset > 3276700)) or (kind == 'ctu' and preset > 32767):
                add('L016', rid, target, 'preset ngoài miền profile hoặc ngắn hơn scan; chọn preset hợp lệ và kiểm tra thời gian scan.')
        if kind == 'ton' and _constant(a['input'], unwritten) is True:
            add('L017', rid, target, 'IN luôn TRUE; xác nhận timer khởi động một lần hoặc bổ sung đường reset IN.')
        if kind == 'ctu' and _constant(a['reset'], unwritten) is False:
            add('L020', rid, target, 'RESET luôn FALSE; bổ sung điều kiện reset nếu counter cần tái sử dụng.')
        if kind == 'convert' and a['operator'] in ('REAL_TO_INT', 'REAL_TO_DINT') and isinstance(a['src'], str) and variables[a['src']]['role'] == 'input':
            src = a['src']; bound = 32767 if a['operator'] == 'REAL_TO_INT' else 2147483583
            lower = -32768 if a['operator'] == 'REAL_TO_INT' else -bound
            def bounded(e, ops, check):
                return e['op'] == 'compare' and e['in1'] == src and e['operator'] in ops and isinstance(e['in2'], dict) and check(e['in2']['value'])
            if not (_required(a['condition'], lambda e: bounded(e, ('GT', 'GE'), lambda x: x >= lower)) and _required(a['condition'], lambda e: bounded(e, ('LT', 'LE'), lambda x: x <= bound))):
                add('L023', rid, src, 'REAL input chưa có chặn hai biên trực tiếp; thêm kiểm tra dải trước convert hoặc xác nhận dải nguồn.')
        if kind == 'limit' and isinstance(a['mn'], dict) and isinstance(a['mx'], dict) and a['mn']['value'] > a['mx']['value']:
            add('L024', rid, target, 'MN lớn hơn MX; đảo lại hai biên LIMIT.')
    outputs = {n for n in coils if variables[n]['role'] == 'output'}
    for first, second in output_pairs(outputs, (('Heat', 'Cool'),)):
        for name, partner in ((first, second), (second, first)):
            for i in coils[name]:
                a = rungs[i]['action']
                if a['mode'] != 'reset' and not _required(a['condition'], lambda e: contact(e, partner, True)):
                    add('L015', rungs[i]['id'], name, f'thiếu NC của {partner}; thêm khoá chéo trên mọi nhánh cấp tải.')


def _leaves(expr):
    if expr['op'] in ('series', 'parallel'):
        for child in expr['children']:
            yield from _leaves(child)
    else:
        yield expr


def _reads(action, leaves):
    for leaf in leaves:
        if leaf['op'] == 'contact':
            yield leaf['ref']
        elif leaf['op'] == 'compare':
            for field in ('in1', 'in2'):
                if isinstance(leaf[field], str):
                    yield leaf[field]
    for field in OPERANDS.get(action['kind'], ()):
        if isinstance(action[field], str):
            yield action[field]


def _required(expr, predicate):
    """Một điều kiện cần phải đúng trên mọi nhánh cấp điện."""
    if expr['op'] == 'series':
        return any(_required(child, predicate) for child in expr['children'])
    if expr['op'] == 'parallel':
        return all(_required(child, predicate) for child in expr['children'])
    return predicate(expr)


def _nonzero_test(expr, divisor):
    if expr['op'] != 'compare':
        return False
    left, right, op = expr['in1'], expr['in2'], expr['operator']
    if right == divisor:
        left, right = right, left
        op = {'GT': 'LT', 'GE': 'LE', 'LT': 'GT', 'LE': 'GE'}.get(op, op)
    if left != divisor or not isinstance(right, dict):
        return False
    value = right['value']
    return ((op == 'NE' and value == 0)
            or (op == 'GT' and value >= 0)
            or (op == 'LT' and value <= 0)
            or (op == 'GE' and value > 0)
            or (op == 'LE' and value < 0))


def lint(data: dict, scan_ms=100) -> list[dict]:
    """Trả phát hiện theo mã luật, sau đó theo thứ tự rung."""
    variables = {v['name']: v for v in data['variables']}
    rungs = data['rungs']
    findings = []
    writers = defaultdict(list)
    coils = defaultdict(list)
    calls = defaultdict(list)
    early_reads = defaultdict(list)
    used = set()
    rung_order = {r['id']: i for i, r in enumerate(rungs)}

    def add(rule, rung, symbol, detail):
        location = f'Rung {rung}' if rung is not None else 'Khai báo'
        findings.append({'rule': rule, 'severity': RULES[rule]['severity'],
                         'rung': rung, 'symbol': symbol,
                         'message': f'{location}, {symbol}: {detail}'})

    for i, rung in enumerate(rungs):
        a = rung['action']
        kind = a['kind']
        target = a[DEST[kind]]
        writers[target].append(i)
        used.add(target)
        if kind == 'coil':
            coils[target].append(i)
        elif kind in ('ton', 'ctu'):
            calls[target].append(i)

    def rid(i):
        return rungs[i]['id']

    for target, indices in coils.items():
        modes = defaultdict(list)
        for i in indices:
            modes[rungs[i]['action']['mode']].append(i)
        normal = modes['normal']
        for i in normal[1:]:
            add('L001', rid(i), target,
                f'coil normal đã có ở rung {rid(normal[0])}; gộp điều kiện về một coil.')
        if normal and (modes['set'] or modes['reset']):
            add('L002', rid(normal[0]), target,
                'có cả coil normal và SET/RESET; chọn một cách ghi nhất quán.')
        if bool(modes['set']) != bool(modes['reset']):
            present, missing = ('set', 'RESET') if modes['set'] else ('reset', 'SET')
            add('L003', rid(modes[present][0]), target,
                f'thiếu {missing}; bổ sung điều kiện ghi đối ứng hoặc rà lại chủ đích chốt.')

    for target, indices in calls.items():
        for i in indices[1:]:
            add('L007', rid(i), target,
                f'FB đã được gọi ở rung {rid(indices[0])}; chỉ gọi một lần mỗi scan.')

    for i, rung in enumerate(rungs):
        a = rung['action']
        target = a[DEST[a['kind']]]
        if variables[target]['role'] == 'input':
            add('L004', rid(i), target,
                'ghi vào input; chuyển đích sang biến internal hoặc output.')
        leaves = [leaf for field in EXPRS if field in a for leaf in _leaves(a[field])]
        for ref in dict.fromkeys(_reads(a, leaves)):
            base, _, member = ref.partition('.')
            used.add(base)
            if member in ('Q', 'ET', 'CV'):
                if calls.get(base) and i < calls[base][0]:
                    add('L008', rid(i), ref,
                        f'đọc trước rung gọi {rid(calls[base][0])}; chuyển rung đọc xuống sau nếu cần giá trị scan hiện tại.')
            elif variables[base]['role'] in ('internal', 'output'):
                # S42 (Claude): tự giữ ở chính rung ghi không tính; gộp một phát hiện mỗi biến.
                if writers.get(base) and i < writers[base][0]:
                    early_reads[base].append(i)

        if a['kind'] == 'math' and a['operator'] == 'DIV':
            divisor = a['in2']
            if isinstance(divisor, dict):
                guarded = divisor['value'] != 0
                symbol = str(divisor['value'])
            else:
                guarded = _required(a['condition'], lambda e: _nonzero_test(e, divisor))
                symbol = divisor
            if not guarded:
                add('L009', rid(i), symbol,
                    'mẫu số DIV có thể bằng 0; bảo vệ mọi nhánh EN bằng NE 0 (số nguyên) hoặc GT/LT với ngưỡng phù hợp.')

        for leaf in leaves:
            if leaf['op'] != 'compare' or leaf['operator'] not in ('EQ', 'NE'):
                continue
            left = leaf['in1']
            typ = variables[left]['type'] if isinstance(left, str) else left['type']
            if typ == 'REAL':
                symbol = ', '.join(x for x in (left, leaf['in2']) if isinstance(x, str))
                add('L010', rid(i), symbol or 'REAL',
                    f'so sánh {leaf["operator"]} trên REAL; dùng khoảng dung sai với GT/GE/LT/LE.')

    for name, idx in early_reads.items():
        idx = sorted(set(idx))
        more = f' (và {len(idx) - 1} rung khác)' if len(idx) > 1 else ''
        add('L011', rid(idx[0]), name,
            f'đọc{more} trước khi ghi lần đầu tại rung {rid(writers[name][0])}; dùng giá trị scan trước - xác nhận chủ đích hoặc đổi thứ tự.')

    for name, var in variables.items():
        if var['role'] == 'output' and name not in writers:
            add('L005', None, name, 'output không có rung ghi; bổ sung rung điều khiển hoặc bỏ khai báo.')
        if var['role'] in ('internal', 'input') and name not in used:
            add('L006', None, name, 'không được đọc hoặc ghi; bỏ khai báo nếu không cần.')

    normal_outputs = {
        name: [i for i in indices if rungs[i]['action']['mode'] == 'normal']
        for name, indices in coils.items()
        if variables[name]['role'] == 'output' and variables[name]['type'] == 'BOOL'
    }
    for first, second in PAIRS:
        for name, indices in normal_outputs.items():
            if not name.lower().endswith(first.lower()) or not indices:
                continue
            prefix = name[:-len(first)]
            if not prefix:
                continue
            for other, other_indices in normal_outputs.items():
                if other.lower() != (prefix + second).lower() or not other_indices:
                    continue
                for target, partner, locations in ((name, other, indices), (other, name, other_indices)):
                    for i in locations:
                        cond = rungs[i]['action']['condition']
                        if not _required(cond, lambda e: e['op'] == 'contact'
                                         and e['ref'] == partner and e['negated']):
                            add('L012', rid(i), target,
                                f'thiếu khoá chéo NC của {partner} trên mọi nhánh; thêm tiếp điểm NC nối tiếp và rà an toàn.')

    _advanced(data, variables, writers, coils, add, scan_ms)
    return sorted(findings, key=lambda f: (f['rule'], rung_order.get(f['rung'], len(rungs)), f['symbol']))


FIXTURES = Path(__file__).resolve().parent / 'fixtures' / 'lint'
# Các ca âm này hợp lệ JSON Schema, nhưng validator đã chặn ngữ nghĩa.
NEGATIVE = {
    'L001.json': 'Duplicate normal/mixed coil writer',
    'L002.json': 'Duplicate normal/mixed coil writer',
    'L004.json': 'Invalid coil target',
    'L004_numeric.json': 'Invalid numeric destination',
    'L007.json': 'FB must be called once per scan',
    'L008.json': 'FB Q read before its call',
    'L010.json': 'REAL equality is unstable',
}


def _load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def _self_test():
    expected = _load(FIXTURES / 'expected.json')
    files = {p.name for p in FIXTURES.glob('*.json')} - {'expected.json'}
    if files != set(expected):
        print(f'FAIL: Danh sách fixture không khớp expected.json: {sorted(files ^ set(expected))}')
        return 1
    ok = True
    coverage = set()
    clean = False
    for name, want in sorted(expected.items()):
        try:
            data = _load(FIXTURES / name)
            try:
                ladder_ir.validate(data)
            except ValueError as exc:
                if name not in NEGATIVE or NEGATIVE[name] not in str(exc):
                    raise
            else:
                if name in NEGATIVE:
                    raise AssertionError('Validator không từ chối ca âm như dự kiến.')
            got = [item['rule'] for item in lint(data) if item['rule'] <= 'L012']
            if sorted(got) != sorted(want):
                raise AssertionError(f'mong đợi {want}, thực tế {got}')
            coverage.update(got)
            clean |= not got
            print(f'PASS {name}: {", ".join(got) or "sạch"}')
        except Exception as exc:
            print(f'FAIL {name}: {exc}')
            ok = False
    advanced = _load(FIXTURES.parent / 'lint2' / 'expected.json')
    for name, spec in sorted(advanced.items()):
        try:
            data = _load(FIXTURES.parent / 'lint2' / name)
            ladder_ir.validate(data)
            got = [item['rule'] for item in lint(data, spec.get('scan_ms', 100)) if item['rule'] >= 'L013']
            if sorted(got) != sorted(spec['rules']):
                raise AssertionError(f'mong đợi {spec["rules"]}, thực tế {got}')
            coverage.update(got)
            print(f'PASS {name}: {", ".join(got) or "sạch"}')
        except Exception as exc:
            print(f'FAIL {name}: {exc}')
            ok = False
    if coverage != set(RULES) or not clean:
        print(f'FAIL: thiếu luật {sorted(set(RULES) - coverage)} hoặc fixture sạch.')
        ok = False
    print(f'Kiểm thử {len(expected) + len(advanced)} fixture: {"PASS" if ok else "FAIL"}')
    return 0 if ok else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='*', type=Path)
    parser.add_argument('--all-templates', action='store_true', help='Kiểm tra mẫu và conformance')
    parser.add_argument('--self-test', action='store_true', help='Chạy bộ fixture')
    args = parser.parse_args(argv)
    if args.self_test:
        if args.files or args.all_templates:
            parser.error('--self-test phải chạy riêng.')
        return _self_test()
    paths = list(args.files)
    if args.all_templates:
        paths.extend(p / 'program.ladder.json' for p in plc_io.template_dirs(True).values())
    if not paths:
        parser.error('Cần file JSON, --all-templates hoặc --self-test.')
    counts = Counter()
    invalid = 0
    for path in paths:
        try:
            data = _load(path)
            ladder_ir.validate(data)
        except Exception as exc:
            print(f'{path}: Lỗi đầu vào: {exc}')
            invalid += 1
            continue
        tc = path.parent / 'testcases.json'
        scan_ms = _load(tc).get('scan_ms', 100) if tc.exists() else 100
        for item in lint(data, scan_ms):
            counts[item['rule']] += 1
            print(f'{data["id"]} | {item["rule"]} | {item["severity"]} | {item["message"]}')
    print(f'\nTổng hợp {len(paths)} file ({invalid} không hợp lệ)')
    print(f'{"Luật":<6} {"Mức":<8} {"Số":>6}  Nội dung')
    for rule, meta in RULES.items():
        print(f'{rule:<6} {meta["severity"]:<8} {counts[rule]:>6}  {meta["title"]}')
    return int(bool(invalid or any(counts[r] for r in RULES if RULES[r]['severity'] == 'error')))


if __name__ == '__main__':
    raise SystemExit(main())
