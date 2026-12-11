"""Validate Ladder-IR 1.0 core_scan_v1 and additive 1.1 analog_v1.

python tools/ladder_ir.py export path/program.ladder.json --out path
python tools/ladder_ir.py validate data.json --schema schema.json
Exports: CODESYS Standard ST, FX3U mnemonic IL, PLCopen LD XML, Siemens LAD notes.
Exports are not certified IDE imports or hardware-tested programs.
"""
from __future__ import annotations
import argparse, json, re, math, struct
from decimal import Decimal
from pathlib import Path
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parent.parent
NS='http://www.plcopen.org/xml/tc6_0201'
ET.register_namespace('',NS)

NUMERIC={'INT','DINT','REAL'}
COMPARE={'GT':'>','GE':'>=','LT':'<','LE':'<=','EQ':'=','NE':'<>'}

def check_number(value, typ):
    if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value):
        raise ValueError('Expected finite '+typ+' number')
    if typ=='REAL':
        try: rounded=struct.unpack('<f',struct.pack('<f',value))[0]
        except (OverflowError,struct.error): raise ValueError('REAL outside float32 range')
        if value!=0 and abs(rounded)<2**-126: raise ValueError('FX3U REAL subnormal/underflow outside supported range')
    elif not isinstance(value,int) or not -(2**(15 if typ=='INT' else 31))<=value<2**(15 if typ=='INT' else 31):
        raise ValueError('Integer literal/initial/input outside '+typ+' range')

def operand_type(value, variables):
    if isinstance(value,str):
        if value not in variables or variables[value]['type'] not in NUMERIC: raise ValueError('Unknown/non-numeric operand '+value)
        return variables[value]['type']
    check_number(value['value'],value['type'])
    return value['type']

def real_literal(value):
    # FX E constants use a different exponent syntax. Plain decimal is portable.
    text=format(Decimal(str(float(value))),'f')
    return text if '.' in text else text+'.0'

def st_operand(value):
    if isinstance(value,str): return value
    val=value['value']; typ=value['type']
    return typ+'#'+(real_literal(val) if typ=='REAL' else str(val))

def st_numeric(a, variables):
    kind=a['kind']
    if kind=='move': return st_operand(a['src'])
    if kind=='convert':
        src=st_operand(a['src']); op=a['operator']
        if op=='REAL_TO_INT': return 'DINT_TO_INT(TRUNC('+src+'))'
        if op=='REAL_TO_DINT': return 'TRUNC('+src+')'
        return op+'('+src+')'
    if kind=='limit': return 'LIMIT('+', '.join(st_operand(a[k]) for k in ['mn','in','mx'])+')'
    typ=variables[a['out']]['type']; x=st_operand(a['in1']); y=st_operand(a['in2'])
    if typ!='REAL': x=typ+'_TO_LINT('+x+')'; y=typ+'_TO_LINT('+y+')'
    result='('+x+' '+{'ADD':'+','SUB':'-','MUL':'*','DIV':'/'}[a['operator']]+' '+y+')'
    return result if typ=='REAL' else 'LINT_TO_'+typ+'('+result+')'

