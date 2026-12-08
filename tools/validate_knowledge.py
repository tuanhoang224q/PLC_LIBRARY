"""Validate structured instruction records against schemas and registered sources.

python tools/validate_knowledge.py --group iec_61131_3_1996
No record is promoted to target_tested by this check.
"""
import argparse,csv,hashlib,json,pathlib,re,sys
from jsonschema import Draft202012Validator
ROOT=pathlib.Path(__file__).resolve().parent.parent

def validate_error_codes(root, group, library=None):
 library = library or root
 schema_path = library / '20_structured/schemas/error_code.schema.json'
 schema = json.loads(schema_path.read_text(encoding='utf-8'))
 Draft202012Validator.check_schema(schema)
 validator = Draft202012Validator(schema)
 with (library / 'tracking/registry.csv').open(encoding='utf-8-sig', newline='') as stream:
  registry = {row['doc_id']: row for row in csv.DictReader(stream)}
 files = sorted((root / '20_structured/error_codes' / group).rglob('*.json'))
 if not files:
  raise ValueError('No error code records')
 ids = set()
 pages = {}
 for path in files:
  record = json.loads(path.read_text(encoding='utf-8'))
  validator.validate(record)
  record_id = record['id']
  if record_id in ids or path.stem != record_id:
   raise ValueError(f'{path}: duplicate id or id differs from filename')
  ids.add(record_id)
  code = re.sub(r'[\s_]+', '', record['code']).casefold()
  found = False
  for source in record['sources']:
   doc_id = source['doc_id']
   row = registry.get(doc_id)
   if row is None or row['status'] in {'DUP', 'SKIP', 'OLD_REV'}:
    raise ValueError(f'{record_id}: invalid source {doc_id}')
   start, end = source['page_start'], source['page_end']
   if not 1 <= start <= end <= int(row['pages']):
    raise ValueError(f'{record_id}: invalid page range for {doc_id}')
   if doc_id not in pages:
    source_path = library / '10_processed/text' / row['group'] / f'{doc_id}.md'
    parts = re.split(r'<!-- page: (\d+) -->', source_path.read_text(encoding='utf-8'))
    pages[doc_id] = {int(n): re.sub(r'[\s_]+', '', content).casefold()
                     for n, content in zip(parts[1::2], parts[2::2])}
   found |= bool(code) and any(code in pages[doc_id].get(n, '') for n in range(start, end + 1))
  if not found:
   raise ValueError(f"{record_id}: code {record['code']} absent from cited pages")
 report = {'records': len(ids), 'schema_and_provenance': 'PASS'}
 print(json.dumps(report))
 return report


