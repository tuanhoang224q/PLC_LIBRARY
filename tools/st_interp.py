"""ST scan cycle model, software_checked level.
Sources: 63b123cc9026 PDF 38-41 (edges, counters, timers);
746a3f0dfafc PDF 1-6 (expressions/statements). Numeric and CTU conventions
follow LADDER_IR_SPEC.md/ANALOG_V1_NOTES.md; CODESYS pin names follow S08.
Additional design without a source: ideal scan cycle, step budget, and testing.
"""
import argparse
import itertools
import json
import math
import operator
import sys
from pathlib import Path
from st_parser import parse, STError, Semantic, FB, NUM, Token
from evaluate_ladder import f32, wrap, quotient, boolean
from ladder_ir import check_number

BITS = {'INT':16,'DINT':32,'LINT':64}
MAX_STEPS = 20000
OPS = {'+':operator.add,'-':operator.sub,'*':operator.mul,
       '=':operator.eq,'<>':operator.ne,'<':operator.lt,'>':operator.gt,
       '<=':operator.le,'>=':operator.ge,'XOR':operator.xor}


def coerce(value, typ, external=False):
    if typ == 'BOOL':
        if type(value) is not bool: raise ValueError('BOOL requires TRUE/FALSE.')
        return value
    if typ == 'REAL':
        if external: check_number(value,typ)
        return f32(value)
    if type(value) is not int: raise ValueError(f'{typ} requires an integer.')
    if typ in BITS:
        if external:
            if typ in {'INT','DINT'}: check_number(value,typ)
            elif not -2**63<=value<2**63: raise ValueError('LINT out of range.')
        return wrap(value,BITS[typ])
    if typ == 'WORD':
        if external and not 0<=value<=65535: raise ValueError('WORD out of range.')
        return value % 65536
    if typ == 'TIME':
        if not 0<=value<=2**32-1: raise ValueError('TIME out of range.')
        return value
    raise ValueError(f'Unsupported type {typ}.')


class Flow(Exception):
    pass