class AnalogILExporter:
    """Lower numeric rungs using owned scratch D7000..7999/M7000..7679.

    Scratch is reused only between rungs. EN is latched before any destination
    write; comparisons are recomputed immediately before the consuming rung.
    """
    def __init__(self,data):
        self.data=data; self.variables={v['name']:v for v in data['variables']}
        self.bindings=data['bindings']['mitsubishi_fx3u']; self.lines=[]
        self.d=7000; self.m=7000

    def alloc(self,prefix,width):
        n=self.d if prefix=='D' else self.m
        if n+width>(8000 if prefix=='D' else 7678): raise ValueError(f'Analog scratch exhausted ({prefix} area); max {MAX_REAL_COMPARES_PER_RUNG} REAL compares per rung')
        if prefix=='D': self.d+=width
        else: self.m+=width
        return prefix+str(n)

    def operand(self,x,register=False):
        if isinstance(x,str): return self.bindings[x]
        typ=x['type']; value=x['value']
        if typ=='REAL' or register:
            dst=self.alloc('D',2)
            op={'INT':'MOV','DINT':'DMOV','REAL':'DEMOV'}[typ]
            literal=('E'+real_literal(value)) if typ=='REAL' else 'K'+str(value)
            self.lines+=['LD M8000',f'{op} {literal} {dst}']
            return dst
        return 'K'+str(value)

    def condition(self,e):
        if e['op']=='contact': return il_expr(e,self.bindings)
        if e['op']=='compare':
            x=self.operand(e['in1']); y=self.operand(e['in2']); typ=operand_type(e['in1'],self.variables)
            if typ!='REAL': return [('LDD' if typ=='DINT' else 'LD')+COMPARE[e['operator']]+' '+x+' '+y]
            m=self.alloc('M',3); n=int(m[1:])
            self.lines+=['LD M8000',f'DECMP {x} {y} {m}']
            # FNC110: base is S1>S2, base+1 equality, base+2 S1<S2.
            op=e['operator']; bit=m if op in {'GT','GE'} else 'M'+str(n+2)
            return ['LD '+bit]+(['OR M'+str(n+1)] if op in {'GE','LE'} else [])
        parts=[self.condition(c) for c in e['children']]
        out=parts[0]
        for part in parts[1:]: out=out+part+['ANB' if e['op']=='series' else 'ORB']
        return out

    def emit(self):
        for v in self.data['variables']:
            if v['type']=='BOOL' and v['role']!='input':
                self.lines+=['LD M8002','RST '+self.bindings[v['name']]]
            if v['type'] in NUMERIC and v['role']!='input':
                op={'INT':'MOV','DINT':'DMOV','REAL':'DEMOV'}[v['type']]
                val=('E'+real_literal(v.get('initial',0))) if v['type']=='REAL' else 'K'+str(v.get('initial',0))
                self.lines+=['LD M8002',f'{op} {val} {self.bindings[v["name"]]}']
        for r in self.data['rungs']:
            self.d=7000; self.m=7000; a=r['action']; kind=a['kind']
            if kind in {'coil','ton','ctu'}:
                if kind=='coil': self.lines+=self.condition(a['condition'])+[{'normal':'OUT','set':'SET','reset':'RST'}[a['mode']]+' '+self.bindings[a['target']]]
                elif kind=='ton': self.lines+=self.condition(a['input'])+[f"OUT {self.bindings[a['instance']]} K{a['preset_ms']//100}"]
                else:
                    count=self.condition(a['count']); reset=self.condition(a['reset'])
                    self.lines+=count+[f"OUT {self.bindings[a['instance']]} K{a['preset']}"]+reset+[f"RST {self.bindings[a['instance']]}"]
                continue
            fields={'move':['src'],'convert':['src'],'math':['in1','in2'],'limit':['mn','mx','in']}[kind]
            operands=[self.operand(a[k],kind=='convert') for k in fields]
            cond=self.condition(a['condition']); self.lines+=cond+['OUT M7679']
            dst=self.bindings[a.get('dst',a.get('out'))]; typ=self.variables[a.get('dst',a.get('out'))]['type']
            mov={'INT':'MOV','DINT':'DMOV','REAL':'DEMOV'}[typ]
            def enabled(text): self.lines.extend(['LD M7679',text])
            if kind=='move': enabled(f'{mov} {operands[0]} {dst}')
            elif kind=='limit': enabled(('D' if typ=='DINT' else '')+'LIMIT '+' '.join(operands)+' '+dst)
            elif kind=='convert':
                op={'INT_TO_REAL':'FLT','DINT_TO_REAL':'DFLT','REAL_TO_INT':'INT','REAL_TO_DINT':'DINT','INT_TO_DINT':'MUL'}[a['operator']]
                if op=='MUL':
                    tmp=self.alloc('D',2); enabled(f'MUL {operands[0]} K1 {tmp}'); enabled(f'DMOV {tmp} {dst}')
                else: enabled(f'{op} {operands[0]} {dst}')
            else:
                op=('DE' if typ=='REAL' else 'D' if typ=='DINT' else '')+a['operator']
                x,y=operands
                if typ!='REAL' and a['operator'] in {'MUL','DIV'}:
                    tmp=self.alloc('D',4)
                    if a['operator']=='DIV':
                        # Native MIN/-1 is an FX operation error. Lower it explicitly
                        # to MIN to implement the IR's modular integer contract.
                        cmp='LDD' if typ=='DINT' else 'LD'; low=-(2**(31 if typ=='DINT' else 15))
                        self.lines += [f'{cmp}= {x} K{low}',f'{cmp}= {y} K-1','ANB','OUT M7678',
                                       'LD M7679','ANI M7678',f'{op} {x} {y} {tmp}',
                                       'LD M7679','AND M7678',f'{mov} K{low} {tmp}']
                    else: enabled(f'{op} {x} {y} {tmp}')
                    enabled(f'{mov} {tmp} {dst}')
                else: enabled(f'{op} {x} {y} {dst}')
        return '\n'.join(self.lines+['END'])+'\n'

