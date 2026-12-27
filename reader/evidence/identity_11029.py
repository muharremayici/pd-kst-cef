"""Record linkage sensitivity in Appendix D. No network or participant data.

Run with Python 3.12. Prints JSON. With --csv, prints the 135 original patterns
and paired decisions instead. No files are modified.
"""
import csv
import itertools as it
import json
from pathlib import Path
import sys

SCENARIOS = ('separate', 'rename_consistently', 'one_clause_id',
             'one_finding_id', 'one_id_per_side', 'swap_later_labels_without_map')

def subsets(xs):
    return [frozenset(c) for size in range(1, len(xs)+1)
            for c in it.combinations(xs, size)]

def linked(x, edges, u):
    left = any(i in x for i, j in edges)
    right = any(j in u for i, j in edges)
    same_edge = any(i in x and j in u for i, j in edges)
    return int(left and right), int(same_edge)

def mapped(x, edges, u, case):
    f = dict(zip('ab','ab'))
    c = dict(zip('PQ','PQ'))
    if case in ('one_finding_id', 'one_id_per_side'):
        f = dict.fromkeys('ab', 'F')
    if case in ('one_clause_id', 'one_id_per_side'):
        c = dict.fromkeys('PQ', 'C')
    if case == 'rename_consistently':
        f, c = dict(zip('ab','ba')), dict(zip('PQ','QP'))
    later = dict(zip('PQ','QP')) if case == 'swap_later_labels_without_map' else c
    return {f[i] for i in x}, {(f[i], c[j]) for i, j in edges}, {later[j] for j in u}

def records():
    for x, edges, u in it.product(subsets('ab'), subsets(list(it.product('ab','PQ'))),
                                  subsets('PQ')):
        row = dict(X=''.join(sorted(x)), R=' '.join(sorted(i+j for i,j in edges)),
                   U=''.join(sorted(u)))
        for case in SCENARIOS:
            row[case+'_local'], row[case+'_path'] = linked(*mapped(x, edges, u, case))
        yield row

def count(rows, key):
    before = [r['separate_path'] for r in rows]
    local = [r[key+'_local'] for r in rows]
    after = [r[key+'_path'] for r in rows]
    return dict(local_pass=sum(local), path=sum(after),
                local_pass_without_path=sum(a and not b for a,b in zip(local,after)),
                added=sum(b and not a for a,b in zip(before,after)),
                lost=sum(a and not b for a,b in zip(before,after)))

def main():
    rows = list(records())
    baseline = json.loads(Path(__file__).with_name('logic.json').read_text(encoding='utf-8'))
    stats = {k:count(rows,k) for k in SCENARIOS}
    orig = stats['separate']
    if [len(rows),orig['local_pass'],orig['local_pass_without_path']] != baseline['total_local_broken']:
        raise ValueError('Mismatch against the earlier enumeration')
    if sys.argv[1:] == ['--csv']:
        writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    elif not sys.argv[1:]:
        print(json.dumps(dict(original_patterns=len(rows), scenarios=stats), indent=2))
    else:
        raise SystemExit('Usage: python3 -B identity_11029.py [--csv]')

if __name__ == '__main__':
    main()
