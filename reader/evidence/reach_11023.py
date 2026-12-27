"""Supplementary mechanism control on the original nine-fact universe.
Equal order and budget across all scripts within each condition.
No new end point for deciding the six software acceptance gates.
"""
import json,sys
from itertools import product
from pathlib import Path
from collections import Counter
import runpy
if not __debug__:raise SystemExit('Run without -O')
def study():
    dm=runpy.run_path(str(Path(__file__).with_name('diagnostic_11020.py')))
    def short(k):
        q=dm['solve_b'](k)
        if q[0] is not None:return q
        def local(a,b):
            if a=='1' or b=='1':return 0
            if a==b=='0':return 1
        left,right=[local(k['A'+s],k['M'+s])for s in ('0','1')]
        return (*q[:-1],left if left==right else None)
    arms=dict(dm['RULES'],short=short)
    # Opposite blocks, and left/right reversed with each block. All facts visible by request 9.
    schedules={'both_first':[5,6,7,8,0,2,3,4,1],'both_rev':[7,8,5,6,0,2,3,4,1],
               'target_first':[0,1,2,3,4,5,6,7,8],'target_rev':[0,1,2,3,4,7,8,5,6]}
    report={}
    for label,order in schedules.items():
        assert sorted(order)==list(range(9))
        tab={}
        for budget in range(10):
            counts={a:Counter()for a in arms};seen=set();distinct=Counter()
            for row in dm['FILES']:
                x=''.join(row[i]if i in order[:budget]else '?'for i in range(9))
                seen.add(x);k=dict(zip(dm['KEYS'],x))
                warranted=dm['warranted'](x)
                outputs={name:fn(k)for name,fn in arms.items()}
                assert outputs['D']==outputs['short']==outputs['C']==warranted
                for a,y in outputs.items():
                    assert all(v is None or v==warranted[j] for j,v in enumerate(y))
                    if None not in y:assert y==dm['oracle'](row)
                    counts[a]['complete']+=int(None not in y)
                    counts[a]['path_known']+=int(y[-1]is not None)
                    counts[a]['unresolved_target']+=int(y[0]is None)
                if outputs['D']!=outputs['B']:
                    assert warranted[0]is None and None in outputs['D'] and outputs['B'][-1]is None
                    distinct[str(warranted[-1])]+=1
            assert len({q['complete'] for q in counts.values()})==1
            tab[str(budget)]=dict(paths={a:u['path_known'] for a,u in counts.items()},full=counts['B']['complete'],
               target_unknown=counts['D']['unresolved_target'],additional=dict(distinct),unique_views=len(seen))
        report[label]=tab
    assert report['both_first']==report['both_rev'] and report['target_first']==report['target_rev']
    assert report['both_first']['4']['unique_views']==16 and report['both_first']['4']['paths']==dict(A=0,B=0,C=320,D=320,short=320)
    assert report['both_first']['4']['additional']=={'0':288,'1':32}
    assert report['both_first']['8']['full']==0 and report['both_first']['9']['full']==512
    assert report['target_first']['6']['full']==128 and report['target_first']['8']['full']==384
    assert all(not t['additional'] for t in report['target_first'].values())
    # Equal weight for each observable pattern, independent of compatible completions.
    counts=Counter()
    for vals in product('01',repeat=4):
        view='?????'+''.join(vals);y=dm['warranted'](view)
        counts[str(y[-1])]+=1
        assert y[0]is None
    assert counts=={'0':9,'1':1,'None':6}
    return dict(order=schedules,by_budget=report,unique_four_patterns=dict(counts),files=512,
        external_cases=0,participants=0,authorization=False,scope='Supplementary internal explanation, separate from the acceptance gates.')
if __name__=='__main__':print(json.dumps(study(),sort_keys=True,indent=2))
