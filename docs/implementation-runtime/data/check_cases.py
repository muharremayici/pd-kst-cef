"""Replay a small fictional AC-4 exercise. Python 3.9+. No product or generic verifier."""
import csv
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
def check(case, index):
    # Fixed incident response after known use in C04. H05 has no incident.
    if case['parent']=='C01':
        if case['report'] or case['receipt']:
            return 'invalid'
        return 'inactive'
    if case['parent']!='C04':
        return 'invalid'
    report,receipt=case['report'],case['receipt']
    if not report:
        return 'invalid' if receipt else 'open'
    if report not in index or (receipt and receipt not in index):
        return 'invalid'
    a=index[report]
    if (a['kind'],a['order'],a['provider'],a['incident'],a['status'])!=('report','O1','A','I4','filed'):
        return 'invalid'
    if not 11<=int(a['minute'])<=30:
        return 'invalid'
    if not receipt:
        return 'open'
    b=index[receipt]
    if (b['kind'],b['order'],b['provider'],b['incident'],b['report'])!=('review','O1','L','I4',report):
        return 'invalid'
    if not int(a['minute'])<=int(b['minute'])<=30:
        return 'invalid'
    if b['status']=='refused':
        return 'failed'
    if b['status']!='received':
        return 'invalid'
    if not b['disposition']:
        return 'open'
    if b['disposition'] not in ('investigate','withdraw'):
        return 'invalid'
    return 'supported'

def main():
    with (HERE/'observations.csv').open(encoding='utf-8',newline='')as f:
        rows=list(csv.DictReader(f))
    index={r['id']:r for r in rows}
    if len(index)!=len(rows) or '' in index:
        raise ValueError('record identity')
    cases=json.loads((HERE/'cases.json').read_text(encoding='utf-8'))['cases']
    if [v['id']for v in cases]!=['H%02d'%i for i in range(1,17)]:
        raise ValueError('case identity')
    for item in cases:
        got=check(item,index)
        if got!=item['expected']:
            raise ValueError((item['id'],got,item['expected']))
        print(item['id'],'|',item['parent'],got)
if __name__=='__main__':
    main()

