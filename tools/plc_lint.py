"""Static Ladder-IR checks; do not replace schema and semantic validation."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import re
import sys

import ladder_ir
import plc_io


RULES: dict[str, dict] = {
    'L001': {'severity': 'error', 'title': 'Duplicate normal coil'},
    'L002': {'severity': 'warning', 'title': 'Mixed normal and SET/RESET coils'},
    'L003': {'severity': 'warning', 'title': 'Missing SET or RESET'},
    'L004': {'severity': 'error', 'title': 'Write to input variable'},
    'L005': {'severity': 'warning', 'title': 'Unwritten output'},
    'L006': {'severity': 'info', 'title': 'Unused variable'},
    'L007': {'severity': 'error', 'title': 'Multiple FB calls'},
    'L008': {'severity': 'info', 'title': 'FB read before call'},
    'L009': {'severity': 'warning', 'title': 'DIV lacks denominator guard'},
    'L010': {'severity': 'warning', 'title': 'REAL equality comparison'},
    'L011': {'severity': 'info', 'title': 'Read before first write'},
    'L012': {'severity': 'warning', 'title': 'Missing output interlock'},
    'L013': {'severity': 'warning', 'title': 'Inverted healthy-state signal'},
    'L014': {'severity': 'info', 'title': 'Load lacks permissive'},
    'L015': {'severity': 'warning', 'title': 'Missing Heat/Cool interlock'},
    'L016': {'severity': 'warning', 'title': 'Preset outside checked range'},
    'L017': {'severity': 'info', 'title': 'Timer always energized'},
    'L018': {'severity': 'warning', 'title': 'Condition cannot be true'},
    'L019': {'severity': 'info', 'title': 'Read of unwritten internal bit'},
    'L020': {'severity': 'warning', 'title': 'Counter cannot reset'},
    'L021': {'severity': 'warning', 'title': 'Seal-in branch bypasses stop'},
    'L022': {'severity': 'warning', 'title': 'Edge memory updated too early'},
    'L023': {'severity': 'warning', 'title': 'Unguarded REAL-to-integer conversion'},
    'L024': {'severity': 'warning', 'title': 'Reversed LIMIT bounds'},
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
    """Prove BOOL constants; treat unknown comparisons as independent variables."""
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
                    add('L019', rid, ref, 'internal bit remains FALSE after cold start; add a writing rung or remove the contact.')
            if field != 'reset' and _constant(expr) is False:
                add('L018', rid, target, f'{field} expression is contradictory; review branches and contact polarity.')
        if kind == 'coil' and a['mode'] != 'reset':
            cond = a['condition']
            refs = {l.get('ref') for l in _leaves(cond)}
            self_hold = target in refs
            if variables[target]['role'] == 'output' and motion_output(target):
                for h in sorted(healthy & refs):
                    if _required(cond, lambda e: contact(e, h, True)):
                        add('L013', rid, target, f'{h} indicates healthy when TRUE, but the load requires FALSE; check polarity and change to NO if appropriate.')
                if healthy and not self_hold and not (healthy & refs) and all(variables.get(ref, {}).get('role') == 'input' for ref in refs):
                    add('L014', rid, target, 'load reads only direct inputs and lacks StopOK/OverloadOK signals; confirm and add relevant permissives.')
            if self_hold and not re.search(r'(fault|alarm|stop|trip|error|reject)', target, re.I):
                for h in sorted(healthy & refs):
                    if any(contact(e, h, False) for e in _leaves(cond)) and _constant(cond, {target: True, h: False}) is not False and not _required(cond, lambda e: contact(e, h, False)):
                        add('L021', rid, target, f'seal-in branch may bypass {h}; place the healthy-state condition in series with all branches.')
            for leaf in _leaves(cond):
                mem = leaf.get('ref')
                if not leaf.get('negated') or mem not in coils or len(coils[mem]) != 1 or variables[mem]['role'] != 'internal':
                    continue
                j = coils[mem][0]; previous = rungs[j]['action']
                p = previous['condition']
                if j < i and previous['mode'] == 'normal' and p['op'] == 'contact' and not p['negated'] and variables.get(p['ref'], {}).get('role') == 'input' and _required(cond, lambda e: contact(e, p['ref'], False)) and _required(cond, lambda e: contact(e, mem, True)):
                    add('L022', rid, target, f'{mem} stores input {p["ref"]} before edge comparison; update the memory bit after the edge-detection rung.')
        if kind in ('ton', 'ctu'):
            preset = a['preset_ms'] if kind == 'ton' else a['preset']
            if preset <= 0 or (kind == 'ton' and (preset < scan_ms or preset > 3276700)) or (kind == 'ctu' and preset > 32767):
                add('L016', rid, target, 'preset is outside the profile range or shorter than the scan cycle; select a valid preset and check scan time.')
        if kind == 'ton' and _constant(a['input'], unwritten) is True:
            add('L017', rid, target, 'IN is always TRUE; confirm one-time timer startup or add an IN reset path.')
        if kind == 'ctu' and _constant(a['reset'], unwritten) is False:
            add('L020', rid, target, 'RESET is always FALSE; add a reset condition if the counter must be reused.')
        if kind == 'convert' and a['operator'] in ('REAL_TO_INT', 'REAL_TO_DINT') and isinstance(a['src'], str) and variables[a['src']]['role'] == 'input':
            src = a['src']; bound = 32767 if a['operator'] == 'REAL_TO_INT' else 2147483583
            lower = -32768 if a['operator'] == 'REAL_TO_INT' else -bound
            def bounded(e, ops, check):
                return e['op'] == 'compare' and e['in1'] == src and e['operator'] in ops and isinstance(e['in2'], dict) and check(e['in2']['value'])
            if not (_required(a['condition'], lambda e: bounded(e, ('GT', 'GE'), lambda x: x >= lower)) and _required(a['condition'], lambda e: bounded(e, ('LT', 'LE'), lambda x: x <= bound))):
                add('L023', rid, src, 'REAL input lacks direct upper and lower bounds; add a range check before conversion or confirm the source range.')
        if kind == 'limit' and isinstance(a['mn'], dict) and isinstance(a['mx'], dict) and a['mn']['value'] > a['mx']['value']:
            add('L024', rid, target, 'MN exceeds MX; swap the LIMIT bounds.')
    outputs = {n for n in coils if variables[n]['role'] == 'output'}
    for first, second in output_pairs(outputs, (('Heat', 'Cool'),)):
        for name, partner in ((first, second), (second, first)):
            for i in coils[name]:
                a = rungs[i]['action']
                if a['mode'] != 'reset' and not _required(a['condition'], lambda e: contact(e, partner, True)):
                    add('L015', rungs[i]['id'], name, f'missing NC contact of {partner}; add an interlock on every branch energizing the load.')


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
    """A condition must be true on every energizing branch."""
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
    """Return findings by rule code, then rung order."""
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
        location = f'Rung {rung}' if rung is not None else 'Declaration'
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
                f'normal coil already exists at rung {rid(normal[0])}; combine conditions into one coil.')
        if normal and (modes['set'] or modes['reset']):
            add('L002', rid(normal[0]), target,
                'both normal and SET/RESET coils exist; choose a consistent write method.')
        if bool(modes['set']) != bool(modes['reset']):
            present, missing = ('set', 'RESET') if modes['set'] else ('reset', 'SET')
            add('L003', rid(modes[present][0]), target,
                f'missing {missing}; add the complementary write condition or review the intended latching behavior.')

    for target, indices in calls.items():
        for i in indices[1:]:
            add('L007', rid(i), target,
                f'FB already called at rung {rid(indices[0])}; call it only once per scan.')

    for i, rung in enumerate(rungs):
        a = rung['action']
        target = a[DEST[a['kind']]]
        if variables[target]['role'] == 'input':
            add('L004', rid(i), target,
                'write to input; change the destination to an internal or output variable.')
        leaves = [leaf for field in EXPRS if field in a for leaf in _leaves(a[field])]
        for ref in dict.fromkeys(_reads(a, leaves)):
            base, _, member = ref.partition('.')
            used.add(base)
            if member in ('Q', 'ET', 'CV'):
                if calls.get(base) and i < calls[base][0]:
                    add('L008', rid(i), ref,
                        f'read before call at rung {rid(calls[base][0])}; move the reading rung after the call if the current scan value is required.')
            elif variables[base]['role'] in ('internal', 'output'):
                # S42 (Claude): exclude seal-in on the writing rung itself; report one finding per variable.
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
                    'DIV denominator may be zero; guard all EN branches with NE 0 (integer) or GT/LT with an appropriate threshold.')

        for leaf in leaves:
            if leaf['op'] != 'compare' or leaf['operator'] not in ('EQ', 'NE'):
                continue
            left = leaf['in1']
            typ = variables[left]['type'] if isinstance(left, str) else left['type']
            if typ == 'REAL':
                symbol = ', '.join(x for x in (left, leaf['in2']) if isinstance(x, str))
                add('L010', rid(i), symbol or 'REAL',
                    f'{leaf["operator"]} comparison on REAL; use a tolerance range with GT/GE/LT/LE.')

    for name, idx in early_reads.items():
        idx = sorted(set(idx))
        more = f' (and {len(idx) - 1} other rungs)' if len(idx) > 1 else ''
        add('L011', rid(idx[0]), name,
            f'read{more} before first write at rung {rid(writers[name][0])}; uses the previous scan value - confirm intent or change the order.')

    for name, var in variables.items():
        if var['role'] == 'output' and name not in writers:
            add('L005', None, name, 'output has no writing rung; add a control rung or remove the declaration.')
        if var['role'] in ('internal', 'input') and name not in used:
            add('L006', None, name, 'neither read nor written; remove the declaration if unnecessary.')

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
                                f'NC interlock of {partner} is missing on some branches; add an NC contact in series and review safety.')

    _advanced(data, variables, writers, coils, add, scan_ms)
    return sorted(findings, key=lambda f: (f['rule'], rung_order.get(f['rung'], len(rungs)), f['symbol']))


FIXTURES = Path(__file__).resolve().parent / 'fixtures' / 'lint'
# These negative cases satisfy JSON Schema but are rejected by semantic validation.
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
        print(f'FAIL: Fixture list does not match expected.json: {sorted(files ^ set(expected))}')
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
                    raise AssertionError('Validator did not reject the negative case as expected.')
            got = [item['rule'] for item in lint(data) if item['rule'] <= 'L012']
            if sorted(got) != sorted(want):
                raise AssertionError(f'expected {want}, got {got}')
            coverage.update(got)
            clean |= not got
            print(f'PASS {name}: {", ".join(got) or "clean"}')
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
                raise AssertionError(f'expected {spec["rules"]}, got {got}')
            coverage.update(got)
            print(f'PASS {name}: {", ".join(got) or "clean"}')
        except Exception as exc:
            print(f'FAIL {name}: {exc}')
            ok = False
    if coverage != set(RULES) or not clean:
        print(f'FAIL: missing rules {sorted(set(RULES) - coverage)} or a clean fixture.')
        ok = False
    print(f'Tested {len(expected) + len(advanced)} fixtures: {"PASS" if ok else "FAIL"}')
    return 0 if ok else 1


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='*', type=Path)
    parser.add_argument('--all-templates', action='store_true', help='Check templates and conformance')
    parser.add_argument('--self-test', action='store_true', help='Run fixture suite')
    args = parser.parse_args(argv)
    if args.self_test:
        if args.files or args.all_templates:
            parser.error('--self-test must run separately.')
        return _self_test()
    paths = list(args.files)
    if args.all_templates:
        paths.extend(p / 'program.ladder.json' for p in plc_io.template_dirs(True).values())
    if not paths:
        parser.error('Specify a JSON file, --all-templates, or --self-test.')
    counts = Counter()
    invalid = 0
    for path in paths:
        try:
            data = _load(path)
            ladder_ir.validate(data)
        except Exception as exc:
            print(f'{path}: Input error: {exc}')
            invalid += 1
            continue
        tc = path.parent / 'testcases.json'
        scan_ms = _load(tc).get('scan_ms', 100) if tc.exists() else 100
        for item in lint(data, scan_ms):
            counts[item['rule']] += 1
            print(f'{data["id"]} | {item["rule"]} | {item["severity"]} | {item["message"]}')
    print(f'\nSummary of {len(paths)} files ({invalid} invalid)')
    print(f'{"Rule":<6} {"Level":<8} {"Count":>6}  Description')
    for rule, meta in RULES.items():
        print(f'{rule:<6} {meta["severity"]:<8} {counts[rule]:>6}  {meta["title"]}')
    return int(bool(invalid or any(counts[r] for r in RULES if RULES[r]['severity'] == 'error')))


if __name__ == '__main__':
    raise SystemExit(main())
