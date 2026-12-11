"""Check Ladder-IR properties against the exported ST model (software_checked).

Additional design without a separate PDF source. Results depend on the profile, input domain,
depth, and budget. Fuzzing does not prove properties for all input sequences.
"""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import product
import json
from pathlib import Path
import random
import re
import sys
import time

import ladder_ir
import plc_io
from evaluate_templates import STTemplateModel, boolean
from plc_lint import DEST, EXPRS, _leaves, healthy_inputs, motion_output, output_pairs


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def declarations(tests):
    result = []
    for entry in [*tests.get('invariants', []), *tests.get('properties', [])]:
        if isinstance(entry, str):
            result.append((entry, entry))
        elif isinstance(entry, dict):
            expr = entry.get('invariant', entry.get('expression', entry.get('expr')))
            if not isinstance(expr, str):
                raise ValueError('Property requires an invariant or expression string.')
            result.append((entry.get('id', entry.get('name', expr)), expr))
        else:
            raise ValueError('Property must be a string or object.')
    return list(dict.fromkeys(result))


class Search:
    def __init__(self, data, tests, max_steps, seed, budget, factory=STTemplateModel):
        self.data = data
        self.tests = tests
        self.max_steps = max_steps
        self.seed = seed
        self.budget = budget
        self.factory = factory
        self.rng = random.Random(seed)
        self.dt = tests.get('scan_ms', 100)
        if type(self.dt) is not int or self.dt <= 0:
            raise ValueError('scan_ms must be a positive integer.')
        self.text = ladder_ir.emit_st(data)
        self.model = factory(self.text, data)
        self.inputs = {v['name']: v.get('initial', False if v['type'] == 'BOOL' else 0)
                       for v in data['variables'] if v['role'] == 'input'}
        self.bool_names = [v['name'] for v in data['variables'] if v['role'] == 'input' and v['type'] == 'BOOL']
        self.numeric = {n: [x] for n, x in self.inputs.items() if n not in self.bool_names}
        self.outputs = [v['name'] for v in data['variables'] if v['role'] == 'output']
        self.bool_outputs = {v['name'] for v in data['variables'] if v['role'] == 'output' and v['type'] == 'BOOL'}
        self.pairs = list(output_pairs({n for n in self.bool_outputs if not re.search(r"allowed|permit|ready|status|feedback|limit", n, re.I)}))
        self.healthy = healthy_inputs(data)
        self.invariants = declarations(tests)
        self.stop = {}
        self.glitch = set()
        self.latches = set()
        self.dependencies()
        self.findings = {}
        self.scans = 0
        self.replays = 0
        self.exhaustive_depth = 0
        self.exhaustive_scans = 0
        self.reset_inconclusive = set()
        self.reset_checked = set()
        self.active = {}
        self.cold = self.snapshot(self.model)
        for case in tests.get('cases', []):
            for step in case['steps']:
                for n, x in step.get('in', {}).items():
                    if n in self.numeric and x not in self.numeric[n]:
                        self.numeric[n].append(x)

    def dependencies(self):
        dependencies = {}
        reversed_healthy = {}
        for rung in self.data['rungs']:
            a = rung['action']; target = a[DEST[a['kind']]]
            leaves = [leaf for field in EXPRS if field in a for leaf in _leaves(a[field])]
            refs = {leaf['ref'].split('.')[0] for leaf in leaves if leaf['op'] == 'contact'}
            dependencies.setdefault(target, set()).update(refs)
            if a['kind'] == 'coil' and a['mode'] != 'reset':
                reversed_healthy.setdefault(target, set()).update(leaf['ref'] for leaf in leaves if leaf['op'] == 'contact' and leaf['negated'] and leaf['ref'] in self.healthy)
                if target in self.bool_outputs and (a['mode'] == 'set' or any(leaf['op'] == 'contact' and leaf['ref'] == target and not leaf['negated'] for leaf in leaves)):
                    self.latches.add(target)
        for out in sorted(self.bool_outputs):
            if not (motion_output(out) or re.search(r"^(KM(?:_|$)|Ax\w*(?:Home|Vel)Exec$|PulseExec$|MachineRun$|Run$)|(?:Fwd|Rev|Extend|Retract|Ext|Ret|Valve|DrillUp|DrillDown)$", out, re.I)) or re.search(r"failed|failure|warning|allowed|permit|ready|status|feedback|lamp|alarm|fault|stop|halt|reset", out, re.I):
                continue
            seen = set(); pending = [out]
            while pending:
                name = pending.pop()
                if name in seen:
                    continue
                seen.add(name)
                pending.extend(dependencies.get(name, ()) - seen if name in dependencies else ())
            healthy = seen & self.healthy
            if healthy or self.healthy:
                self.stop[out] = sorted(healthy or self.healthy)
            # Probe glitches only at inverted contacts on the load rung to avoid flagging correctly polarized stops.
            self.glitch.update((out, h) for h in reversed_healthy.get(out, ()))

    @staticmethod
    def snapshot(model):
        return dict(model.values), {name: dict(state) for name, state in model.fbs.items()}

    def key(self, state):
        values, fbs = state
        return (tuple(sorted((k, v) for k, v in values.items() if k not in self.inputs)),
                tuple(sorted((k, tuple(sorted(v.items()))) for k, v in fbs.items())))

    def add(self, prop, symbol, detail, sequence, severity='error'):
        key = prop, symbol
        old = self.findings.get(key)
        if old is None or len(sequence) < len(old['inputs']):
            self.findings[key] = {'property': prop, 'symbol': symbol, 'severity': severity,
                                  'detail': detail, 'inputs': [dict(x) for x in sequence]}

    def step(self, state, image, sequence, inspect=True):
        self.model.values = dict(state[0])
        self.model.fbs = {k: dict(v) for k, v in state[1].items()}
        self.scans += 1
        try:
            self.model.scan(image, self.dt)
        except (ValueError, ArithmeticError) as exc:
            self.add('P_RUNTIME', str(exc), 'Model execution error.', sequence)
            return None
        result = self.snapshot(self.model)
        if inspect:
            self.inspect(result, image, sequence)
        return result

    def inspect(self, state, image, sequence):
        values = state[0]
        for name, expr in self.invariants:
            if not boolean(expr, values):
                self.add('P_INVARIANT', name, expr, sequence)
        for a, b in self.pairs:
            if values[a] and values[b]:
                self.add('P_MUTEX', f'{a}/{b}', 'Both outputs are TRUE.', sequence)
        for out, hs in self.stop.items():
            if values[out] and all(not image[h] for h in hs):
                self.add('P_STOP', out, 'Load remains TRUE when all related healthy-state signals are FALSE: ' + ', '.join(hs), sequence)
        for name in self.latches:
            if values[name] and (name not in self.active or len(sequence) < len(self.active[name][1])):
                self.active[name] = (state, sequence)

    def image(self):
        image = dict(self.inputs)
        image.update({n: bool(self.rng.getrandbits(1)) for n in self.bool_names})
        image.update({n: self.rng.choice(values) for n, values in self.numeric.items()})
        return image

    def alphabet(self):
        if len(self.bool_names) > 12:
            return []
        return [dict(self.inputs, **dict(zip(self.bool_names, bits)))
                for bits in product((False, True), repeat=len(self.bool_names))]

    def exhaustive(self, alphabet):
        if not alphabet:
            return
        frontier = [(self.cold, [])]
        seen = {self.key(self.cold)}
        limit = max(len(alphabet), self.budget)
        for depth in range(1, min(3, self.max_steps) + 1):
            next_frontier = []
            for state, prefix in frontier:
                for image in alphabet:
                    if self.exhaustive_scans >= limit:
                        return
                    sequence = prefix + [image]
                    result = self.step(state, image, sequence)
                    self.exhaustive_scans += 1
                    if result is None:
                        continue
                    key = self.key(result)
                    if key not in seen:
                        seen.add(key)
                        next_frontier.append((result, sequence))
            self.exhaustive_depth = depth
            frontier = next_frontier
            if not frontier:
                self.exhaustive_depth = min(3, self.max_steps)
                return

    def sequence(self, images, replay=True):
        state = self.cold
        trace = []
        other = self.factory(self.text, self.data) if replay else None
        if replay:
            self.replays += 1
        for i, image in enumerate(images):
            prefix = images[:i + 1]
            state = self.step(state, image, prefix)
            if state is None:
                break
            values = state[0]
            trace.append(values)
            if other is not None:
                self.scans += 1
                try:
                    again = other.scan(image, self.dt)
                    for name in self.outputs:
                        if values[name] != again[name]:
                            self.add('P_DETERMINISM', name, 'Two cold starts with identical inputs produce different outputs.', prefix)
                except (ValueError, ArithmeticError) as exc:
                    self.add('P_DETERMINISM', 'runtime', str(exc), prefix)
            if i >= 3 and all(x == image for x in images[i-3:i+1]):
                for name in self.bool_outputs:
                    a, b, c, d = (v[name] for v in trace[-4:])
                    if a == c and b == d and a != b:
                        self.add('P_OSCILLATION', name, 'Output toggles each scan for 4 scans with constant inputs; confirm intentional cycling.', prefix, 'warning')
        return trace

    def scenarios(self):
        for case in self.tests.get('cases', []):
            image = dict(self.inputs); images = []
            for step in case['steps']:
                image = dict(image, **step.get('in', {}))
                images.extend([image] * min(step.get('scans', 1), self.max_steps - len(images)))
                if len(images) >= self.max_steps:
                    break
            if images:
                self.sequence(images)
        for _ in range(12):
            image = self.image()
            self.sequence([image] * self.max_steps)
            self.sequence([self.image() for _ in range(self.max_steps)])
        if self.max_steps >= 3:
            for out, h in sorted(self.glitch):
                for _ in range(16):
                    image = dict(self.image(), **{h: True})
                    normal = self.sequence([image] * 3, replay=False)
                    glitch = self.sequence([image, dict(image, **{h: False}), image], replay=False)
                    if len(normal) == len(glitch) == 3 and normal[0][out] == normal[1][out] and normal[1][out] != glitch[1][out]:
                        self.add('P_GLITCH', f'{out}/{h}', 'A one-scan glitch on a healthy-state signal used as an NC contact changes the output.', [image, dict(image, **{h: False}), image], 'warning')
                        break

    def reset_search(self, alphabet):
        # Check the shortest observed path to the TRUE state of each latched output.
        for name, (start, prefix) in sorted(self.active.items()):
            images = alphabet or [self.image() for _ in range(64)]
            # Prioritize reset/stop inputs; the model still verifies the result.
            images = sorted(images, key=lambda x: (-sum(bool(v) for k, v in x.items() if 'reset' in k.lower()), sum(bool(x[h]) for h in self.healthy)))
            frontier = [(start, [])]; seen = {self.key(start)}
            count = 0; found = False; incomplete = False
            for _ in range(self.max_steps):
                next_frontier = []
                for state, path in frontier:
                    for image in images:
                        if count >= max(len(images), 1024):
                            incomplete = True
                            break
                        count += 1
                        result = self.step(state, image, prefix + path + [image], inspect=False)
                        if result is None:
                            incomplete = True
                            continue
                        if not result[0][name]:
                            found = True
                            break
                        key = self.key(result)
                        if key not in seen:
                            seen.add(key)
                            next_frontier.append((result, path + [image]))
                    if found or incomplete:
                        break
                if found or incomplete or not next_frontier:
                    break
                frontier = next_frontier
            if found:
                self.reset_checked.add(name)
            elif alphabet and not incomplete and not self.numeric:
                self.reset_checked.add(name)
                self.add('P_STUCK', name, f'No reset sequence found within {self.max_steps} scans from the reached TRUE state.', prefix, 'warning')
            else:
                self.reset_inconclusive.add(name)

    def run(self):
        alphabet = self.alphabet()
        self.exhaustive(alphabet)
        self.scenarios()
        self.reset_search(alphabet)
        return {'template': self.data['id'], 'level': 'software_checked', 'seed': self.seed,
                'max_steps': self.max_steps, 'scan_ms': self.dt, 'bool_inputs': len(self.bool_names),
                'numeric_input_values': self.numeric, 'alphabet_size': len(alphabet),
                'exhaustive_depth': self.exhaustive_depth, 'exhaustive_scans': self.exhaustive_scans,
                'scans': self.scans, 'determinism_replays': self.replays,
                'invariants': [n for n, _ in self.invariants], 'pairs': self.pairs,
                'stop_outputs': self.stop, 'glitch_candidates': sorted(self.glitch),
                'latches_checked': sorted(self.reset_checked),
                'latches_inconclusive': sorted(self.reset_inconclusive | (self.latches - self.active.keys())),
                'findings': sorted(self.findings.values(), key=lambda f: (f['property'], f['symbol']))}


