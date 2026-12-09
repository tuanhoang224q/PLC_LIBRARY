"""Core conformance checks and core/analog text interpreters.

Analog scan fixtures run via evaluate_templates.py --group 00_conformance --only
analog_scale_int analog_compare_alarm analog_real_math. No IDE or PLC execution.
"""
from fractions import Fraction
import argparse, ast, copy, csv, itertools, json, pathlib, re, math, struct, xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator, ValidationError
from ladder_ir import ROOT, validate, emit_il, emit_st, emit_xml

def boolean(expr, values):
    return bool(safe_expression(expr,values))

def f32(x):
    try: result=struct.unpack('<f',struct.pack('<f',x))[0]
    except (OverflowError,struct.error): raise ValueError('REAL float32 overflow')
    if not math.isfinite(result): raise ValueError('Non-finite REAL result')
    if x!=0 and abs(result)<2**-126: raise ValueError('FX3U REAL subnormal/underflow outside supported range')
    return result

def wrap(x,bits): return (int(x)+2**(bits-1))%2**bits-2**(bits-1)

def quotient(x,y):
    if y==0: raise ValueError('Division by zero in enabled instruction')
    return (abs(x)//abs(y))*(-1 if (x<0)!=(y<0) else 1)

def safe_expression(expr,values,numeric=False):
    """AST interpreter, never Python eval. Calls only in the emitted ST subset."""
    text=re.sub(r'\b(AND|OR|NOT|TRUE|FALSE)\b',lambda m:{'AND':'and','OR':'or','NOT':'not','TRUE':'True','FALSE':'False'}[m[0]],expr)
    text=text.replace('<>','!=');text=re.sub(r'(?<![<>=!:])=(?!=)','==',text)
    literals={}
    def literal(m):
        key='__literal_'+str(len(literals))
        while key in values or key in literals: key+='_'  # never shadow a declared symbol
        val=float(m[2]) if m[1]=='REAL' else int(m[2]); literals[key]=f32(val) if m[1]=='REAL' else val;return key
    text=re.sub(r'\b(REAL|DINT|INT)#([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)',literal,text)
    tree=ast.parse(text,mode='eval')
    def visit(n):
        if isinstance(n,ast.Constant) and type(n.value) in {int,float,bool}:return n.value
        if isinstance(n,ast.Name):
            if n.id in literals:return literals[n.id]
            if n.id not in values:raise ValueError('Unknown symbol '+n.id)
            return values[n.id]
        if isinstance(n,ast.Attribute) and isinstance(n.value,ast.Name) and n.attr=='Q':return values[n.value.id+'.Q']
        if isinstance(n,ast.UnaryOp):
            x=visit(n.operand)
            if isinstance(n.op,ast.Not):return not x
            if isinstance(n.op,ast.USub):return -x
            if isinstance(n.op,ast.UAdd):return x
        if isinstance(n,ast.BoolOp):
            vs=[bool(visit(x)) for x in n.values]
            return all(vs) if isinstance(n.op,ast.And) else any(vs)
        if isinstance(n,ast.Compare):
            left=visit(n.left); result=True
            for op,right in zip(n.ops,n.comparators):
                right=visit(right)
                fn={ast.Gt:lambda a,b:a>b,ast.GtE:lambda a,b:a>=b,ast.Lt:lambda a,b:a<b,ast.LtE:lambda a,b:a<=b,ast.Eq:lambda a,b:a==b,ast.NotEq:lambda a,b:a!=b}.get(type(op))
                if fn is None:raise ValueError('Unsupported comparison')
                result=result and fn(left,right);left=right
            return result
        if numeric and isinstance(n,ast.BinOp):
            x,y=visit(n.left),visit(n.right)
            if isinstance(n.op,ast.Add):z=x+y
            elif isinstance(n.op,ast.Sub):z=x-y
            elif isinstance(n.op,ast.Mult):z=x*y
            elif isinstance(n.op,ast.Div):
                if y==0:raise ValueError('Division by zero in enabled ST instruction')
                z=x/y if isinstance(x,float) or isinstance(y,float) else quotient(x,y)
            else:raise ValueError('Unsupported numeric operator')
            return f32(z) if isinstance(z,float) else z
        if numeric and isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and not n.keywords:
            name=n.func.id;args=[visit(x) for x in n.args]
            if name=='LIMIT' and len(args)==3:
                lo,x,hi=args
                if lo>hi:raise ValueError('LIMIT lower bound exceeds upper bound')
                return min(hi,max(lo,x))
            if len(args)==1:
                x=args[0]
                if name=='TRUNC':
                    if not -2147483583<=x<=2147483583:raise ValueError('FX3U REAL conversion out of range')
                    return math.trunc(x)
                if name in {'INT_TO_LINT','DINT_TO_LINT','INT_TO_DINT'}:return int(x)
                if name in {'LINT_TO_INT','DINT_TO_INT'}:return wrap(x,16)
                if name=='LINT_TO_DINT':return wrap(x,32)
                if name in {'INT_TO_REAL','DINT_TO_REAL'}:return f32(x)
            raise ValueError('Unsupported ST function '+name)
        raise ValueError('Unsupported test/ST expression')
    return visit(tree.body)

class STModel:
    def __init__(self,text):
        self.lines=text.split('END_VAR',1)[1].replace('END_PROGRAM','').strip().splitlines();self.values={};self.fbs={}
        self.types={}
        for name,typ,initial in re.findall(r'^\s+(\w+) : (BOOL|INT|DINT|REAL)(?: := ([^;]+))?;',text,re.M):
            self.types[name]=typ;self.values[name]=safe_expression(initial,{},True) if initial else (False if typ=='BOOL' else 0)
    def scan(self,inputs,dt=100):
        self.values.update({k:f32(v) if self.types.get(k)=='REAL' else v for k,v in inputs.items()})
        for line in self.lines:
            enabled=re.fullmatch(r'IF (.+) THEN (\w+) := (.+); END_IF;',line)
            if enabled:
                if not boolean(enabled[1],self.values):continue
                line=enabled[2]+' := '+enabled[3]+';'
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
                typ=self.types.get(m[1],'BOOL')
                if typ=='INT' and 'TRUNC(' in m[2]:
                    src=re.search(r'TRUNC\((.+)\)',m[2])[1].removesuffix(')')
                    if not -32768<=safe_expression(src,self.values,True)<=32767:raise ValueError('FX3U REAL_TO_INT out of range')
                value=safe_expression(m[2],self.values,typ!='BOOL')
                self.values[m[1]]=bool(value) if typ=='BOOL' else f32(value) if typ=='REAL' else wrap(value,16 if typ=='INT' else 32)
        return self.values

class ILModel:
    def __init__(self,text,data=None):
        self.lines=text.splitlines();self.values={};self.timers={};self.counters={};self.words={};self.first=True
        self.address_types={} if data is None else {data['bindings']['mitsubishi_fx3u'][v['name']]:v['type'] for v in data['variables']}

    def read_word(self,operand,bits=16,real=False):
        if operand.startswith('K'):return f32(int(operand[1:])) if real else int(operand[1:])
        if operand.startswith('E'):
            if not real:raise ValueError('E literal on integer instruction')
            return f32(float(operand[1:]))
        n=int(operand[1:]); raw=sum(self.words.get(n+i,0)<<(16*i) for i in range(bits//16))
        return struct.unpack('<f',struct.pack('<I',raw))[0] if real else wrap(raw,bits)

    def write_word(self,addr,value,bits=16,real=False):
        n=int(addr[1:]);raw=struct.unpack('<I',struct.pack('<f',f32(value)))[0] if real else int(value)%(2**bits)
        for i in range(bits//16):self.words[n+i]=(raw>>(16*i))&65535

    def numeric(self,op,args):
        """Execute emitted FX instructions against physical 16-bit words."""
        if op=='DECMP':
            x,y=[self.read_word(a,32,True) for a in args[:2]];n=int(args[2][1:])
            for i,v in enumerate([x>y,x==y,x<y]):self.values['M'+str(n+i)]=v
            return
        if op in {'MOV','DMOV','DEMOV'}:
            bits=16 if op=='MOV' else 32; real=op=='DEMOV'
            self.write_word(args[1],self.read_word(args[0],bits,real),bits,real);return
        if op in {'FLT','DFLT','INT','DINT'}:
            if op in {'FLT','DFLT'}:self.write_word(args[1],f32(self.read_word(args[0],16 if op=='FLT' else 32)),32,True)
            else:
                x=self.read_word(args[0],32,True);bits=16 if op=='INT' else 32
                low,high=(-32768,32767) if bits==16 else (-2147483583,2147483583)
                if not math.isfinite(x) or not low<=x<=high:raise ValueError('FX3U REAL conversion out of range')
                self.write_word(args[1],math.trunc(x),bits)
            return
        real=op.startswith('DE');bits=32 if op in {'DADD','DSUB','DMUL','DDIV','DLIMIT','DEADD','DESUB','DEMUL','DEDIV'} else 16
        base=op[2:] if real else op[1:] if bits==32 else op
        if base=='LIMIT':
            lo,hi,x=[self.read_word(a,bits) for a in args[:3]]
            if lo>hi:raise ValueError('LIMIT lower bound exceeds upper bound')
            self.write_word(args[3],min(hi,max(lo,x)),bits);return
        x,y=[self.read_word(a,bits,real) for a in args[:2]];dst=args[2]
        if base=='ADD':result=x+y
        elif base=='SUB':result=x-y
        elif base=='MUL':result=x*y
        elif base=='DIV':
            if y==0:raise ValueError('Division by zero in enabled IL instruction')
            result=x/y if real else quotient(x,y)
            if not real:
                if not -(2**(bits-1))<=result<2**(bits-1):raise ValueError('Native FX3U quotient overflow')
                self.write_word('D'+str(int(dst[1:])+bits//16),x-result*y,bits)
        else:raise ValueError('Unsupported numeric IL '+op)
        self.write_word(dst,result,bits*2 if base=='MUL' and not real else bits,real)

    def scan(self,inputs,dt=100):
        for addr,value in inputs.items():
            if addr.startswith('D'):
                typ=self.address_types[addr];self.write_word(addr,value,16 if typ=='INT' else 32,typ=='REAL')
            else:self.values[addr]=value
        self.values['M8000']=True;self.values['M8002']=self.first;self.first=False
        stack=[];acc=None
        for line in self.lines:
            op,*args=line.split()
            if op=='END':break
            compare=re.fullmatch(r'(LDD|LD)(>=|<=|<>|=|>|<)',op)
            numeric_ops={'MOV','DMOV','DEMOV','FLT','DFLT','INT','DINT','DECMP','LIMIT','DLIMIT'}|{p+o for p in ['','D','DE'] for o in ['ADD','SUB','MUL','DIV']}
            if compare:
                if acc is not None:stack.append(acc)
                x,y=[self.read_word(a,32 if compare[1]=='LDD' else 16) for a in args]
                acc={'=':x==y,'<>':x!=y,'>':x>y,'<':x<y,'>=':x>=y,'<=':x<=y}[compare[2]]
            elif op in numeric_ops:
                if acc:self.numeric(op,args)
                acc=None
            elif op in {'LD','LDI'}:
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

def run(root, library, write=True):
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
    # S36 regressions found by audit lane C.
    check('literal_placeholder_no_shadow',safe_expression('(__literal_0 > INT#0)',{'__literal_0':7}) is True
          and safe_expression('(__literal_0 > INT#5) AND (__literal_0_ < INT#1)',{'__literal_0':7,'__literal_0_':0}) is True)
    for x,y in [(2147483647,-3),(-2147483647,3),(-2147483648,3),(36,-5),(-36,5),(7,2),(-7,2),(2**24+1,-7)]:
        # Independent oracle: ST/IL models share quotient(), so cross-model agreement cannot catch it.
        check(f'quotient_oracle_{x}_{y}',quotient(x,y)==int(Fraction(x,y)))
    if 'analog_compare_alarm' in examples:
        base=copy.deepcopy(examples['analog_compare_alarm'])
        base['variables']=[v for v in base['variables'] if v['type'] not in {'TON','CTU'}]
        base['bindings']['mitsubishi_fx3u']={v['name']:base['bindings']['mitsubishi_fx3u'][v['name']] for v in base['variables']}
        real=next(v['name'] for v in base['variables'] if v['type']=='REAL' and v['role']=='input')
        coil=next(v['name'] for v in base['variables'] if v['type']=='BOOL' and v['role']!='input')
        def many(n):
            d=copy.deepcopy(base)
            d['rungs']=[{'id':'r1','comment':'scratch limit','action':{'kind':'coil','mode':'normal','target':coil,'condition':{'op':'series','children':[
                {'op':'compare','operator':'GT','in1':real,'in2':{'type':'REAL','value':float(i)}} for i in range(n)]}}}]
            return d
        validate(many(226));emit_il(many(226));check('real_compare_scratch_226_ok',True)
        rejected('real_compare_scratch_227',many(227))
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
    if write:
        (root/'tracking').mkdir(exist_ok=True)
        (root/'tracking/ladder_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'passed':len(checks),'examples':len(examples)}))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=pathlib.Path,default=ROOT);ap.add_argument('--library-root',type=pathlib.Path,default=ROOT);ap.add_argument('--no-report',action='store_true');args=ap.parse_args();run(args.root,args.library_root,not args.no_report)
