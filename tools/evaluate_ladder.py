"""Core conformance checks. Software models only; no IDE or PLC execution."""
import argparse, ast, copy, csv, itertools, json, pathlib, re, xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator, ValidationError
from ladder_ir import ROOT, validate, emit_il, emit_st, emit_xml

def boolean(expr, values):
    text=re.sub(r'\bAND\b','and',expr);text=re.sub(r'\bOR\b','or',text);text=re.sub(r'\bNOT\b','not',text)
    text=re.sub(r'\b[A-Za-z_][A-Za-z0-9_.]*\b',lambda m:m[0] if m[0] in {'and','or','not'} else str(values[m[0]]),text)
    tree=ast.parse(text,mode='eval')
    if any(not isinstance(n,(ast.Expression,ast.BoolOp,ast.And,ast.Or,ast.UnaryOp,ast.Not,ast.Constant)) for n in ast.walk(tree)):raise ValueError('Unsupported test expression')
    return bool(eval(compile(tree,'<boolean-model>','eval'),{'__builtins__':{}},{}))

class STModel:
    def __init__(self,text):
        self.lines=text.split('END_VAR',1)[1].replace('END_PROGRAM','').strip().splitlines();self.values={};self.fbs={}
    def scan(self,inputs,dt=100):
        self.values.update(inputs)
        for line in self.lines:
            call=re.fullmatch(r'(\w+)\(IN := (.+), PT := T#(\d+)ms\);',line)
            counter=re.fullmatch(r'(\w+)\(CU := (.+), RESET := (.+), PV := WORD#(\d+)\);',line)
            if call:
                name,cond,pt=call.groups();enabled=boolean(cond,self.values);s=self.fbs.setdefault(name,{'et':0,'last':False})
                s['et']=min(int(pt),s['et']+dt) if enabled and s['last'] else 0;s['last']=enabled
                self.values[name+'.Q']=enabled and s['et']>=int(pt)
            elif counter:
                name,cond,reset,pv=counter.groups();cu=boolean(cond,self.values);rst=boolean(reset,self.values);s=self.fbs.setdefault(name,{'cv':0,'last':False})
                if rst:s['cv']=0
                elif cu and not s['last'] and s['cv']<int(pv):s['cv']+=1
                s['last']=cu;self.values[name+'.Q']=s['cv']>=int(pv)
            else:
                m=re.fullmatch(r'(\w+) := (.+);',line)
                if not m:raise ValueError('Unsupported ST in test model: '+line)
                self.values[m[1]]=boolean(m[2],self.values)
        return self.values

