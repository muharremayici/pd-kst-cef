"""Recount the finite two-finding example independently with binary masks.
Focal findings and used clauses are nonempty subsets of two items each.
Each matrix is a nonempty subset of the four possible edges.
"""
import json,sys,itertools
from pathlib import Path
assert __debug__
def edges(mask):
    return [(i//2,i%2) for i in range(4) if (mask>>i)&1]
def labels(mask):
    return [i for i in range(2) if (mask>>i)&1]
total=local=0
broken=[]
for s,m,t in itertools.product(range(1,4),range(1,16),range(1,4)):
    total+=1
    F=labels(s);C=labels(t); E=edges(m)
    U=sum(1<<j for j,(f,c) in enumerate(E) if f in F)
    V=sum(1<<j for j,(f,c) in enumerate(E) if c in C)
    if U and V:
        local+=1
        if not (U & V):broken.append(dict(source=F,relation=E,used=C))
out=[total,local,len(broken)]
expected=json.loads((Path(sys.argv[1])/'measure-11023.json').read_text())['joint_paths']
assert out==expected==[135,103,8]
print(json.dumps(dict(total_local_broken=out,broken_patterns=broken),indent=2))
