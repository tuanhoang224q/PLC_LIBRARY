"""Validate structured instruction records against schemas and registered sources.

python tools/validate_knowledge.py --group iec_61131_3_1996
No record is promoted to target_tested by this check.
"""
import argparse,csv,hashlib,json,pathlib,re,sys
from jsonschema import Draft202012Validator
ROOT=pathlib.Path(__file__).resolve().parent.parent

def validate(root,group,library=None):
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
   ending=r'(?![\w<>=])' if mnemonic[-1] in '<>=' else r'\b'
   pattern=r'\b'+re.escape(mnemonic)+ending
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
 (root/'tracking').mkdir(exist_ok=True)
 (root/'tracking'/('knowledge_validation_'+group+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps({'records':len(checked),'schema_and_provenance':'PASS'}))
 return report

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--group',required=True);ap.add_argument('--root',type=pathlib.Path,default=ROOT);ap.add_argument('--library-root',type=pathlib.Path);args=ap.parse_args()
 if not re.fullmatch(r'[A-Za-z0-9_-]+',args.group):ap.error('Invalid group name')
 validate(args.root,args.group,args.library_root)
