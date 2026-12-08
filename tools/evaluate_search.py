"""20 documented retrieval checks, citation integrity, and regression checks."""
import json, pathlib, sqlite3, sys, re, hashlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from plclib import ROOT
from search import search
from index_library import pages_from, split_page, strip_edges

root = pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else ROOT
cases = [
 ('TON timer','mitsubishi','FX5',['31932c6bc71b']),
 ('function blocks','mitsubishi','FX5',['51d7829ad405','31932c6bc71b','e5789bd6fc67']),
 ('inline ST','mitsubishi','FX5',['51d7829ad405']),
 ('MODBUS serial','mitsubishi','FX5',['59d55abddfe3']),
 ('PID control','mitsubishi','Q',['a8148e86d8db','382a11116044']),
 ('structured text','mitsubishi','Q',['009d28cc4b1d','70984a5793c2']),
 ('high speed counter','mitsubishi','FX3',['42ccf0ec3a21']),
 ('PID_Compact','siemens','S7',['8a53125452ab','2858fe1bb0a9']),
 ('optimized block access','siemens','S7',['fed04eaddbee','2858fe1bb0a9']),
 ('pulse output','siemens','SMART',['e01b21f7169d']),
 ('TIM timer','omron','CP1E',['a06e9257be1d']),
 ('high speed counter','omron','CP1H',['54e35e85ab3a']),
 ('pulse output','panasonic','FP0R',['cf83f16babc5']),
 ('EtherCAT motion','veichi','VC5',['55c9c3ae219d']),
 ('high speed input','inovance','H3U',['c4649808d19c']),
 ('Ethernet IP','codesys',None,['02edb5d0d5ae']),
 ('MC_MoveAbsolute','plcopen','Motion',['adac5d8d5f77','3233f08272ad','8683cfadfc3a','b43683a19b22']),
 ('SF_EmergencyStop','plcopen','Safety',['f011cd83dccc','1b771cfd7ec0']),
 ('read holding registers','modbus',None,['f80d0d7132fd']),
 ('RTU CRC','modbus',None,['85a91e278b26']),
]
db_path=root/'60_index/library.db'
results=[]
with sqlite3.connect(db_path) as db:
 assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
 assert db.execute('SELECT count(*) FROM documents').fetchone()[0]==514
 assert db.execute('SELECT count(*) FROM chunks').fetchone()[0]==db.execute('SELECT count(*) FROM chunks_fts').fetchone()[0]
 assert db.execute('SELECT count(*) FROM chunks c LEFT JOIN documents d USING(doc_id) WHERE d.doc_id IS NULL OR c.page_start<1 OR c.page_end>d.pages OR length(c.text)=0 OR length(c.text)>4500').fetchone()[0]==0
 for q,vendor,family,expected in cases:
  hits=search(db_path,q,vendor=vendor,family=family,limit=5)
  good=next((h for h in hits if h['doc_id'] in expected),None)
  cited=False
  if good:
   group=pathlib.PurePosixPath(good['source']).parts[1]
   original=dict(pages_from((root/'10_processed/text'/group/(good['doc_id']+'.md')).read_text(encoding='utf-8')))
   body=db.execute('SELECT text FROM chunks WHERE chunk_id=?',(good['chunk_id'],)).fetchone()[0]
   cited=all(line.strip() in original[good['page_start']] for line in body.splitlines() if line.strip())
  results.append({'query':q,'vendor':vendor,'family':family,'expected_doc_ids':expected,'passed':bool(good and cited),'citation_verified':cited,'hits':hits})
  print(('PASS' if good and cited else 'FAIL'),q,[(h['doc_id'],h['page_start']) for h in hits])
 # Literal query punctuation is harmless and malformed FTS is handled by the CLI.
 search(db_path,'\" ; DROP TABLE documents; --',limit=1)
 assert db.execute('SELECT count(*) FROM documents').fetchone()[0]==514
 assert search(db_path,'zzzzunfindablewordzzzz')==[]
 assert search(db_path,'timer',vendor='nonexistent')==[]
 assert search(db_path,'')==[]
 for hit in search(db_path,'timer',vendor='mitsubishi',family='FX5',priority='A',limit=10):
  assert hit['vendor']=='mitsubishi' and 'FX5' in hit['family'] and hit['priority']=='A'
 # Code/table content must survive even if repeated at page edges.
 sample=[(n,'| Timer | value |\n\nTON(x);\n\n'+str(n)) for n in range(1,11)]
 clean,_=strip_edges(sample)
 assert all('| Timer | value |' in t and 'TON(x);' in t for _,t in clean)
 assert all(len(t)<=4500 for _,t in split_page('x'*15000,''))
out={'checks':len(cases),'passed':sum(r['passed'] for r in results),'results':results}
(root/'tracking/search_eval.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('TOTAL',out['passed'],'/',out['checks'])
if out['passed'] != out['checks']: sys.exit(1)