def check(data, tests=None, max_steps=12, seed=20261209, budget=8192, factory=STTemplateModel):
    ladder_ir.validate(data)
    return Search(data, tests or {}, max_steps, seed, budget, factory).run()


def read_tests(path, props=None):
    tc = path.parent / 'testcases.json'
    tests = load(tc) if tc.exists() else {}
    if props:
        extra = load(props)
        if isinstance(extra, list):
            extra = {'properties': extra}
        if not isinstance(extra, dict):
            raise ValueError('--props must be an object or list.')
        for key in ('properties', 'invariants'):
            tests[key] = tests.get(key, []) + extra.get(key, [])
        if 'scan_ms' in extra:
            tests['scan_ms'] = extra['scan_ms']
    return tests


FIXTURES = Path(__file__).resolve().parent / 'fixtures' / 'property'


def self_test():
    expected = load(FIXTURES / 'expected.json')
    failures = 0
    for name, spec in sorted(expected.items()):
        try:
            data = load(FIXTURES / name)
            got = check(data, spec.get('tests'), max_steps=4, seed=17, budget=256)
            actual = {f['property'] for f in got['findings']}
            if actual != set(spec['findings']):
                raise AssertionError(f'Expected {spec["findings"]}, got {sorted(actual)}')
            if any(not f['inputs'] for f in got['findings']):
                raise AssertionError('Missing counterexample.')
            print(f'PASS {name}: {sorted(actual)}')
        except Exception as exc:
            print(f'FAIL {name}: {exc}')
            failures += 1
    # Inject a model fault in the self-test because valid ST is deterministic.
    class Unstable(STTemplateModel):
        serial = 0
        def __init__(self, text, data):
            super().__init__(text, data)
            Unstable.serial += 1
            self.flip = Unstable.serial % 2
        def scan(self, inputs, dt=100):
            values = super().scan(inputs, dt)
            if self.flip:
                values['Run'] = not values['Run']
            return values
    got = check(load(FIXTURES / 'determinism_good.json'), max_steps=4, seed=17, budget=256, factory=Unstable)
    ok = any(f['property'] == 'P_DETERMINISM' for f in got['findings'])
    print(('PASS' if ok else 'FAIL') + ' P_DETERMINISM (model fault injection)')
    failures += not ok
    print(f'Total: {len(expected) + 1 - failures}/{len(expected) + 1} PASS')
    return int(bool(failures))


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', type=Path)
    parser.add_argument('--props', type=Path)
    parser.add_argument('--max-steps', type=int, default=12)
    parser.add_argument('--seed', type=int, default=20261209)
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--all-templates', action='store_true')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args(argv)
    if sum((args.file is not None, args.all_templates, args.self_test)) != 1 or not 1 <= args.max_steps <= 1000:
        parser.error('Select one mode and set max-steps between 1 and 1000.')
    if args.props and not args.file:
        parser.error('--props is only supported for individual files.')
    if args.self_test:
        return self_test()
    paths = [args.file] if args.file else [p / 'program.ladder.json' for p in plc_io.template_dirs(True).values()]
    reports = []; failures = []
    start = time.monotonic()
    for path in paths:
        try:
            report = check(load(path), read_tests(path, args.props), args.max_steps, args.seed,
                           budget=1536 if args.all_templates else 8192)
            reports.append(report)
            if not args.json:
                print(f'{report["template"]}: {report["scans"]} scan, exhaustive depth {report["exhaustive_depth"]}, {len(report["findings"])} findings', flush=True)
                for finding in report['findings']:
                    print(json.dumps(finding, ensure_ascii=False), flush=True)
        except Exception as exc:
            failures.append({'file': str(path), 'error': str(exc)})
            if not args.json:
                print(f'{path}: {exc}', flush=True)
    findings = Counter(f['property'] for r in reports for f in r['findings'])
    severity = Counter(f['severity'] for r in reports for f in r['findings'])
    summary = {'templates': len(reports), 'failed': failures, 'scans': sum(r['scans'] for r in reports),
               'exhaustive_depth': dict(Counter(r['exhaustive_depth'] for r in reports)),
               'findings': dict(findings), 'severity': dict(severity),
               'elapsed_seconds': round(time.monotonic() - start, 2)}
    print(json.dumps({'summary': summary, 'reports': reports} if args.json else summary, ensure_ascii=False))
    return int(bool(failures or severity['error']))


if __name__ == '__main__':
    raise SystemExit(main())
