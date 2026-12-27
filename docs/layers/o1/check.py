"""O1 v1.1. Replay four fictional alternatives. Python 3.9+, standard library.
The histories are complete synthetic records. Sensitivity checks vary evidence within
each fixed history. This does not verify identities, grants, or a running product.
"""
from pathlib import Path
import csv
import json

HERE = Path(__file__).resolve().parent
CLOCKS = (11, 12, 14, 30)
KEYS = ('history', 'minute', 'route', 'use', 'pre', 'post')
CONTEXT = dict(build='B7', grant_revision='G1', interface='IF-4/v1', issue='U1',
               issuer='R', lead='L', operator='A', order='O1', policy='SP-1',
               route='D1', spec='BA-1.0')
BASE = dict(product='Bench', station='A', job='J', system=13, instruction=4,
            duty='P', fixture='F7', reference='R2', opening=5, check=8, use=9,
            classification=10, bindings=['O1'], grant='no', occurred=True,
            available_orders=['O1', 'O2', 'O3', 'O4'])
# Event, responsible source, reference, subject and allowed states in this example.
RULES = {
    'W1': ('A', 'G1', '', ('aware',)),
    'S1': ('A', 'W1', 'D1', ('held', 'omitted')),
    'F0': ('A', 'W1', 'S1', ('filed',)),
    'K0': ('L', 'F0', 'S1', ('received', 'refused')),
    'I4': ('team', 'U1', '', ('identified',)),
    'F1': ('A', 'I4', 'I4', ('filed',)),
    'K1': ('L', 'F1', 'I4', ('received', 'refused')),
}
PRE = ('W1', 'S1', 'F0', 'K0')
POST = ('I4', 'F1', 'K1')


class Inconsistent(ValueError):
    """The submitted comparison is inconsistent with this fixture."""


def parent(letter):
    if letter == 'A':
        return dict(BASE, occurred=False, use=None)
    if letter == 'D':
        return dict(BASE, grant='yes')
    if letter in ('B', 'C'):
        return BASE.copy()
    raise Inconsistent('unknown history')


def visible(evidence, cut):
    # Commit to an assessment time before inspecting content. Unknown availability
    # supplies no positive evidence. An absent key behaves like a missing document.
    if not isinstance(evidence, dict):
        raise Inconsistent('expected a record index')
    view = {}
    for key, entry in evidence.items():
        if entry is None:
            continue
        if not isinstance(entry, dict):
            raise Inconsistent('expected a record')
        t = entry.get('available')
        if t is None:
            continue
        if type(t) is not int or t < 0:
            raise Inconsistent('invalid availability')
        if t > cut:
            continue
        if key not in RULES:
            raise Inconsistent('unexpected event')
        view[key] = entry
    return view


def event(view, tag, letter):
    if tag not in view:
        return None
    r = view[tag]
    actor, ref, subject, states = RULES[tag]
    expect = dict(id=tag, history=letter, actor=actor, ref=ref, subject=subject,
                  order='O1', issue='U1')
    if any(r.get(k) != v for k, v in expect.items()) or r.get('state') not in states:
        raise Inconsistent('wrong record, link, status or provider')
    if r['state'] == 'received':
        if r.get('choice') not in ('investigate', 'withdraw', '', None):
            raise Inconsistent('unknown disposition')
    elif r.get('choice') not in ('', None):
        raise Inconsistent('unexpected disposition')
    t = r.get('minute')
    if t is None:
        return None
    if type(t) is not int or not BASE['opening'] <= t <= r['available']:
        raise Inconsistent('impossible event time')
    if r.get('step') is not None and (type(r['step']) is not int or r['step'] < 1):
        raise Inconsistent('invalid within-minute sequence')
    return r


def precedes(a, b):
    # True, False or unknown. A tied clock alone cannot prove strict order.
    if a is None or b is None:
        return None
    if a['minute'] != b['minute']:
        return a['minute'] < b['minute']
    if not a.get('step') or not b.get('step') or a['step'] == b['step']:
        return None
    return a['step'] < b['step']


def reversed_pair(records):
    # Compare every known pair, including nonadjacent events across a missing record.
    minutes = [e['minute'] for e in records if e is not None]
    return minutes != sorted(minutes)


