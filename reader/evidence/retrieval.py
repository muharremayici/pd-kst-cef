"""Recount an existing descriptive comparison from reader files. No trial."""
import csv, sys, json, itertools
from collections import Counter
from pathlib import Path
assert __debug__
def rows(name):
    with open(Path(sys.argv[1])/name,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
q=rows('ranks.csv');cases=set(x['case'] for x in q)
assert len(q)==36 and len(cases)==18
def result(omit):
    selected=[r for r in q if r['case']!=omit]
    out={}
    for m in ['CEF15','PKAF4','text']:
        times=[max(int(r['base_'+w+'_'+m]) for w in 'ab') for r in selected]
        out[m]=dict(total=sum(times),mean=round(sum(times)/len(times),4),hits=sum(x<=4 for x in times))
    return out
all_rows={case:result(case) for case in sorted(cases)}
a,b='CEF15','PKAF4'
printable=dict(full=result(None),leave_one_case_out=all_rows,
  difference_hits=Counter(d[a]['hits']-d[b]['hits'] for d in all_rows.values()),
  difference_total_range=[op(d[a]['total']-d[b]['total'] for d in all_rows.values()) for op in [min,max]])
frameworks=rows('role-mapping.csv');roles=list(frameworks[0])[1:]
assert len(roles)==15 and len(frameworks)==18
for title,valid in [('strong',{'S'}),('including_partial',{'S','P','PS'})]:
    def matches(group):
        return all(any(row[r] in valid for row in group) for r in roles)
    printable[title]={n:sum(matches(g) for g in itertools.combinations(frameworks,n)) for n in [1,2,3]}
print(json.dumps(printable,indent=2,sort_keys=True))