def validate(root,group,library=None, *, write_report=True):
 library=library or root
 schema=json.loads((library/'20_structured/schemas/instruction.schema.json').read_text(encoding='utf-8'))
 Draft202012Validator.check_schema(schema);validator=Draft202012Validator(schema)
 registry={r['doc_id']:r for r in csv.DictReader((library/'tracking/registry.csv').open(encoding='utf-8-sig'))}
 ids=set();keys=set();checked=[];hashes={};pages={}
 files=sorted((root/'20_structured/instructions'/group).glob('*.json'))
 if not files:raise ValueError('No instruction records')
 for f in files:
  r=json.loads(f.read_text(encoding='utf-8'));validator.validate(r)
  assert r['id'] not in ids and f.stem==r['id'];ids.add(r['id'])
  signature=tuple((p['direction'],tuple(sorted(p['data_types']))) for p in r['operands'])
  key=(r['vendor'],r['family'],r['mnemonic'].casefold(),signature)
  assert key not in keys, f"Duplicate signature: {r['id']}"
  keys.add(key)
  assert len({p['name'] for p in r['operands']})==len(r['operands'])
  required_examples={'ST','LD'} & set(r['languages'])
  assert required_examples <= {e['language'] for e in r['examples']}
  assert r['verification']['status']=='source_checked'
  source_contains_name=False
  for s in r['sources']:
   assert s['doc_id'] in registry
   row=registry[s['doc_id']];assert 1<=s['page_start']<=s['page_end']<=int(row['pages'])
   if s['doc_id'] not in hashes:
    actual=hashlib.file_digest((library/row['path']).open('rb'),'sha256').hexdigest()
    assert actual==row['sha256'];hashes[s['doc_id']]=actual
    text=(library/'10_processed/text'/row['group']/(row['doc_id']+'.md')).read_text(encoding='utf-8')
    parts=re.split(r'<!-- page: (\d+) -->',text)
    pages[s['doc_id']]={int(parts[i]):parts[i+1] for i in range(1,len(parts),2)}
   cited='\n'.join(pages[s['doc_id']][p] for p in range(s['page_start'],s['page_end']+1))
   mnemonic=r['mnemonic']
   # End a symbolic comparison at the whole operator, e.g. LD> excludes LD>=.
   # A mnemonic ending in another symbol (ST/, OR↑) has no word boundary after it either.
   ending=r'(?![\w<>=])' if mnemonic[-1] in '<>=' else (r'\b' if (mnemonic[-1].isalnum() or mnemonic[-1]=='_') else r'(?!\w)')
   # A symbolic mnemonic (==, <>, >=) has no word boundary before it; require no adjacent operator instead.
   leading=r'\b' if (mnemonic[0].isalnum() or mnemonic[0]=='_') else r'(?<![<>=])'
   pattern=leading+re.escape(mnemonic)+ending
   # Comparison contacts: manuals write "LD =S" or the combined heading "LD/AND/OR =SL" (Omron W483).
   cmp=re.fullmatch(r'([A-Za-z]+)\s*([<>=]+[A-Za-z]*)',mnemonic)
   if cmp:
    head,op=cmp.groups(); op_pat=re.escape(op)+(r'\b' if op[-1].isalnum() else r'(?![<>=])')
    pattern=r'(?:\b'+re.escape(head)+r'|\bLD/AND/OR|\bLD,\s*AND,(?:<br>|\s)*OR\+)\s*'+op_pat
    # W483 headings list only the operator family ("=DT, <>DT, ..."); accept the bare operator
    # when its letter suffix is distinctive (DT, SL), never for a bare "=" or "<".
    if len(re.sub(r'[<>=]','',op))>=2:
     pattern='(?:'+pattern+r'|(?<![<>=\w])'+op_pat+')'
   found=bool(re.search(pattern,cited,re.IGNORECASE))
   if not found and row['path'].lower().endswith('.pdf'):
    # Extracted Markdown can omit individual table rows. Check the original PDF text layer.
    import pymupdf
    with pymupdf.open(library/row['path']) as pdf:
     found=any(re.search(pattern,pdf[i].get_text(),re.IGNORECASE)
               for i in range(s['page_start']-1,s['page_end']))
   source_contains_name|=found
  assert source_contains_name,r['mnemonic']
  checked.append({'id':r['id'],'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'schema_valid':True,'provenance_valid':True})
 report={'group':group,'records':len(checked),'unique_ids':len(ids),'source_sha256':hashes,'checks':checked,
         'limits':['Schema/provenance validation is not a compiler or hardware test.','Mnemonic occurrence supports location only; semantics reviewed separately.']}
 if write_report:
  (root/'tracking').mkdir(exist_ok=True)
  (root/'tracking'/('knowledge_validation_'+group+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps({'records':len(checked),'schema_and_provenance':'PASS'}))
 return report

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--group',required=True);ap.add_argument('--root',type=pathlib.Path,default=ROOT);ap.add_argument('--library-root',type=pathlib.Path)
 ap.add_argument('--kind', choices=('instruction', 'error_code'), default='instruction')
 ap.add_argument('--no-report', action='store_true', help='Do not write the instruction validation report')
 args=ap.parse_args()
 if not re.fullmatch(r'[A-Za-z0-9_-]+',args.group):ap.error('Invalid group name')
 if args.kind == 'error_code':
  validate_error_codes(args.root,args.group,args.library_root)
 else:
  validate(args.root,args.group,args.library_root,write_report=not args.no_report)