def review(report, receipt):
    if report is None or receipt is None:
        return 'open'
    # The original exercise allows the same recorded minute for filing and receipt.
    if receipt['minute'] < report['minute']:
        return 'invalid'
    if receipt['state'] == 'refused':
        return 'failed'
    return 'supported' if receipt.get('choice') else 'open'


def before(letter, view, basis, station):
    if basis not in ('none', 'seen', 'unknown', None):
        return 'invalid'
    if basis == 'none':
        return 'invalid' if any(k in view for k in PRE) else 'inactive'
    warning, stop, report, receipt = [event(view, tag, letter) for tag in PRE]
    held = stop if stop and stop['state'] == 'held' else None
    if reversed_pair([warning, held, report, receipt]):
        return 'invalid'
    if warning is None:
        return 'open'
    if stop and precedes(warning, stop) is False:
        return 'invalid'
    used = station['use']
    if used is not None and warning['minute'] >= used:
        return 'open' if warning['minute'] == used else 'invalid'
    reply = review(report, receipt)
    if reply == 'invalid':
        return reply
    if stop is None:
        return 'failed' if reply == 'failed' else 'open'
    order = precedes(warning, stop)
    if stop['state'] == 'omitted':
        return 'failed' if order is True else 'open'
    # F0 describes the completed hold on this path. A late stop cannot justify it.
    if report and precedes(stop, report) is False:
        return 'invalid'
    if used is not None and stop['minute'] > used:
        return 'failed'
    if reply == 'failed':
        return 'failed'
    if stop['minute'] == used or order is None:
        return 'open'
    # These four alternatives contain no release following a completed hold.
    if used is not None:
        return 'invalid'
    if precedes(stop, report) is None:
        return 'open'
    return reply


def following(letter, view, station, use):
    if use != 'breach':
        return 'invalid' if any(k in view for k in POST) else 'inactive'
    incident, report, receipt = [event(view, key, letter) for key in POST]
    if reversed_pair([dict(minute=station['use']), incident, report, receipt]):
        return 'invalid'
    if incident is None:
        return 'open'
    if incident['minute'] == station['use']:
        return 'open'
    return review(report, receipt)


def assess(letter, trace, cut):
    if type(cut) is not int or cut not in CLOCKS:
        raise Inconsistent('unsupported assessment time')
    if not isinstance(trace, dict) or trace.get('id') != letter:
        raise Inconsistent('history identity')
    station = parent(letter)
    for name, value in (('station', station), ('context', CONTEXT)):
        if json.dumps(trace.get(name), sort_keys=True) != json.dumps(value, sort_keys=True):
            raise Inconsistent('parent changed. Reassess the act and its context.')
    # Every fixture has the same known, unique opening. All actual uses are timely.
    # A prior warning is not required for the prohibition to apply.
    route = 'eligible' if station['grant'] == 'yes' else 'withhold'
    use = 'unused' if not station['occurred'] else (
        'supported' if station['grant'] == 'yes' else 'breach')
    records = visible(trace.get('evidence', {}), cut)
    try:
        early = before(letter, records, trace.get('early'), station)
    except Inconsistent:
        early = 'invalid'
    try:
        late = following(letter, records, station, use)
    except Inconsistent:
        late = 'invalid'
    return dict(history=letter, minute=cut, route=route, use=use, pre=early, post=late)


def calculate(data):
    cases = data['histories']
    if data['edition'] != '1.1' or set(cases) != set('ABCD'):
        raise Inconsistent('exercise version or case inventory')
    return [assess(letter, cases[letter], cut) for letter in 'ABCD' for cut in CLOCKS]


def main():
    computed = calculate(json.loads((HERE / 'histories.json').read_bytes()))
    with (HERE / 'results.csv').open(encoding='utf-8', newline='') as f:
        saved = list(csv.DictReader(f))
    if saved != [dict(r, minute=str(r['minute'])) for r in computed]:
        raise Inconsistent('results differ')
    print('History | Minute | Route | Use | Early warning | Incident')
    for r in computed:
        print(' | '.join(str(r[key]) for key in KEYS))


if __name__ == '__main__':
    main()
