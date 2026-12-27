"""Finite check. A recorded decision is a settled equivalence class."""
from itertools import product
from collections import Counter
import json
import paired87 as pairs
if not __debug__:raise SystemExit('disable -O')
out={}
# Each assignment has a fixed equivalence class. Exhaust both completions of the unresolved support bit.
plan=[dict(id=str(j),family='f',block='b',actor='r'+str(j),link=j//2,noise=j%2,arm='compact',key=str(j//2))for j in range(4)]
obs=[dict(id=r['id'],decision=r['key'],supported=True)for r in plan]
def score(d,s):
    return pairs.paired_score(plan,obs[:-1]+[dict(obs[-1],decision=d,supported=s)])['compact']['bounds']
rows={label:score(d,s) for label,d,s in [('missing',None,None),('correct_pending','1',None),('wrong_pending','0',None),('wrong_yes','0',True),('wrong_no','0',False)]}
assert rows['wrong_yes']==rows['wrong_no']
assert rows['wrong_pending']==rows['wrong_no']==rows['wrong_yes']
assert rows['wrong_pending']['success']==['3/4','3/4'] and rows['wrong_yes']['joint']==['0','0']
assert rows['correct_pending']==rows['missing'] and rows['missing']['joint']==['0','1']
out['support']=rows
# Exact feasible upper bound: a wrong known decision cannot become correct through supporting material.
st=[('absent',None)]+list(product(('correct','wrong'),(True,False,None)))
diff=Counter()
for states in product(st,repeat=4):
 observations=[]
 possible=[];certain=[]
 for j,(d,y) in enumerate(states):
  ans=None if d=='absent' else (plan[j]['key'] if d=='correct' else 'w')
  observations.append(dict(id=plan[j]['id'],decision=ans,supported=y))
  possible.append(d!='wrong' and y!=False)
  certain.append(d=='correct' and y==True)
 test=pairs.paired_score(plan,observations)['compact']['bounds']
 from fractions import Fraction
 for typ,groups in dict(success=[(j,)for j in range(4)],joint=[(0,1,2,3)],change=[(0,2),(1,3)],stable=[(0,1),(2,3)]).items():
  def feasible(arr):
   return Fraction(sum(all(arr[j]for j in group)for group in groups),len(groups))
  lo,hi=map(Fraction,test[typ])
  assert feasible(certain)==lo and hi>=feasible(possible)
  diff[typ]+=int(hi>feasible(possible))
out['enumerated']=dict(combinations=len(st)**4,upper_looser=dict(diff),wrong_lower=0)
assert not any(diff.values())
assert pairs.paired_score(plan,obs[:-1]+[dict(id='3',decision='0',supported=None)])['compact']['counts']['unresolved']==1
print(json.dumps(out,sort_keys=True,indent=2))