class STProgram:
    def __init__(self, text, input_names=None, max_steps=MAX_STEPS):
        self.program = parse(text) if isinstance(text,str) else text
        self.symbols = self.program.symbols
        self.input_names = {s.token.key for s in self.symbols.values()
                            if s.block=='VAR_INPUT' or (s.address or '').startswith('%I')}
        if input_names is not None:
            for name in input_names:
                key = name.upper()
                s = self.symbols.get(key)
                if s is None or s.typ in FB or s.constant or s.block=='VAR_OUTPUT' or (s.address or '').startswith('%Q'):
                    raise ValueError(f'Invalid input: {name}')
                self.input_names.add(key)
        self.max_steps = max_steps
        self.values = {}
        self.fbs = {}
        self.clock = 0
        self.steps = 0
        for key,s in self.symbols.items():
            if s.typ in FB:
                ins,outs=FB[s.typ]
                self.fbs[key]={'inputs':{p:False if t=='BOOL' else 0 for p,t in ins.items()},
                               'prev':s.typ=='F_TRIG','start':None,'cv':0}
                for member,typ in outs.items(): self.values[key+'.'+member]=False if typ=='BOOL' else 0
            else:
                self.values[key]=False if s.typ=='BOOL' else 0
        for key,s in self.symbols.items():
            if s.initial: self.values[key]=coerce(self.eval(s.initial),s.typ,True)

    def fault(self,node,message,code='RUNTIME'):
        raise STError(code,node.token,message,self.program.source)

    def tick(self,node):
        self.steps += 1
        if self.steps>self.max_steps: self.fault(node,'Step limit exceeded in a single scan cycle.','STEP_LIMIT')

    def key(self,node):
        return node.token.key + ('.'+node.args[0] if node.args[0] else '')

    def eval(self,n):
        self.tick(n)
        try:
            if n.kind=='literal': return coerce(n.args[0],n.typ,True)
            if n.kind=='ref': return self.values[self.key(n)]
            op=n.token.key
            if n.kind=='unary':
                x=self.eval(n.args[0])
                return not x if op=='NOT' else coerce(-x if op=='-' else x,n.typ)
            if n.kind=='binary':
                a,b=n.args
                x=self.eval(a)
                if op in {'AND','&'}: return x and self.eval(b)
                if op=='OR': return x or self.eval(b)
                y=self.eval(b)
                if op in OPS: z=OPS[op](x,y)
                elif op=='/': z=x/y if n.typ=='REAL' else quotient(x,y)
                elif op=='MOD': z=x-quotient(x,y)*y
                elif op=='**':
                    if n.typ=='REAL': z=x**y
                    elif y<0: raise ValueError('Negative integer exponent.')
                    elif n.typ in BITS: z=pow(x,y,2**BITS[n.typ])
                    else: z=pow(x,y,65536)
                else: raise ValueError('Unsupported operator.')
                return coerce(z,n.typ)
            args=[self.eval(a) for a in n.args]
            if op=='LIMIT':
                lo,x,hi=args
                if lo>hi: raise ValueError('LIMIT: lower bound exceeds upper bound.')
                return coerce(min(hi,max(lo,x)),n.typ)
            x=args[0]
            if op=='TRUNC':
                if not -2147483583<=x<=2147483583: raise ValueError('TRUNC out of range.')
                return math.trunc(x)
            if '_TO_' in op:
                if n.typ=='BOOL': return bool(x)
                if isinstance(x,bool): x=int(x)
                if isinstance(x,float) and n.typ!='REAL':
                    # The analog code uses TRUNC; direct REAL_TO_* conversion rounds.
                    x=round(x)
                    return coerce(x,n.typ,True)
                return coerce(x,n.typ)
            raise ValueError('Unsupported function.')
        except STError:
            raise
        except (ValueError,ArithmeticError,TypeError) as e:
            self.fault(n,str(e))

    def assign(self,node,value):
        try: self.values[self.key(node)]=coerce(value,node.typ)
        except (ValueError,ArithmeticError,TypeError) as e: self.fault(node,str(e))

    def call(self,n):
        key=n.token.key
        typ=self.symbols[key].typ
        state=self.fbs[key]
        ins=state['inputs']
        outputs=[]
        for param,direction,expr in n.args:
            if direction=='in':
                try: ins[param.key]=coerce(self.eval(expr),FB[typ][0][param.key],True)
                except STError: raise
                except ValueError as e: self.fault(n,str(e))
            else: outputs.append((param.key,expr))
        previous=state['prev']
        if typ in {'R_TRIG','F_TRIG'}:
            current=ins['CLK']
            q=current and not previous if typ=='R_TRIG' else previous and not current
        elif typ in {'CTU','CTD'}:
            current=ins['CU' if typ=='CTU' else 'CD']
            cv,pv=state['cv'],ins['PV']
            if typ=='CTU':
                if ins['RESET']: cv=0
                elif current and not previous and cv<pv: cv+=1
                q=cv>=pv
            else:
                if ins['LOAD']: cv=pv
                elif current and not previous and cv>0: cv-=1
                q=cv==0
            state['cv']=cv
            self.values[key+'.CV']=cv
        else:
            current=ins['IN']
            pt=ins['PT']
            start=state['start']
            if typ=='TON':
                if not current: start=None
                elif not previous or start is None: start=self.clock
                et=min(pt,self.clock-start) if start is not None else 0
                q=current and et>=pt
            elif typ=='TOF':
                if current: start=None
                elif previous: start=self.clock
                et=min(pt,self.clock-start) if start is not None else 0
                q=current or (start is not None and et<pt)
            else:
                active=self.values[key+'.Q']
                if current and not previous and not active: start=self.clock
                et=min(pt,self.clock-start) if start is not None else 0
                q=start is not None and et<pt
                if not current and not q: start=None; et=0
            state['start']=start
            self.values[key+'.ET']=et
        state['prev']=current
        self.values[key+'.Q']=q
        for member,dest in outputs: self.assign(dest,self.values[key+'.'+member])

    def execute(self,body):
        for n in body:
            self.tick(n)
            kind=n.kind
            if kind=='assign':
                dest,value=n.args
                # Match the exported TRUNC conversion's conservative INT domain.
                if dest.typ=='INT' and value.kind=='function' and value.token.key=='TRUNC':
                    x=self.eval(value.args[0])
                    if not -32768<=x<=32767: self.fault(value,'TRUNC result is outside the INT range.')
                self.assign(dest,self.eval(value))
            elif kind=='fb': self.call(n)
            elif kind=='if':
                branches,other=n.args
                for cond,block in branches:
                    if self.eval(cond): self.execute(block); break
                else: self.execute(other)
            elif kind=='case':
                selector,branches,other=n.args
                x=self.eval(selector)
                for labels,block in branches:
                    if any(self.eval(lo)<=x<=self.eval(hi) for lo,hi in labels):
                        self.execute(block); break
                else: self.execute(other)
            elif kind=='for':
                var,start,end,step,block=n.args
                i,limit,delta=self.eval(start),self.eval(end),self.eval(step)
                if delta==0: self.fault(n,'BY is zero.','STEP_LIMIT')
                self.assign(var,i)
                try:
                    while i<=limit if delta>0 else i>=limit:
                        self.tick(n)
                        self.execute(block)
                        i=self.values[self.key(var)]+delta
                        self.assign(var,i)
                except Flow as e:
                    if str(e)!='exit': raise
            elif kind in {'while','repeat'}:
                cond,block=n.args
                try:
                    while kind=='repeat' or self.eval(cond):
                        self.tick(n)
                        self.execute(block)
                        if kind=='repeat' and self.eval(cond): break
                except Flow as e:
                    if str(e)!='exit': raise
            elif kind in {'return','exit'}: raise Flow(kind)

    def scan(self,inputs,dt_ms=100):
        if type(dt_ms) is not int or dt_ms<=0: raise ValueError('scan_ms requires a positive integer.')
        if not isinstance(inputs,dict): raise ValueError('Input must be an object.')
        self.steps=0
        for name,value in inputs.items():
            key=name.upper()
            if key not in self.input_names: raise ValueError(f'Variable {name} is not an input.')
            self.values[key]=coerce(value,self.symbols[key].typ,True)
        try: self.execute(self.program.body)
        except Flow as e:
            if str(e)!='return': raise
        self.clock+=dt_ms
        result={}
        for key,s in self.symbols.items():
            if s.typ in FB:
                for member in FB[s.typ][1]: result[s.token.text+'.'+member]=self.values[key+'.'+member]
            else: result[s.token.text]=self.values[key]
        return result


