"""Finite engineering exercise. Compare four local implementations on the same nine facts.
All task facts and the study 74 results were known. No human performance or timing data.
"""
from itertools import product,combinations
from functools import lru_cache
from collections import Counter
import json,sys,csv
from pathlib import Path
KEYS='F V R G H A0 M0 A1 M1'.split()
FILES=list(map(''.join,product('01',repeat=9)))
def target(x):
    return int(x[0]!=x[1])
def oracle(x):
    k=target(x);p=5+2*k
    return (k,int(x[2]!=str(k)),int(x[3]=='0'),int(x[4]=='0'),int(x[p:p+2]=='00'))
def cell(y):
    return str(y[1])+str(int(any(y[2:])))
def solve_a(r):
    # A two-way requirements matrix, including verification and handover columns.
    row={('0','0'):'0',('1','1'):'0',('0','1'):'1',('1','0'):'1'}.get((r['F'],r['V']))
    gap=lambda q:None if q=='?' else int(q=='0')
    tests=[] if row is None else [r['A'+row],r['M'+row]]
    passed=0 if '1' in tests else (1 if tests==['0','0'] else None)
    return (int(row) if row is not None else None,None if row is None or r['R']=='?' else int(row!=r['R']),gap(r['G']),gap(r['H']),passed)
def specialists(r):
    # Shared versions for B and D. All clauses remain indexed until the target is established.
    tracing={(f,v):str((int(f)+int(v))%2)for f,v in product('01',repeat=2)}
    link=tracing.get((r['F'],r['V']))
    correction={t:(None if r['R']=='?' else int(t!=r['R']))for t in '01'}
    handover=[{'1':0,'0':1,'?':None}[r[j]]for j in ['G','H']]
    tests={}
    for t in '01':
        auto,manual=r['A'+t],r['M'+t]
        tests[t]=0 if '1' in (auto,manual) else 1 if auto==manual=='0' else None
    return link,correction,handover,tests
def solve_b(r):
    k,repair,prereq,tests=specialists(r)
    return (int(k) if k is not None else None,repair.get(k),*prereq,tests.get(k))
def solve_c(r):
    # Only the instantiated links in this task, with no specialist outputs.
    # Trace the feedback to its local reading and the stored revision back to its source.
    interpretations={f^v for f in possibilities(r['F']) for v in possibilities(r['V'])}
    previous=possibilities(r['R'])
    fixes={int(k!=old)for k in interpretations for old in previous}
    missing_path={int(not (a or m)) for k in interpretations for a in possibilities(r['A'+str(k)])for m in possibilities(r['M'+str(k)])}
    return tuple(unique(q)for q in (interpretations,fixes,{1-j for j in possibilities(r['G'])},{1-j for j in possibilities(r['H'])},missing_path))
def possibilities(v):
    return (0,1) if v=='?' else (int(v),)
def unique(v):
    return next(iter(v)) if len(v)==1 else None
def solve_d(r):
    # Same modules as B. Bind the change and its capability checks to a common revision key.
    k,repair,prereq,tests=specialists(r)
    learning={('rev',j):(repair[j],prereq[0]) for j in '01'}
    capability={('rev',j):(tests[j],prereq[1]) for j in '01'}
    joins=[(*learning[s],*capability[s])for s in learning if s in capability and (k is None or s[1]==k)]
    fix,retain,path,team=[unique(set(t))for t in zip(*joins)]
    return (int(k) if k is not None else None,fix,retain,team,path)
RULES=dict(A=solve_a,B=solve_b,C=solve_c,D=solve_d)
# Preset priorities. All may branch to relevant checks. Identical limit and early stop.
ROUTES={'A':[2,1,0,3,4],'B':[0,1,2,4,3],'C':[0,4,1,3,2],'D':[0,1,2,4,3]}
@lru_cache(None)
def warranted(view):
    full=[oracle(''.join(p))for p in product(*['01' if c=='?'else c for c in view])]
    return tuple(unique(set(k))for k in zip(*full))
def walk(x,arm,cap,order=None):
    seen=['?']*9;visits=[];policy=ROUTES[arm] if order is None else order
    while True:
        result=RULES[arm](dict(zip(KEYS,seen)))
        check=warranted(''.join(seen))
        assert all(j is None or j==check[k] for k,j in enumerate(result)),(arm,seen,result,check)
        if None not in result or len(visits)==cap:break
        remaining=[i for i in policy if i not in visits]
        if not remaining and order is None and result[0] is not None:
            start=5+2*result[0];remaining=[i for i in (start,start+1) if i not in visits]
        if not remaining:break
        i=remaining[0];visits.append(i);seen[i]=x[i]
    return int(None not in result),''.join(map(str,visits)),''.join('?' if j is None else str(j)for j in result)
