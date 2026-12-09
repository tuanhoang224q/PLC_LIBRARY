"""GĐ 6 template checks: Ladder-IR validation, deterministic exports, XML links, sources,
and scan test cases run on both the ST-subset and the FX3U IL-subset software models.

python tools/evaluate_templates.py                 # all 30_templates/G*/<template>/
python tools/evaluate_templates.py --group G01_basic
python tools/evaluate_templates.py --group G02_timer_counter --only traffic_light --no-report
Software models only: no IDE import/compile, no PLC hardware.
"""
import argparse, csv, json, pathlib, re, math, xml.etree.ElementTree as ET
from ladder_ir import ROOT, validate, emit_il, emit_st, emit_xml, emit_siemens, NUMERIC, check_number
from evaluate_ladder import STModel, ILModel, boolean, f32

EXPORTS = [('program.st', emit_st), ('program.fx3u.il', emit_il), ('program.plcopen.xml', emit_xml), ('siemens_lad.md', emit_siemens)]


class STTemplateModel(STModel):
    """ST subset model + set/reset IF lines; every symbol starts FALSE (cold, non-retentive)."""
    def __init__(self, text, data):
        super().__init__(text)
        for v in data['variables']:
            if v['type'] not in NUMERIC:self.values[v['name'] if v['type'] == 'BOOL' else v['name'] + '.Q'] = False

    def scan(self, inputs, dt=100):
        plain = []
        for line in self.lines:
            m = re.fullmatch(r'IF (.+) THEN (\w+) := (TRUE|FALSE); END_IF;', line)
            plain.append(('if', m) if m else ('line', line))
        self.values.update({k:f32(v) if self.types.get(k)=='REAL' else v for k,v in inputs.items()})
        for kind, item in plain:
            if kind == 'if':
                if boolean(item[1], self.values): self.values[item[2]] = item[3] == 'TRUE'
            else:
                saved, self.lines = self.lines, [item]
                try: super().scan({}, dt)
                finally: self.lines = saved
        return self.values


def run_case(data, tests, case, check, label, st_text=None, il_text=None):
    binding = data['bindings']['mitsubishi_fx3u']
    st = STTemplateModel(emit_st(data) if st_text is None else st_text, data); il = ILModel(emit_il(data) if il_text is None else il_text,data)
    variables={v['name']:v for v in data['variables']}
    inputs = {v['name']: v.get('initial',0) if v['type'] in NUMERIC else False for v in data['variables'] if v['role'] == 'input'}
    dt = tests.get('scan_ms', 100); scan_no = 0
    def il_value(name):
        base = name.split('.')[0];typ=variables[base]['type']
        if typ in NUMERIC:return il.read_word(binding[base],16 if typ=='INT' else 32,typ=='REAL')
        return bool(il.values.get(binding[base], False))
    for si, step in enumerate(case['steps']):
        for k in step.get('in', {}):
            if k not in inputs: raise ValueError(f'{label}: {k} is not an input')
            typ=variables[k]['type']; val=step['in'][k]
            if typ in NUMERIC:check_number(val,typ)
            elif type(val) is not bool:raise ValueError('BOOL input must be boolean')
        inputs.update(step.get('in', {}))
        n = step.get('scans', 1)
        for i in range(n):
            s = st.scan(dict(inputs), dt); il.scan({binding[k]: v for k, v in inputs.items()}, dt)
            # ST and IL models must agree on every declared symbol, every scan.
            for v in data['variables']:
                name = v['name'] if v['type'] in NUMERIC|{'BOOL'} else v['name'] + '.Q'
                equal=math.isclose(s[name],il_value(name),rel_tol=1e-6,abs_tol=0.0) if v['type']=='REAL' else s[name]==il_value(name)
                if not equal:
                    raise AssertionError(f'{label} step {si} scan {scan_no}: ST/IL disagree on {name}')
            for inv in tests.get('invariants', []):
                if not boolean(inv, s): raise AssertionError(f'{label} step {si} scan {scan_no}: invariant {inv}')
            want = dict(step.get('expect_each', {}))
            if i == n - 1: want.update(step.get('expect', {}))
            for name, value in want.items():
                typ=variables[name.split('.')[0]]['type'];tol=tests.get('tolerance',1e-4)
                if isinstance(value,dict):
                    if typ!='REAL':raise ValueError('Tolerance object is only valid for REAL')
                    tol=value['tol'];value=value['value']
                if typ=='REAL':
                    if not isinstance(tol,(int,float)) or not math.isfinite(tol) or tol<0:raise ValueError('Invalid REAL tolerance')
                    equal=math.isclose(s[name],value,rel_tol=0,abs_tol=tol)
                else:equal=s[name]==value
                if not equal: raise AssertionError(f'{label} step {si} scan {scan_no}: {name}={s[name]} expected {value}')
            scan_no += 1
    check(f'{label}', True)
    return scan_no