def equal(actual,expected,typ,tol=1e-4):
    if isinstance(expected,dict):
        if typ!='REAL': raise ValueError('Tolerance applies only to REAL.')
        tol=expected['tol'];expected=expected['value']
    if typ=='REAL':
        if not isinstance(tol,(int,float)) or not math.isfinite(tol) or tol<0: raise ValueError('Dung sai sai.')
        return math.isclose(actual,expected,rel_tol=0,abs_tol=tol)
    return type(actual)==type(expected) and actual==expected


def run_case(program,tests,case,input_names=None,reference=None):
    model=STProgram(program,input_names)
    names={s.token.key:s.token.text for s in model.symbols.values()}
    inputs={names[k]:model.values[k] for k in model.input_names}
    dt=tests.get('scan_ms',100)
    scans=0
    if not isinstance(case,dict) or not isinstance(case.get('steps'),list) or not case['steps']:
        raise ValueError('Test case requires a non-empty steps array.')
    for si,step in enumerate(case['steps']):
        for k,v in step.get('in',{}).items():
            if k.upper() not in model.input_names: raise ValueError(f'{k} is not an input.')
            inputs[names[k.upper()]]=v
        count=step.get('scans',1)
        if type(count) is not int or count<1: raise ValueError('scans requires a positive integer.')
        for i in range(count):
            actual=model.scan(inputs,dt)
            if reference:
                previous=reference.scan(dict(inputs),dt)
                for k,v in previous.items():
                    typ=model.symbols[k.split('.')[0].upper()].typ
                    match=math.isclose(actual[k],v,rel_tol=1e-6,abs_tol=0) if typ=='REAL' else actual[k]==v
                    if not match: raise AssertionError(f'scan {scans}: {k}={actual[k]} vs {v}')
            for inv in tests.get('invariants',[]):
                if not boolean(inv,actual): raise AssertionError(f'scan {scans}: invariant {inv}')
            wants=dict(step.get('expect_each',{}))
            if i==count-1: wants.update(step.get('expect',{}))
            lookup={k.upper():k for k in actual}
            for k,v in wants.items():
                name=lookup[k.upper()]
                base,_,member=k.upper().partition('.')
                typ=model.symbols[base].typ
                if member: typ=FB[typ][1][member]
                if not equal(actual[name],v,typ,tests.get('tolerance',1e-4)):
                    raise AssertionError(f'step {si}, scan {scans}: {name}={actual[name]} expected {v}')
            scans+=1
    return scans