MAX_REAL_COMPARES_PER_RUNG=226  # (7678-7000)//3: each DECMP owns 3 scratch M bits, freed per rung

def count_real_compares(expr,variables):
    if expr['op']=='compare': return int(operand_type(expr['in1'],variables)=='REAL')
    return sum(count_real_compares(c,variables) for c in expr.get('children',[]))

def validate(data, schema_path=None):
    path=Path(schema_path) if schema_path else ROOT/'20_structured/schemas/ladder_ir.schema.json'
    schema=json.loads(path.read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    for source in data.get('sources',[]):
        if source['page_end'] < source['page_start']: raise ValueError('Reversed source pages')
    for region in data.get('regions',[]):
        if region['start']>region['end']: raise ValueError('Reversed memory region')
    for channel in data.get('channels',[]):
        if channel['range_min'] is not None and channel['range_max'] is not None and channel['range_min']>channel['range_max']:
            raise ValueError('Reversed channel range')
    if data.get('profile') not in {'core_scan_v1','analog_v1'}: return
    analog=data['profile']=='analog_v1'
    variables={v['name']:v for v in data['variables']}
    if len(variables)!=len(data['variables']): raise ValueError('Duplicate symbols')
    if len({r['id'] for r in data['rungs']})!=len(data['rungs']): raise ValueError('Duplicate rung ids')
    bindings=data['bindings']['mitsubishi_fx3u']
    if set(bindings)!=set(variables): raise ValueError('Missing or extra FX3U binding')
    canonical=set()
    for name, v in variables.items():
        address=bindings[name]; prefix=address[0]; number=int(address[1:],8 if prefix in 'XY' else 10)
        key=(prefix,number)
        if key in canonical: raise ValueError('Aliased device addresses')
        canonical.add(key)
        if analog and prefix=='M' and number>=7000: raise ValueError('M7000+ reserved by analog exporter')
        if v['type']=='BOOL':
            if v.get('initial',False) is not False: raise ValueError('BOOL initial must be FALSE')
            if v['role'] not in {'input','output','internal'}: raise ValueError('BOOL role')
            allowed={'input':'X','output':'Y','internal':'M'}[v['role']]
            if prefix!=allowed: raise ValueError('BOOL address role mismatch')
        elif v['type'] in NUMERIC:
            if not analog or v['role'] not in {'input','output','internal'} or prefix!='D': raise ValueError('Numeric role/address mismatch')
            width=1 if v['type']=='INT' else 2
            if number+width>7000: raise ValueError('D7000+ reserved by analog exporter')
            if width==2:
                if ('D',number+1) in canonical: raise ValueError('Overlapping D pair')
                canonical.add(('D',number+1))
            check_number(v.get('initial',0),v['type'])
        else:
            if v.get('initial',False) is not False: raise ValueError('FB initial must be FALSE or omitted')
            if v['role']!='instance': raise ValueError('FB role mismatch')
            if prefix!=('T' if v['type']=='TON' else 'C'): raise ValueError('FB address mismatch')
            if number>(191 if prefix=='T' else 99): raise ValueError('Unsupported timer/counter range for FX3U profile')
    called=set(); writers={}
    def check_expr(expr, depth=0):
        if depth>6: raise ValueError('Expression too deep for supported IL stack subset')
        if expr['op']=='contact':
            ref=expr['ref']; name=ref.split('.')[0]
            if name not in variables: raise ValueError('Unknown symbol '+ref)
            if '.' in ref:
                if name not in called or variables[name]['type'] not in {'TON','CTU'}: raise ValueError('FB Q read before its call')
            elif variables[name]['type']!='BOOL': raise ValueError('Contact must reference BOOL or instance.Q')
        elif expr['op']=='compare':
            if not analog: raise ValueError('compare requires analog_v1')
            t=operand_type(expr['in1'],variables)
            if t!=operand_type(expr['in2'],variables): raise ValueError('Comparison type mismatch')
            if t=='REAL' and expr['operator'] in {'EQ','NE'}: raise ValueError('REAL equality is unstable; use a tolerance band')
        else:
            for child in expr['children']: check_expr(child,depth+1)
    for rung in data['rungs']:
        a=rung['action']; kind=a['kind']
        for field in ['condition','input','count','reset']:
            if field in a: check_expr(a[field])
        if analog and sum(count_real_compares(a[f],variables) for f in ['condition','input','count','reset'] if f in a)>MAX_REAL_COMPARES_PER_RUNG:
            raise ValueError(f'Too many REAL compares in rung {rung["id"]}: FX3U scratch M7000..M7677 allows {MAX_REAL_COMPARES_PER_RUNG} (3 bits each)')
        if kind=='coil':
            target=a['target']
            if target not in variables or variables[target]['type']!='BOOL' or variables[target]['role']=='input':
                raise ValueError('Invalid coil target')
            previous=writers.setdefault(target,[])
            if previous and ('normal' in previous or a['mode']=='normal'): raise ValueError('Duplicate normal/mixed coil writer')
            previous.append(a['mode'])
        elif kind in {'move','math','convert','limit'}:
            if not analog: raise ValueError('Numeric action requires analog_v1')
            target=a.get('dst',a.get('out'))
            if target not in variables or variables[target]['type'] not in NUMERIC or variables[target]['role']=='input': raise ValueError('Invalid numeric destination')
            t=variables[target]['type']
            fields={'move':['src'],'math':['in1','in2'],'convert':['src'],'limit':['mn','in','mx']}[kind]
            types=[operand_type(a[f],variables) for f in fields]
            if kind=='convert':
                if a['operator']!=types[0]+'_TO_'+t: raise ValueError('Conversion type mismatch')
            elif any(x!=t for x in types): raise ValueError('Numeric type mismatch; explicit conversion required')
            if kind=='limit' and t=='REAL': raise ValueError('FX3U LIMIT is integer only; use compare + move for REAL')
        else:
            name=a['instance']
            if name not in variables or variables[name]['type']!=kind.upper(): raise ValueError('FB instance/type mismatch')
            if name in called: raise ValueError('FB must be called once per scan')
            if kind=='ton' and (a['preset_ms']%100 or not 100<=a['preset_ms']<=3276700):
                raise ValueError('FX3U T0..T191 requires exact 100 ms ticks and K1..K32767')
            called.add(name)
    if called!={n for n,v in variables.items() if v['type'] in {'TON','CTU'}}: raise ValueError('Uncalled FB')

def expression(e):
    if e['op']=='contact': return ('NOT ' if e['negated'] else '')+e['ref']
    if e['op']=='compare': return '('+st_operand(e['in1'])+' '+COMPARE[e['operator']]+' '+st_operand(e['in2'])+')'
    return '('+(' AND ' if e['op']=='series' else ' OR ').join(expression(c) for c in e['children'])+')'

def il_expr(e, bindings):
    if e['op']=='contact': return [('LDI' if e['negated'] else 'LD')+' '+bindings[e['ref'].split('.')[0]]]
    first,*rest=e['children']; out=il_expr(first,bindings)
    for child in rest:
        if child['op']=='contact':
            op=('ANI' if child['negated'] else 'AND') if e['op']=='series' else ('ORI' if child['negated'] else 'OR')
            out.append(op+' '+bindings[child['ref'].split('.')[0]])
        else:
            out+=il_expr(child,bindings)+[('ANB' if e['op']=='series' else 'ORB')]
    return out

def emit_il(data):
    if data['profile']=='analog_v1': return AnalogILExporter(data).emit()
    out=[]; bindings=data['bindings']['mitsubishi_fx3u']
    for r in data['rungs']:
        a=r['action']
        if a['kind']=='coil': out+=il_expr(a['condition'],bindings)+[{'normal':'OUT','set':'SET','reset':'RST'}[a['mode']]+' '+bindings[a['target']]]
        elif a['kind']=='ton': out+=il_expr(a['input'],bindings)+[f"OUT {bindings[a['instance']]} K{a['preset_ms']//100}"]
        elif a['kind']=='ctu':
            out+=il_expr(a['count'],bindings)+[f"OUT {bindings[a['instance']]} K{a['preset']}"]
            out+=il_expr(a['reset'],bindings)+[f"RST {bindings[a['instance']]}"]
    return '\n'.join(out+['END'])+'\n'

def emit_st(data):
    out=['(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)','PROGRAM '+data['id'],'VAR']
    for v in data['variables']:
        initial=(' := '+st_operand({'type':v['type'],'value':v.get('initial',0)})) if v['type'] in NUMERIC else (' := FALSE' if v['type']=='BOOL' else '')
        out.append('    '+v['name']+' : '+v['type']+initial+';')
    out.append('END_VAR')
    for rung in data['rungs']:
        a=rung['action']; kind=a['kind']
        if kind=='coil':
            cond=expression(a['condition']); target=a['target']
            out.append(f'{target} := {cond};' if a['mode']=='normal' else f"IF {cond} THEN {target} := {'TRUE' if a['mode']=='set' else 'FALSE'}; END_IF;")
        elif kind=='ton': out.append(f"{a['instance']}(IN := {expression(a['input'])}, PT := T#{a['preset_ms']}ms);")
        elif kind=='ctu': out.append(f"{a['instance']}(CU := {expression(a['count'])}, RESET := {expression(a['reset'])}, PV := WORD#{a['preset']});")
        else:
            dst=a.get('dst',a.get('out')); types={v['name']:v for v in data['variables']}
            out.append(f"IF {expression(a['condition'])} THEN {dst} := {st_numeric(a,types)}; END_IF;")
    return '\n'.join(out+['END_PROGRAM'])+'\n'

def emit_xml(data):
    def sub(parent,tag,**attrs):return ET.SubElement(parent,'{'+NS+'}'+tag,{k:str(v) for k,v in attrs.items()})
    project=ET.Element('{'+NS+'}project')
    sub(project,'fileHeader',companyName='PLC_LIBRARY',productName='Ladder-IR core exporter',productVersion='1.0',creationDateTime='2026-12-07T00:00:00Z')
    header=sub(project,'contentHeader',name=data['id']); coords=sub(header,'coordinateInfo')
    for kind in ['fbd','ld','sfc']:sub(sub(coords,kind),'scaling',x=1,y=1)
    types=sub(project,'types'); sub(types,'dataTypes'); pous=sub(types,'pous')
    pou=sub(pous,'pou',name=data['id'],pouType='program'); interface=sub(pou,'interface'); local=sub(interface,'localVars')
    for v in data['variables']:
        var=sub(local,'variable',name=v['name']); typ=sub(var,'type')
        if v['type']=='BOOL':sub(typ,'BOOL');sub(sub(var,'initialValue'),'simpleValue',value='FALSE')
        elif v['type'] in NUMERIC:
            sub(typ,v['type']);sub(sub(var,'initialValue'),'simpleValue',value=str(v.get('initial',0)))
        else:sub(typ,'derived',name=v['type'])
    ld=sub(sub(pou,'body'),'LD'); serial=0
    def node(tag,x,y,**attrs):
        nonlocal serial
        serial+=1; n=sub(ld,tag,localId=serial,**attrs); sub(n,'position',x=x,y=y); return n,serial
    def output(n,param=None):
        cp=sub(n,'connectionPointOut',**({'formalParameter':param} if param else {})); sub(cp,'relPosition',x=0,y=0)
    def connect(n,inputs):
        cp=sub(n,'connectionPointIn');sub(cp,'relPosition',x=0,y=0)
        for ref,param in inputs: sub(cp,'connection',refLocalId=ref,**({'formalParameter':param} if param else {}))
    def network(e,inputs,x,y):
        if e['op']=='compare':
            # Compare and Boolean AND are unconditional functions: disabling a
            # comparison must not leave a stale TRUE output in a series path.
            pins={'IN1':literal(st_operand(e['in1']),x,y+50),'IN2':literal(st_operand(e['in2']),x,y+100)}
            i=block(e['operator'],pins,x+120,y)
            i=block('AND',{'IN1':inputs,'IN2':[(i,'OUT')]},x+240,y)
            return [(i,'OUT')],x+360
        if e['op']=='contact':
            n,i=node('contact',x,y,negated=str(e['negated']).lower());connect(n,inputs);output(n);sub(n,'variable').text=e['ref']
            return [(i,None)],x+120
        if e['op']=='series':
            for child in e['children']:inputs,x=network(child,inputs,x,y)
            return inputs,x
        branches=[]; width=x
        for j,child in enumerate(e['children']):
            ends,endx=network(child,inputs,x,y+j*70);branches+=ends;width=max(width,endx)
        return branches,width
    def literal(text,x,y):
        n,i=node('inVariable',x,y);output(n);sub(n,'expression').text=text;return [(i,None)]
    def block(typ,pins,x,y):
        n,i=node('block',x,y,typeName=typ,executionOrderId=serial+1)
        ins=sub(n,'inputVariables')
        for pin,ends in pins.items():connect(sub(ins,'variable',formalParameter=pin),ends)
        sub(n,'inOutVariables');outs=sub(n,'outputVariables')
        for pin in ['ENO','OUT']:output(sub(outs,'variable',formalParameter=pin))
        return i
    for rn,rung in enumerate(data['rungs']):
        y=rn*350+80; rail,railid=node('leftPowerRail',0,y);output(rail,'rail')
        a=rung['action']; kind=a['kind']; feeds=[(railid,'rail')]
        if kind=='coil':
            ends,x=network(a['condition'],feeds,100,y)
            n,i=node('coil',x,y,storage={'normal':'none','set':'set','reset':'reset'}[a['mode']],executionOrderId=rn+1)
            connect(n,ends);output(n);sub(n,'variable').text=a['target']
            rr,_=node('rightPowerRail',x+100,y);connect(rr,[(i,None)])
        elif kind in {'move','math','convert','limit'}:
            ends,x=network(a['condition'],feeds,100,y)
            fields={'move':[('IN','src')],'math':[('IN1','in1'),('IN2','in2')],
                    'convert':[('IN','src')],'limit':[('MN','mn'),('IN','in'),('MX','mx')]}[kind]
            pins={'EN':ends}
            for j,(pin,field) in enumerate(fields):pins[pin]=literal(st_operand(a[field]),100,y+80*(j+1))
            typ={'move':'MOVE','limit':'LIMIT'}.get(kind,a.get('operator'))
            if kind=='convert' and a['operator'].startswith('REAL_TO_'):typ='TRUNC'
            dst_type=next(v['type'] for v in data['variables'] if v['name']==a.get('dst',a.get('out')))
            if kind=='math' and dst_type!='REAL':
                for pin in ['IN1','IN2']:
                    c=block(dst_type+'_TO_LINT',{'EN':ends,'IN':pins[pin]},x+100,y)
                    pins[pin]=[(c,'OUT')]
            i=block(typ,pins,x+200,y)
            if kind=='math' and dst_type!='REAL':
                i=block('LINT_TO_'+dst_type,{'EN':[(i,'ENO')],'IN':[(i,'OUT')]},x+400,y)
            if kind=='convert' and a['operator']=='REAL_TO_INT':
                i=block('DINT_TO_INT',{'EN':[(i,'ENO')],'IN':[(i,'OUT')]},x+400,y)
            n,_=node('outVariable',x+600,y);connect(n,[(i,'OUT')]);sub(n,'expression').text=a.get('dst',a.get('out'))
        else:
            pins={}; x=400
            if kind=='ton':
                pins['IN'],x=network(a['input'],feeds,100,y)
                pins['PT']=literal(f"T#{a['preset_ms']}ms",100,y+80)
            else:
                pins['CU'],x=network(a['count'],feeds,100,y)
                pins['RESET'],rx=network(a['reset'],feeds,100,y+80);x=max(x,rx)
                pins['PV']=literal('WORD#'+str(a['preset']),100,y+160)
            n,_=node('block',x+100,y,typeName=kind.upper(),instanceName=a['instance'],executionOrderId=rn+1)
            ins=sub(n,'inputVariables')
            for pin,ends in pins.items(): connect(sub(ins,'variable',formalParameter=pin),ends)
            sub(n,'inOutVariables');outs=sub(n,'outputVariables')
            for pin in ['Q','ET' if kind=='ton' else 'CV']:output(sub(outs,'variable',formalParameter=pin))
    sub(sub(project,'instances'),'configurations')
    if data['profile']=='analog_v1':
        for order,n in enumerate((n for n in ld if 'executionOrderId' in n.attrib),1):
            n.set('executionOrderId',str(order))
    ET.indent(project)
    return ET.tostring(project,encoding='unicode',xml_declaration=True)+'\n'

def emit_siemens(data):
    lines=['# Siemens LAD mapping — '+data['title'],'','Network instructions for manual implementation in TIA Portal, not an import file.',
           'Create BOOL tags from the variable table; select actual CPU I/Q addresses. Do not use Mitsubishi X/Y addresses directly.',
           'Use a separate instance for each TON/CTU; call every scan. Nonretentive initialization.','']
    for r in data['rungs']:
        a=r['action'];kind=a['kind'];lines.append('## '+r['id'])
        if kind=='coil':lines.append(f"Condition {expression(a['condition'])} → coil {a['mode']} {a['target']}.")
        elif kind=='ton':lines.append(f"TON instance {a['instance']}: IN={expression(a['input'])}; PT=T#{a['preset_ms']}ms. Read Q in a subsequent network.")
        elif kind=='ctu':lines.append(f"CTU instance {a['instance']}: CU={expression(a['count'])}; R={expression(a['reset'])}; PV={a['preset']}. Select INT; verify pin types for the CPU. If Siemens CV continues beyond PV, add CV<PV to CU to preserve the saturation contract. Reset takes priority; verify edge behavior after reset.")
        else:
            types={v['name']:v for v in data['variables']}
            lines.append(f"EN = {expression(a['condition'])}; {a.get('dst',a.get('out'))} := {st_numeric(a,types)}. Use CMP for comparisons, MOVE, ADD/SUB/MUL/DIV, LIMIT and type-specific CONVERT; use TRUNC for REAL-to-integer conversion. FALSE EN preserves the destination.")
    if data['profile']=='analog_v1':
        lines.append('Declare INT/DINT/REAL tags according to the variable table; map the analog module to the template raw range. NORM_X/SCALE_X is the standard S7-1200 approach: 2858fe1bb0a9, PDF pages 92, 268–269. Network instructions have not been built in TIA. Integer operations retain the low 16/32 bits; handle MIN/-1 separately to match the wrap contract.')
    return '\n\n'.join(lines)+'\n'

def export(data,out):
    validate(data);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    for name,body in [('program.st',emit_st(data)),('program.fx3u.il',emit_il(data)),('program.plcopen.xml',emit_xml(data)),('siemens_lad.md',emit_siemens(data))]:
        (out/name).write_text(body,encoding='utf-8')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('command',choices=['validate','export']);ap.add_argument('input',type=Path);ap.add_argument('--schema',type=Path);ap.add_argument('--out',type=Path)
    args=ap.parse_args();data=json.loads(args.input.read_text(encoding='utf-8'))
    if args.command=='validate':validate(data,args.schema);print('VALID')
    else:
        if args.out is None:ap.error('--out is required')
        export(data,args.out);print('EXPORTED')
