"""Validate Ladder-IR 1.0 and emit the documented core subset.

python tools/ladder_ir.py export path/program.ladder.json --out path
python tools/ladder_ir.py validate data.json --schema schema.json
Exports: CODESYS Standard ST, FX3U mnemonic IL, PLCopen LD XML, Siemens LAD notes.
Exports are not certified IDE imports or hardware-tested programs.
"""
from __future__ import annotations
import argparse, json, re
from pathlib import Path
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parent.parent
NS='http://www.plcopen.org/xml/tc6_0201'
ET.register_namespace('',NS)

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
    if data.get('profile')!='core_scan_v1': return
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
        if v['type']=='BOOL':
            if v['role'] not in {'input','output','internal'}: raise ValueError('BOOL role')
            allowed={'input':'X','output':'Y','internal':'M'}[v['role']]
            if prefix!=allowed: raise ValueError('BOOL address role mismatch')
        else:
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
        else:
            for child in expr['children']: check_expr(child,depth+1)
    for rung in data['rungs']:
        a=rung['action']; kind=a['kind']
        for field in ['condition','input','count','reset']:
            if field in a: check_expr(a[field])
        if kind=='coil':
            target=a['target']
            if target not in variables or variables[target]['type']!='BOOL' or variables[target]['role']=='input':
                raise ValueError('Invalid coil target')
            previous=writers.setdefault(target,[])
            if previous and ('normal' in previous or a['mode']=='normal'): raise ValueError('Duplicate normal/mixed coil writer')
            previous.append(a['mode'])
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
        out.append('    '+v['name']+' : '+v['type']+(' := FALSE' if v['type']=='BOOL' else '')+';')
    out.append('END_VAR')
    for rung in data['rungs']:
        a=rung['action']; kind=a['kind']
        if kind=='coil':
            cond=expression(a['condition']); target=a['target']
            out.append(f'{target} := {cond};' if a['mode']=='normal' else f"IF {cond} THEN {target} := {'TRUE' if a['mode']=='set' else 'FALSE'}; END_IF;")
        elif kind=='ton': out.append(f"{a['instance']}(IN := {expression(a['input'])}, PT := T#{a['preset_ms']}ms);")
        else: out.append(f"{a['instance']}(CU := {expression(a['count'])}, RESET := {expression(a['reset'])}, PV := WORD#{a['preset']});")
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
    for rn,rung in enumerate(data['rungs']):
        y=rn*350+80; rail,railid=node('leftPowerRail',0,y);output(rail,'rail')
        a=rung['action']; kind=a['kind']; feeds=[(railid,'rail')]
        if kind=='coil':
            ends,x=network(a['condition'],feeds,100,y)
            n,i=node('coil',x,y,storage={'normal':'none','set':'set','reset':'reset'}[a['mode']],executionOrderId=rn+1)
            connect(n,ends);output(n);sub(n,'variable').text=a['target']
            rr,_=node('rightPowerRail',x+100,y);connect(rr,[(i,None)])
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
    ET.indent(project)
    return ET.tostring(project,encoding='unicode',xml_declaration=True)+'\n'

def emit_siemens(data):
    lines=['# Siemens LAD mapping — '+data['title'],'','Đây là mô tả network để dựng trong TIA Portal, không phải file import.',
           'Tạo tag BOOL theo bảng biến; chọn địa chỉ I/Q thực tế của CPU. Không dùng trực tiếp địa chỉ X/Y của Mitsubishi.',
           'Mỗi TON/CTU dùng instance riêng; gọi mỗi scan. Khởi tạo không lưu.','']
    for r in data['rungs']:
        a=r['action'];kind=a['kind'];lines.append('## '+r['id'])
        if kind=='coil':lines.append(f"Điều kiện {expression(a['condition'])} → coil {a['mode']} {a['target']}.")
        elif kind=='ton':lines.append(f"TON instance {a['instance']}: IN={expression(a['input'])}; PT=T#{a['preset_ms']}ms. Đọc Q ở network sau.")
        else:lines.append(f"CTU instance {a['instance']}: CU={expression(a['count'])}; R={expression(a['reset'])}; PV={a['preset']}. Chọn kiểu INT; kiểm tra kiểu chân theo CPU. Nếu CV của Siemens tiếp tục vượt PV, thêm điều kiện CV<PV vào CU để giữ hợp đồng bão hoà. Reset ưu tiên; kiểm tra cạnh sau reset.")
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