def conformance_cases(name):
    # Additional design: convert the existing verification trace in evaluate_ladder.run
    # to the same test case format; preserve the original trace.
    cases=[]
    if name=='start_stop':
        for start,stop,fault,previous in itertools.product([False,True],repeat=4):
            cases.append({'steps':[
                {'in':{'Start':previous,'StopOK':True,'Fault':False},'expect':{'Run':previous}},
                {'in':{'Start':start,'StopOK':stop,'Fault':fault},
                 'expect':{'Run':stop and not fault and (start or previous)}}]})
    elif name=='on_delay':
        steps=[]; elapsed=0; previous=False
        for on in [False]+[True]*23+[False,True,True,False]:
            elapsed=elapsed+100 if on and previous else 0
            previous=on
            steps.append({'in':{'Enable':on},'expect':{'Done':on and elapsed>=2000}})
        cases.append({'steps':steps})
    elif name=='count_three':
        steps=[]; cv=0; previous=False
        trace=[(False,False),(True,False),(True,False),(False,False),(True,False),(False,False),(True,False),(False,False),(True,False),(False,False),(True,True),(False,True),(False,False),(True,False)]
        for pulse,reset in trace:
            cv=0 if reset else min(3,cv+int(pulse and not previous))
            previous=pulse
            steps.append({'in':{'Pulse':pulse,'Reset':reset},'expect':{'Reached':cv>=3,'Count.CV':cv}})
        cases.append({'steps':steps})
    else:
        raise ValueError(f'Missing testcases.json: {name}')
    return {'scan_ms':100,'cases':cases}


def check_templates():
    from evaluate_templates import STTemplateModel
    root=Path(__file__).resolve().parent.parent
    templates=root/'30_templates'
    files=sorted(templates.glob('G*/*/program.st'))+sorted(templates.glob('00_conformance/*/program.st'))
    good=cases=scans=failed=0
    for path in files:
        try:
            text=path.read_text(encoding='utf-8')
            program=parse(text)
            data=json.loads((path.parent/'program.ladder.json').read_text(encoding='utf-8'))
            test_path=path.parent/'testcases.json'
            if test_path.is_file():
                tests=json.loads(test_path.read_text(encoding='utf-8'))
            elif path.parent.parent.name=='00_conformance':
                tests=conformance_cases(path.parent.name)
            else:
                raise ValueError('Missing testcases.json')
            names=[v['name'] for v in data['variables'] if v['role']=='input']
            for case in tests['cases']:
                scans+=run_case(program,tests,case,names,STTemplateModel(text,data))
                cases+=1
            good+=1
        except Exception as e:
            print(f'{path.parent.name}: {type(e).__name__}: {e}')
            failed+=1
    print(f'templates: {good}/{len(files)} pass; cases: {cases}; scans: {scans}; failed templates: {failed}')
    return bool(files) and failed==0


