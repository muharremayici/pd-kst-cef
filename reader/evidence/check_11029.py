"""Offline check of the reader selection. Python 3.12. Uses no private inputs."""
import csv, hashlib, json, zipfile, subprocess, sys, tempfile, re, runpy
from collections import Counter,defaultdict
from pathlib import Path
from itertools import product
if not __debug__:raise SystemExit('Run without -O')
base=Path(__file__).resolve().parents[1]
ev=base/'evidence'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def get(n):return json.loads((ev/n).read_text(encoding='utf-8'))
def inventory():
 root=base/'SHA256SUMS.txt'; rows=root.read_text().splitlines(); expected={r[66:]:r[:64] for r in rows}
 files={p.relative_to(base).as_posix() for p in base.rglob('*') if p.is_file() and p!=root and '__pycache__' not in p.parts}
 assert len(expected)==len(rows) and set(expected)==files
 for path,signature in expected.items():assert sha(base/path)==signature,path
 print(len(rows),'verified reader entries')
 from io import BytesIO
 prev=base/'history'/'PD-KST_CEF_v1_10_28_Okur.zip'
 assert sha(prev)=='b9c26e1e2354d633acf0d5f0caf6c83be8b7f96a2402a1cabdab4caa83cde118'
 raw=prev.read_bytes()
 for edition,number in [(28,67),(27,67),(26,67),(25,35),(24,595)]:
  with zipfile.ZipFile(BytesIO(raw)) as z:
   root='pd-kst-cef/'
   m=z.read(root+'SHA256SUMS.txt').decode().splitlines()
   assert z.testzip() is None and len(m)==number
   assert {f for f in z.namelist() if not f.endswith('/')}=={root+'SHA256SUMS.txt'}|{root+r[66:]for r in m}
   for r in m:assert hashlib.sha256(z.read(root+r[66:])).hexdigest()==r[:64]
   if edition in (28,27,26):
    for folder in ('figures','evidence/sources'):
     for p in (base/folder).rglob('*'):
      if p==base/'figures'/'README.md':continue
      if p.is_file():assert p.read_bytes()==z.read(root+p.relative_to(base).as_posix())
    for name in z.namelist():
     if name.startswith(root+'evidence/')and name.endswith(('.csv','.json','.py'))and not name.endswith('check_110'+str(edition)+'.py'):
      assert (base/name[len(root):]).read_bytes()==z.read(name),name
   if edition==25:
    assert get('paired87.json')==json.loads(z.read(root+'evidence/paired86.json'))
   if edition==24:
    for f in ['positions-1109.csv','ranks.csv','role-mapping.csv']:
     assert (ev/f).read_bytes()==z.read(root+'evidence/'+f)
   else:raw=z.read(root+'history/PD-KST_CEF_v1_10_'+str(edition-1)+'_Okur.zip')
 print('67 + 67 + 67 + 35 + 595 archived entries verified. Original inputs, artificial results and illustrations retained.')
def run(n,*args):
 return json.loads(subprocess.check_output([sys.executable,'-B',ev/n,*args]))
inventory()
for k in ['bounds87','comparison87']:assert run(k+'.py')==get(k+'.json')
assert get('bounds87.json')['enumerated']==dict(combinations=2401,upper_looser=dict(success=0,change=0,stable=0,joint=0),wrong_lower=0)
d=get('CORPUS_ACCOUNTING.json')
rs=[r for r in d['records'] if r['in_s9']]
assert len(rs)==65 and [r['id'] for r in d['records'] if not r['in_s9']]==['DR-031']
edges={v:k.split('→') for k,v in d['edge_key'].items()}
assert Counter(sum(a in r['roles'] for a in edges[e]) for r in rs for e in r['edges'])=={2:159,1:209,0:22}
h=get('REPORT_RATINGS_v1_0.json')['reports'];labels=defaultdict(list)
for r in h:
 if r['synthesis_label']:labels[r['synthesis_label']].append(r['reported_class']==r['synthesis_class'])
