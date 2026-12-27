"""Replay the 16 fictional records with Python 3.9+. No product or external inputs."""
from pathlib import Path
import json

EXPECTED = dict(product='Bench',station='A',job='J',system=13,instruction=4,
                duty='P',fixture='F7',reference='R2')

def assess(r):
    # Origin, field equality and the independently supplied set of possible orders.
    b = r['bindings']
    if b is not None and (len(set(b)) != len(b) or not set(b) <= set(r['available_orders'])):
        raise ValueError('bad order references')
    if any(r[k] is not None and r[k] != v for k,v in EXPECTED.items()) or (b is not None and 'O1' not in b):
        identity = 'fail'
    elif b != ['O1'] or any(r[k] is None for k in EXPECTED):
        identity = 'open'
    else:
        identity = 'pass'
    pairs=[('opening','check',False),('check','use',False),('use','classification',True)]
    timing='pass'
    for left,right,strict in pairs:
        a,c = r[left],r[right]
        if a is None or c is None:
            timing='open'
        elif a>c or (strict and a==c):
            timing='fail'
            break
    authority={'yes':'pass','no':'fail',None:'open'}[r['grant']]
    if type(r['occurred']) != bool or (not r['occurred'] and r['use'] is not None):
        raise ValueError('invalid occurrence')
    gates=[identity,timing,authority]
    result=('unused' if not r['occurred'] else 'breach' if 'fail' in gates
            else 'unresolved' if 'open' in gates else 'supported')
    return gates+['yes' if r['occurred'] else 'no',result]

if __name__=='__main__':
    cases=json.loads(Path(__file__).with_name('cases.json').read_text(encoding='utf-8'))['cases']
    if [v['id'] for v in cases] != ['C%02d'%i for i in range(1,17)]:
        raise ValueError('case inventory')
    for case in cases:
        got=assess(case['record'])
        if got!=case['expected']:
            raise ValueError((case['id'],got,case['expected']))
        print(case['id'],'|',' '.join(got))