def self_test():
    passed=failed=0
    def check(name,func):
        nonlocal passed,failed
        try:
            if not func(): raise AssertionError(name)
            passed+=1
        except Exception as e:
            failed+=1; print(f'{name}: {e}')
    def sequence(typ,call,steps,member='Q'):
        p=STProgram(f'VAR_INPUT x: BOOL; END_VAR VAR f: {typ}; END_VAR f({call});')
        return all(p.scan({'x':v},100)['f.'+member]==want for v,want in steps)
    check('TON',lambda:sequence('TON','IN:=x,PT:=T#200ms',[(True,False),(True,False),(True,True),(False,False)]))
    check('TON ET',lambda:sequence('TON','IN:=x,PT:=T#200ms',[(True,0),(True,100),(True,200),(False,0)],'ET'))
    check('TOF',lambda:sequence('TOF','IN:=x,PT:=T#200ms',[(False,False),(True,True),(False,True),(False,True),(False,False)]))
    check('TP',lambda:sequence('TP','IN:=x,PT:=T#200ms',[(True,True),(False,True),(True,False),(True,False),(False,False),(True,True)]))
    check('CTU',lambda:sequence('CTU','CU:=x,RESET:=FALSE,PV:=2',[(True,False),(True,False),(False,False),(True,True),(False,True),(True,True)]))
    check('CTD',lambda:sequence('CTD','CD:=NOT x,LOAD:=x,PV:=2',[(True,False),(False,False),(False,False),(True,False),(False,False)]))
    check('R_TRIG',lambda:sequence('R_TRIG','CLK:=x',[(False,False),(True,True),(True,False),(False,False),(True,True)]))
    check('F_TRIG',lambda:sequence('F_TRIG','CLK:=x',[(True,False),(False,True),(False,False),(True,False),(False,True)]))
    check('wrap',lambda:STProgram('VAR x: INT:=32767; y:DINT:=DINT#2147483647; END_VAR x:=x+1; y:=y+1;').scan({})=={'x':-32768,'y':-2147483648})
    check('loops',lambda:STProgram('VAR i,x:INT; END_VAR FOR i:=1 TO 3 DO x:=x+i; END_FOR; WHILE x<8 DO x:=x+1; END_WHILE; REPEAT x:=x-1; UNTIL x=6 END_REPEAT;').scan({})['x']==6)
    check('case',lambda:STProgram('VAR x:INT:=2; y:INT; END_VAR CASE x OF 1: y:=1; 2..4: y:=5; ELSE y:=9; END_CASE;').scan({})['y']==5)
    check('precedence',lambda:STProgram('VAR x,y:INT; END_VAR x:=-2**2; y:=2**3**2;').scan({})=={'x':-4,'y':64})
    check('CTD zero',lambda:sequence('CTD','CD:=x,LOAD:=FALSE,PV:=2',[(False,True),(True,True),(False,True)]))
    check('exit return',lambda:STProgram('VAR x:INT; END_VAR WHILE TRUE DO x:=1; EXIT; END_WHILE; RETURN; x:=2;').scan({})['x']==1)
    def runtime(text,code):
        try: STProgram(text,max_steps=100).scan({})
        except STError as e: return e.diagnostic['code']==code
        return False
    check('loop limit',lambda:runtime('WHILE TRUE DO END_WHILE;','STEP_LIMIT'))
    check('divide zero',lambda:runtime('VAR x:INT; END_VAR x:=1/0;','RUNTIME'))
    print(f'interpreter: {passed} pass, {failed} fail')
    return failed==0


if __name__=='__main__':
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--self-test',action='store_true')
    ap.add_argument('--check-templates',action='store_true')
    args=ap.parse_args()
    raise SystemExit(0 if (self_test() if args.self_test else check_templates()) else 1)