def compute(trace=None):
    one_missing=sorted({x[:j]+'?'+x[j+1:] for x in FILES for j in range(9)})
    report=dict(participants=0,external_cases=0,authorization=False,assumption='all nine binary facts, task-specific tools only',
       files=len(FILES),one_missing=len(one_missing),cells=dict(Counter(cell(oracle(x))for x in FILES)),
       full={},partial={},by_cell6={},fixed={},paired_counts={})
    possible=sum(None not in warranted(x)for x in one_missing)
    report['possible_partial']=possible
    for arm in RULES:
        for code,files in [('full',FILES),('partial',one_missing)]:
            row=report[code][arm]={}
            for cap in (5,6,7,9):
                visits=[walk(x,arm,cap) for x in files]
                row[str(cap)]=dict(completed=sum(z[0]for z in visits),requests=sum(len(z[1])for z in visits))
                if cap==9:assert row['9']['completed']==(len(files) if code=='full' else possible)
                if cap==6 and code=='full':
                    done=Counter()
                    for x,(ok,path,answer) in zip(files,visits):
                        done[cell(oracle(x))]+=ok
                        if trace:trace.writerow([x,cell(oracle(x)),arm,path,answer,ok])
                    report['by_cell6'][arm]=dict(done)
    for a,b in combinations(RULES,2):
        report['paired_counts'][a+b]=dict(Counter(str(walk(x,a,6)[0])+str(walk(x,b,6)[0]) for x in FILES))
    for k in [6,7]:
        policies=list(combinations(range(9),k))
        # Static set coverage from the same completions. No reader gets the answer key.
        scores=[sum(None not in warranted(''.join(v if i in p else '?'for i,v in enumerate(x)))for x in FILES) for p in policies]
        mx=max(scores)
        p=policies[scores.index(mx)]
        for a in RULES:assert sum(walk(x,a,k,p)[0]for x in FILES)==mx
        report['fixed'][str(k)]=dict(sets=len(scores),best=mx,number_best=scores.count(mx),example=[KEYS[i]for i in p])
    # Cross the same access strategies with all implementations. No role grants an extra fact.
    report['direction']={}
    for arm in RULES:
        routes={'forward':([0,1,2,3,4],False),'backtrace':([2,1,0,3,4],False),
                'two_starts':([0,4,1,3,2],False),'reverse_fixed':(list(reversed(range(9))),True)}
        for name,(indices,static) in routes.items():
            previous=ROUTES[arm];ROUTES[arm]=indices
            row={str(cap):sum(walk(x,arm,cap,indices if static else None)[0]for x in FILES) for cap in (5,6,7,9)}
            ROUTES[arm]=previous
            report['direction'].setdefault(name,{})[arm]=row
    # Sensitivity to leaving out the target join (a faulty policy available to any arm).
    wrong=Counter()
    for x in FILES:
        y=oracle(x);start=5+2*int(x[2]);test=x[start:start+2]=='00'
        wrong['wrong_path_status']+=int(test!=y[4])
        wrong['false_go']+=int(any(y[2:]) and not any((y[2],y[3],test)))
        wrong['false_stop']+=int(not any(y[2:]) and test)
    report['omitted_join']=dict(wrong)
    report['extension79']=exercise79()
    return report
def exercise79():
    # Pre-specified extra evidence after the target remains unresolved.
    pool=sorted({x[:i]+'?'+x[i+1:] for x in FILES for i in [0,1]})
    assert len(pool)==512
    partial={}
    for n in range(5,10):
        hits=[0]*5
        route=[0,1,2,3,4,5,7,6,8]
        for x in pool:
            seen=''.join(v if i in route[:n]else '?'for i,v in enumerate(x))
            paths=[seen[5:7],seen[7:9]]
            tiny=0 if all('1'in a for a in paths)else 1 if paths==['00','00']else None
            assert warranted(seen)[4]==tiny
            for i,k in enumerate(RULES):
                done,trace,y=walk(x,k,n,route)
                assert not done and y[0]=='?'
                hits[i]+=int(y[-1]!='?')
            hits[4]+=int(tiny is not None)
        partial[str(n)]=hits
    cases={};mirror=[]
    for spec in ['10','01']:
        roots=[x for x in FILES if cell(oracle(x))=='00'and x[5+2*target(x):7+2*target(x)]==spec]
        counts=[0,0]
        for x in roots:
            p=5+2*target(x)
            for record_gap,path_gap in product([0,1],repeat=2):
                r=list(x)
                if record_gap:r[2]=str(1-int(r[2]))
                if path_gap:r[p:p+2]=list('00')
                for i in range(2):
                    for prefix in ([0,1,2,3,4],[0,4,1,3,2]):
                        counts[i]+=walk(''.join(r),'B',6,prefix+[p+i])[0]
        cases[spec]=counts
    assert cases=={'10':[64,0],'01':[0,64]}
    for i in range(2):mirror.append(sum(a[i]-a[1-i]for a in cases.values()))
    return dict(partial=partial,order_per_panel=cases,mirror=mirror,readers=0)
if __name__=='__main__':
    if not __debug__:raise SystemExit('disable -O')
    if len(sys.argv)>1:
        with open(sys.argv[1],'x',newline='')as f:
            trace=csv.writer(f);trace.writerow('facts cell arm requests_zero_based answer complete'.split());s=compute(trace)
    else:s=compute()
    print(json.dumps(s,sort_keys=True,indent=2))