def run(root, group, only=None, write=True):
    checks = []; summary = {}
    def check(name, ok):
        if not ok: raise AssertionError(name)
        checks.append(name)
    docs = {r['doc_id']: r for r in csv.DictReader((root / 'tracking/registry.csv').open(encoding='utf-8-sig'))}
    pattern = f'{group}/*/program.ladder.json' if group else 'G*/*/program.ladder.json'
    files = sorted((root / '30_templates').glob(pattern))
    if not files: raise SystemExit('No templates found for ' + pattern)
    if only: files = [f for f in files if f.parent.name in only]
    if not files: raise SystemExit('No templates match --only')
    for f in files:
        data = json.loads(f.read_text(encoding='utf-8')); tid = data['id']
        check(f'folder_matches_id_{tid}', f.parent.name == tid)
        validate(data); check(f'ladder_ir_valid_{tid}', True)
        for s in data['sources']:
            row = docs.get(s['doc_id'])
            check(f"source_{tid}_{s['doc_id']}_{s['page_start']}", row is not None and 1 <= s['page_start'] <= s['page_end'] <= int(row['pages']))
        for name, emit in EXPORTS:
            p = f.parent / name
            check(f'deterministic_{tid}_{name}', p.exists() and p.read_text(encoding='utf-8') == emit(data))
        xml = ET.fromstring(emit_xml(data)); ns = {'p': 'http://www.plcopen.org/xml/tc6_0201'}
        ids = [n.attrib['localId'] for n in xml.findall('.//p:LD/*', ns)]
        check(f'xml_ids_{tid}', len(ids) == len(set(ids)))
        check(f'xml_links_{tid}', all(c.attrib['refLocalId'] in ids for c in xml.findall('.//p:connection', ns)))
        check(f'readme_{tid}', (f.parent / 'README.md').exists())
        tests = json.loads((f.parent / 'testcases.json').read_text(encoding='utf-8'))
        check(f'testcases_match_{tid}', tests['template'] == tid and tests['cases'])
        scans = sum(run_case(data, tests, case, check, f"case_{tid}_{i}") for i, case in enumerate(tests['cases']))
        summary[tid] = {'group': f.parent.parent.name, 'cases': len(tests['cases']), 'scans': scans,
                        'invariants': tests.get('invariants', []), 'rungs': len(data['rungs'])}
    report = {'checks_passed': len(checks), 'templates': summary, 'checks': checks,
              'scope': 'Ladder-IR schema/semantics, deterministic exports, PLCopen XML link structure, source page ranges, scan test cases on ST-subset and FX3U IL-subset models (100 ms ideal scan).',
              'not_tested': ['GX Works import/compile', 'CODESYS import/compile', 'TIA Portal build', 'PLC hardware timing', 'Contactor mechanical release time'],
              'xml_xsd': 'powershell -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates/<group> -Expected <n> -ReportPath tracking/template_xml_validation.json'}
    if write: (root / 'tracking/template_validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'passed': len(checks), 'templates': len(summary)}))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__); ap.add_argument('--root', type=pathlib.Path, default=ROOT); ap.add_argument('--group')
    ap.add_argument('--only', nargs='+', help='template folder names'); ap.add_argument('--no-report', action='store_true')
    a = ap.parse_args(); run(a.root, a.group, a.only, not a.no_report)
