"""Published tables only. Recount derived rows without reconstructing the private ranking inputs."""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
import csv, json
a=Path(__file__).resolve().parents[1]
if not __debug__:raise SystemExit('disable -O')
out={}
def allsets(seq):
 return [set(s) for j in range(1,len(seq)+1)for s in combinations(seq,j)]
def counts(nf,nc):
 F=list(range(nf)); C=list(range(nc))
 z=Counter()
 for x,m,y in product(allsets(F),allsets(list(product(F,C))),allsets(C)):
  z['all']+=1
  if any(f in x for f,c in m) and any(c in y for f,c in m):
   z['pass']+=1
   if not m.intersection(product(x,y)):z['broken']+=1
 return [z[k] for k in ('all','pass','broken')]
out['logic']={str((i,j)):counts(i,j) for i,j in [(2,1),(1,2),(2,2)]}
assert counts(2,2)==[135,103,8]
def csvrows(p):
 with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
ranks=csvrows(a/'evidence/ranks.csv')
out['depth']={}
for tier,idx in product(('base','weighted'),('CEF15','PKAF4','text')):
 d=[max(int(r[tier+'_'+v+'_'+idx])for v in 'ab') for r in ranks]
 out['depth'][tier+'_'+idx]=[sum(d),sum(x<=4 for x in d),sum(x<=6 for x in d),sum(min(6,x)for x in d)]
assert out['depth']['weighted_PKAF4']==[154,23,31,144]
rr=csvrows(a/'evidence/role-mapping.csv'); cols=list(rr[0])[1:]
out['triples']={}
for ok in (['S'],['S','P','PS'],['S','P','PS','WP']):
 win=[g for g in combinations(rr,3)if all(any(r[k] in ok for r in g)for k in cols)]
 out['triples'][' '.join(ok)]=len(win)
# Do the conditional retrieval rankings and coverage substantially change? Recount published rows.
out['eligibility_for_coverage']={'strong_learning':[r['ad']for r in rr if r['Learning']=='S'],
   'P_or_higher_singles':[r['ad']for r in rr if all(r[k] in ('S','P','PS')for k in cols)]}
assert len(out['eligibility_for_coverage']['P_or_higher_singles'])==6
rows=csvrows(a/'evidence/positions-1109.csv')
assert [(r['case'],r['question']) for r in rows]==[(r['case'],r['question'])for r in ranks]
out['base_position_checks']={}
for key in ('exact_base','plus1_base','position','role_neighbor_base'):
 ok=[int(r[key])for r in rows]
 out['base_position_checks'][key]=[sum(ok),sum(min(ok[i:i+2])for i in range(0,36,2))]
# Check the printed counts without importing the local scorers. The middle mapping flips both fault bits.
frames=Counter();fam={};total=0
for f,r,m,h,k,d,layout in product((0,1),repeat=7):
 target=(f+r+m)%2
 cell=(target!=h,target!=k)
 frames[str(sum(cell))]+=1
 fam.setdefault((f,r,h,k),set()).add(sum(cell))
 total+=1
out['table1']={'variants':total,'by_number_of_faults':dict(frames),
               'family_fault_counts':dict(Counter(str(sorted(v)) for v in fam.values()))}
assert total==128 and frames=={'0':32,'1':64,'2':32}
assert out["table1"]["family_fault_counts"]=={"[0, 2]":8,"[1]":8}
assert out["depth"]["weighted_CEF15"]==[142,24,30,133]
assert out["depth"]["base_CEF15"]==[139,25,32,133] and out["depth"]["base_PKAF4"]==[152,24,30,143]
assert out["triples"]=={'S':31,'S P PS':651,'S P PS WP':732}
assert out["base_position_checks"]["position"]==[26,12]
assert out["base_position_checks"]["role_neighbor_base"]==[32,14]
assert out['eligibility_for_coverage']['strong_learning']==['Double-Loop Learning']
assert all('Double-Loop Learning' in [r['ad'] for r in g] for g in combinations(rr,3)if all(any(r[k]=='S' for r in g)for k in cols))
print(json.dumps(out,sort_keys=True,indent=2))