class ILModel:
    def __init__(self,text):self.lines=text.splitlines();self.values={};self.timers={};self.counters={}
    def scan(self,inputs,dt=100):
        self.values.update(inputs);stack=[];acc=None
        for line in self.lines:
            op,*args=line.split()
            if op=='END':break
            if op in {'LD','LDI'}:
                if acc is not None:stack.append(acc)
                acc=self.values.get(args[0],False);acc=not acc if op=='LDI' else acc
            elif op in {'AND','ANI','OR','ORI'}:
                value=self.values.get(args[0],False)
                if op.endswith('I'):value=not value
                acc=(acc and value) if op.startswith('AN') else (acc or value)
            elif op in {'ANB','ORB'}:
                left=stack.pop();acc=(left and acc) if op=='ANB' else (left or acc)
            elif op=='OUT':
                addr=args[0]
                if addr.startswith('T'):
                    s=self.timers.setdefault(addr,{'ticks':0,'on':False});preset=int(args[1][1:])
                    s['ticks']=min(preset,s['ticks']+dt//100) if acc and s['on'] else 0;s['on']=acc
                    self.values[addr]=bool(acc and s['ticks']>=preset)
                elif addr.startswith('C'):
                    s=self.counters.setdefault(addr,{'value':0,'edge':False});preset=int(args[1][1:])
                    if acc and not s['edge']:s['value']=min(preset,s['value']+1)
                    s['edge']=acc;self.values[addr]=s['value']>=preset
                else:self.values[addr]=bool(acc)
                acc=None
            elif op in {'SET','RST'}:
                if acc:
                    self.values[args[0]]=op=='SET'
                    if args[0] in self.counters:self.counters[args[0]]['value']=0
                acc=None
            else:raise ValueError('Unsupported IL '+op)
        assert not stack
        return self.values

def run(root, library):
    checks=[]
    def check(name,condition):
        if not condition:raise AssertionError(name)
        checks.append(name)
    schemas={p.stem.split('.')[0]:json.loads(p.read_text(encoding='utf-8')) for p in (root/'20_structured/schemas').glob('*.json')}
    for name,schema in schemas.items():Draft202012Validator.check_schema(schema);check('schema_'+name,True)
    docs={r['doc_id']:r for r in csv.DictReader((library/'tracking/registry.csv').open(encoding='utf-8-sig'))}
    examples={}
    for f in (root/'30_templates/00_conformance').glob('*/program.ladder.json'):
        data=json.loads(f.read_text(encoding='utf-8'));validate(data);examples[data['id']]=data
        for s in data['sources']:check('source_'+data['id']+'_'+str(s['page_start']),s['doc_id'] in docs and 1<=s['page_start']<=s['page_end']<=int(docs[s['doc_id']]['pages']))
        for name,emit in [('program.st',emit_st),('program.fx3u.il',emit_il),('program.plcopen.xml',emit_xml)]:check('deterministic_'+data['id']+'_'+name,(f.parent/name).read_text(encoding='utf-8')==emit(data))
        xml=ET.fromstring(emit_xml(data));ns={'p':'http://www.plcopen.org/xml/tc6_0201'}
        nodes=xml.findall('.//p:LD/*',ns);ids=[n.attrib['localId'] for n in nodes]
        check('xml_ids_'+data['id'],len(ids)==len(set(ids)))
        check('xml_links_'+data['id'],all(c.attrib['refLocalId'] in ids for c in xml.findall('.//p:connection',ns)))
    # Exhaustive start-stop truth table, including previous output state.
    d=examples['start_stop'];binding=d['bindings']['mitsubishi_fx3u']
    for start,stop,fault,previous in itertools.product([False,True],repeat=4):
        inputs={'Start':start,'StopOK':stop,'Fault':fault,'Run':previous}
        st=STModel(emit_st(d));il=ILModel(emit_il(d));expected=stop and not fault and (start or previous)
        check('start_stop_'+str((start,stop,fault,previous)),st.scan(inputs)['Run']==il.scan({binding[k]:v for k,v in inputs.items()})['Y000']==expected)
    # Timer: first enabled observation starts elapsed time at zero; exact 100ms test ticks.
    d=examples['on_delay'];st=STModel(emit_st(d));il=ILModel(emit_il(d));elapsed=0;prev=False
    for i,on in enumerate([False]+[True]*23+[False,True,True,False]):
        elapsed=elapsed+100 if on and prev else 0;prev=on;expected=on and elapsed>=2000
        check('timer_scan_'+str(i),st.scan({'Enable':on})['Done']==il.scan({'X000':on})['Y000']==expected)
    # Count holds while input high, saturates at three, reset wins simultaneous edge.
    d=examples['count_three'];st=STModel(emit_st(d));il=ILModel(emit_il(d));cv=0;prev=False
    trace=[(False,False),(True,False),(True,False),(False,False),(True,False),(False,False),(True,False),(False,False),(True,False),(False,False),(True,True),(False,True),(False,False),(True,False)]
    for i,(pulse,reset) in enumerate(trace):
        cv=0 if reset else min(3,cv+int(pulse and not prev));prev=pulse
        s=st.scan({'Pulse':pulse,'Reset':reset});v=il.scan({'X000':pulse,'X001':reset})
        check('counter_scan_'+str(i),s['Reached']==v['Y000']==(cv>=3) and st.fbs['Count']['cv']==il.counters['C0']['value']==cv)
    def rejected(name,data):
        try:validate(data)
        except (ValueError,ValidationError):
            # Schema validation and semantic rejection are both expected here.
            check('reject_'+name,True);return
        raise AssertionError('Accepted '+name)
    d=copy.deepcopy(examples['on_delay']);d['rungs'][0]['action']['preset_ms']=2050;rejected('timer_rounding',d)
    d=copy.deepcopy(examples['on_delay']);d['bindings']['mitsubishi_fx3u']['Delay']='T250';rejected('retentive_timer',d)
    d=copy.deepcopy(examples['on_delay']);d['rungs'].reverse();rejected('read_before_call',d)
    d=copy.deepcopy(examples['start_stop']);d['rungs'].append(copy.deepcopy(d['rungs'][0]));d['rungs'][-1]['id']='r2';rejected('duplicate_coil',d)
    d=copy.deepcopy(examples['start_stop']);d['rungs'][0]['action']['target']='Start';rejected('input_coil',d)
    d=copy.deepcopy(examples['start_stop']);d['bindings']['mitsubishi_fx3u']['Fault']='X0';rejected('alias',d)
    d=copy.deepcopy(examples['count_three']);d['rungs'][0]['action']['preset']=0;rejected('counter_zero',d)
    d=copy.deepcopy(examples['start_stop']);d['rungs'][0]['action']['condition']['children'][0]['ref']='Unknown';rejected('unknown_symbol',d)
    d=copy.deepcopy(examples['start_stop']);d['variables'][0]['retentive']=True;rejected('retention',d)
    d=copy.deepcopy(examples['start_stop']);d['sources'][0]['page_end']=1;rejected('source_range',d)
    # Other knowledge schemas must reject missing mandatory sources and unknown fields.
    for name,schema in schemas.items():
        check('reject_empty_'+name,not Draft202012Validator(schema).is_valid({}))
    # Synthetic positive fixtures are used only in memory, never as PLC knowledge records.
    def fixture(s):
        if 'const' in s:return s['const']
        if 'enum' in s:return s['enum'][0]
        t=s.get('type')
        if t=='object':return {k:fixture(s['properties'][k]) for k in s['required']}
        if t=='array':return [fixture(s['items']) for _ in range(s.get('minItems',0))]
        if t=='integer':return s.get('minimum',0)
        if t=='boolean':return False
        if isinstance(t,list):return None if 'null' in t else 0
        if t=='number':return 0
        if 'a-f0-9' in s.get('pattern',''):return '42ccf0ec3a21'
        return 'SCHEMA_TEST_ONLY'
    for name in ['instruction','memory_map','error_code','module']:
        data=fixture(schemas[name]);path=root/'20_structured/schemas'/(name+'.schema.json')
        validate(data,path);check('valid_fixture_'+name,True)
        bad=copy.deepcopy(data);bad['unexpected_field']=True
        check('unknown_field_'+name,not Draft202012Validator(schemas[name]).is_valid(bad))
    report={'session':'S06','checks_passed':len(checks),'checks':checks,'examples':list(examples),
            'scope':'Schema, structural XML links, deterministic generation, software ST-subset/IL-subset scan models.',
            'not_tested':['GX Works import/compile','CODESYS import/compile','TIA Portal build','PLC hardware timing','Counter reset release with CU held high'],
            'xml_xsd':'Run evaluate_ladder_xml.ps1 separately against bundled PLCopen TC6 2.01 XSD.'}
    (root/'tracking').mkdir(exist_ok=True)
    (root/'tracking/ladder_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'passed':len(checks),'examples':len(examples)}))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=pathlib.Path,default=ROOT);ap.add_argument('--library-root',type=pathlib.Path,default=ROOT);args=ap.parse_args();run(args.root,args.library_root)
