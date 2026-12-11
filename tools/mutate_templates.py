"""Systematic mutation of Ladder-IR templates (added in S40).

For each normal coil whose name matches --targets, remove each contact in the condition in turn,
run all test cases (ST + IL models + invariants), and print surviving mutants.
Surviving mutants must be killed by tests or justified as equivalent in the review.

  python tools/mutate_templates.py --group G07_motion [--only a b] [--targets REGEX]
  --all (added in S41): mutate every action with a condition (normal/set/reset coil, move, math...),
  remove both contacts and comparisons; --targets matches the coil target or dst of another action.
"""
import argparse, copy, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from evaluate_templates import run_case
from ladder_ir import validate

ROOT = pathlib.Path(__file__).resolve().parents[1]
DEFAULT_TARGETS = r'^(Ax\w*(Exec|Enable|Jog\w*)|Pulse\w*Exec|GripCmd|Drv\w*|Motor\w*|Valve\w*|Pump\w*)$'

def contact_paths(cond, path=(), leaves=('contact',)):
    if not isinstance(cond, dict): return []
    if cond.get('op') in leaves: return [path]
    out = []
    for i, c in enumerate(cond.get('children', [])): out += contact_paths(c, path + (i,), leaves)
    return out

def drop(cond, path):
    if not path: return None  # coil has only one contact: removing it makes the rung meaningless
    node = cond
    for p in path[:-1]: node = node['children'][p]
    if len(node['children']) < 2: return None
    return node['children'].pop(path[-1])

def run_tests(data, tests):
    def check(name, ok):
        if not ok: raise AssertionError(name)
    for i, case in enumerate(tests['cases']): run_case(data, tests, case, check, f'case{i}')

def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--group', required=True); ap.add_argument('--only', nargs='+')
    ap.add_argument('--targets', default=DEFAULT_TARGETS); ap.add_argument('--json', type=pathlib.Path)
    ap.add_argument('--all', action='store_true')
    a = ap.parse_args(); rx = re.compile(a.targets); report = {}
    for f in sorted((ROOT / '30_templates' / a.group).glob('*/program.ladder.json')):
        name = f.parent.name
        if a.only and name not in a.only: continue
        base = json.loads(f.read_text(encoding='utf-8'))
        tests = json.loads((f.parent / 'testcases.json').read_text(encoding='utf-8'))
        run_tests(base, tests)
        total = caught = 0; survived = []
        for ri, rung in enumerate(base['rungs']):
            act = rung['action']
            tgt = str(act.get('target', act.get('dst', '')))
            if a.all:
                if 'condition' not in act or not rx.match(tgt): continue
                leaves = ('contact', 'compare')
            else:
                if act.get('kind') != 'coil' or act.get('mode', 'normal') != 'normal' or not rx.match(tgt): continue
                leaves = ('contact',)
            for path in contact_paths(act.get('condition'), (), leaves):
                d = copy.deepcopy(base); ref = drop(d['rungs'][ri]['action']['condition'], path)
                if ref is None: continue
                try: validate(d)
                except Exception: continue
                total += 1
                if ref.get('op') == 'compare':
                    what = f"[{ref['in1']} {ref['operator']} {ref['in2'].get('value') if isinstance(ref['in2'], dict) else ref['in2']}]"
                else: what = f"{'/' if ref.get('negated') else ''}{ref['ref']}"
                kind = act.get('kind') if act.get('kind') != 'coil' else 'coil' + ('' if act.get('mode', 'normal') == 'normal' else ':' + act['mode'])
                label = f"{ri}:{kind} {tgt} -{what}" if a.all else f"{tgt} -{what}"
                try: run_tests(d, tests); survived.append(label)
                except AssertionError: caught += 1
        report[name] = {'total': total, 'caught': caught, 'survived': survived}
        print(f'{name}: {caught}/{total}')
        for s in survived: print('   survived:', s)
    if a.json: a.json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')

if __name__ == '__main__':
    main()