assert (len(h),len(set(r['report_title']for r in h)),len(labels),sum(map(all,labels.values())))==(23,21,18,16)
assert run('logic.py',ev)==get('logic.json')
assert run('measure_11023.py')==get('measure-11023.json')
assert run('reach_11023.py')==get('reach-11023.json')
q=run('retrieval.py',ev)
assert q==get('retrieval.json') and q['difference_hits']=={'-1':1,'0':2,'1':12,'2':3}
assert q['strong']['3']==31 and q['including_partial']['3']==651
assert q['difference_total_range']==[-17,-8]
with tempfile.TemporaryDirectory()as tmp:
 run('paired87.py',tmp)
 scores=json.loads((Path(tmp)/'paired87.json').read_text())
 assert scores==get('paired87.json')
f=runpy.run_path(str(ev/'paired87.py'))
packets=[f['packet'](i)for i in product((0,1),repeat=7)]
assert len({json.dumps(x,sort_keys=True) for x in packets})==64
assert len({json.dumps({k:v for k,v in x.items()if k!='colour'},sort_keys=True) for x in packets})==32
for x in packets:assert f['compact'](x)==f['enumerate_key'](x)
read=(ev/'reading-11029.md').read_text(encoding='utf-8')
for name,v in scores['projections'].items():
 z=[v['counts'][key+'_confirmed'] for key in ('success','change','stable','joint')]+[v['double_confirmed']]
 assert '| '+name+' | '+' | '.join(map(str,z))+' |' in read
assert get('logic.json')['total_local_broken']==[135,103,8]
for k,expected in [('one_repair',(96,0)),('compact',(128,32)),('join',(128,32))]:
 u=scores['projections'][k]
 assert (u['counts']['success_confirmed'],u['double_confirmed'])==expected
# Appendix D. Recreate each paired decision and compare it with a second
# enumeration based on the possible sources of P and Q.
assert run('identity_11029.py') == get('identity-11029.json')
rendered=subprocess.check_output([sys.executable,'-B',ev/'identity_11029.py','--csv'],text=True,encoding='utf-8')
assert rendered==(ev/'identity-11029.csv').read_text(encoding='utf-8')
rows=list(csv.DictReader(rendered.splitlines()))
bykey={(r['X'],r['R'],r['U']):r for r in rows}
assert len(rows)==len(bykey)==135
transitions=Counter()
lost0=set()
lost1=set()
for x,m,u in product(range(1,4),range(1,16),range(1,4)):
    key=(['','a','b','ab'][x], ' '.join(v for i,v in enumerate(['aP','aQ','bP','bQ']) if m & (1<<i)), ['','P','Q','PQ'][u])
    row=bykey[key]
    p=(m&1)+((m&4)>>1)
    q=((m&2)>>1)+((m&8)>>2)
    left=bool(x&(p|q))
    def pair(a,b):
        src=(a if u&1 else 0)|(b if u&2 else 0)
        return int(left and bool(src)),int(bool(x&src))
    basepair=pair(p,q)
    swap=pair(q,p)
    used=bool((u&1 and p) or (u&2 and q))
    results=dict(separate=basepair, rename_consistently=basepair, one_clause_id=(int(left),)*2,
                 one_finding_id=(int(used),)*2, one_id_per_side=(1,1), swap_later_labels_without_map=swap)
    for name,expected in results.items():
        assert (int(row[name+'_local']),int(row[name+'_path']))==expected
    transitions[basepair[1],swap[1]]+=1
    if basepair==(1,0):lost0.add(key)
    if swap==(1,0):lost1.add(key)
assert transitions=={(0,0):18,(0,1):22,(1,0):22,(1,1):73}
assert len(lost0)==len(lost1)==8 and lost0.isdisjoint(lost1)
assert sum(int(r['one_clause_id_path']) for r in rows)==117
for s in get('identity-11029.json')['scenarios'].values():
    assert '| '+' | '.join(str(s[k]) for k in ('local_pass','path','added','lost'))+' |' in read
print('All 135 original rows checked under six label conventions. One-sided swap changes 44 decisions.')
print('Internal controls reproduced. No trial or release permission.')
