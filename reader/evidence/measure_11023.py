"""Finite counterexamples. These exercise a measurement convention without simulating a method's quality."""
from itertools import product,combinations
from fractions import Fraction as F
import json
def controls():
    worlds=[]
    for bad in 'BD':
        slots=[(arm,s,int(s!='11' and (arm!='B' or s!='10')),int(s=='11' and arm==bad))
               for arm,s,j in product('BD',('00','01','10','11'),range(6))]
        def gap(index,include):
            def rate(arm):
                x=[row[index]for row in slots if row[0]==arm and include(row[1])]
                return F(sum(x),len(x))
            return float(rate('D')-rate('B'))
        worlds.append(dict(mean=gap(2,lambda s:True),double=gap(2,lambda s:s=='11'),harm=gap(3,lambda s:s!='00')))
    assert [r['mean'] for r in worlds]==[.25,.25] and [r['harm'] for r in worlds]==[-1/3,1/3]
    assert all(r['double']==0 for r in worlds)
    independent=[]
    for b,d in [([7,6],[10,7]),([9,4],[9,8])]:
        gaps={str(i)+str(j):d[i]*d[j]-b[i]*b[j]for i,j in product(range(2),repeat=2)}
        independent.append(dict(points=gaps,mean=sum(gaps.values())/4,interaction=gaps['11']+gaps['00']-gaps['01']-gaps['10']))
    assert [x['interaction'] for x in independent]==[8,-24]
    def nonempty(items):
        return [set(x)for n in range(1,len(items)+1)for x in combinations(items,n)]
    sets=nonempty(range(2));matrices=nonempty(list(product(range(2),repeat=2)))
    total=local=broken=0
    for start,links,used in product(sets,matrices,sets):
        total+=1
        if any(f in start for f,c in links)and any(c in used for f,c in links):
            local+=1;broken+=int(not any(f in start and c in used for f,c in links))
    assert (total,local,broken)==(135,103,8)
    return dict(synthetic=True,performance_inferred=False,joint_paths=[total,local,broken],worlds=worlds,independent=independent)
if __name__=='__main__':print(json.dumps(controls(),sort_keys=True,indent=2))
