"""Fictional O1 supplement only. Python 3.9+. Standard library, no network."""
import hashlib, json, csv, copy
from pathlib import Path
here=Path(__file__).parent
def read(n):return json.loads((here/n).read_text(encoding='utf-8'))
def require(x):
    if not x: raise ValueError('Mismatch in fictional case or frozen record')
def variant(x,m):
    result=copy.deepcopy(x)
    q=result
    for part in m['path'][:-1]: q=q[part]
    key=m['path'][-1]
    require(type(q[key]) is not type(m['value']) or q[key]!=m['value'])
    q[key]=m['value']
    return result

def validate_jobs(jobs):
    """One id per opportunity. Missing observations are not negative observations."""
    require(type(jobs) is list)
    ids=set()
    for j in jobs:
        oid=j['id']
        require(type(oid) is str and oid.strip()==oid and oid and oid not in ids)
        ids.add(oid)
        require(type(j['comparable']) is bool and type(j['day']) is int)
        require(type(j['deadline']) is int and j['deadline']==15)
        roster=j['operators']
        require(type(roster) is list and roster)
        require(all(type(p['actor']) is str and p['actor'].strip() for p in roster))
        require(len(set(p['actor'] for p in roster))==len(roster))
        require(type(j.get('nonperformance',False)) is bool)
        done=j.get('disposition')
        if done is not None:
            require(type(done) is dict and not j.get('nonperformance'))
            minute=done.get('minute')
            require(minute is None or (type(minute) is int and minute>=0))


def available(person):
    if person.get('authorized') is False or person.get('timely_access') is False:
        return False
    if person.get('authorized') is True and person.get('timely_access') is True:
        return True
    return None


def inspect_job(j):
    people={p['actor']:p for p in j['operators']}
    possible=[p for p in people.values() if available(p) is True]
    uncertain=any(available(p) is None for p in people.values())
    done=j.get('disposition')
    if not possible:
        return 'verify' if uncertain else 'blocked'
    if j.get('nonperformance') is True:
        return 'omitted'
    if done is None:
        checked=any((p.get('checked_order'),p.get('revision'),p.get('duty'))==
                    (j['id'],'V2','D') for p in possible)
        return 'missing' if checked else 'unknown'
    if not done.get('order') or not done.get('actor'):
        return 'unknown'
    if done['order']!=j['id'] or (done.get('reference') and done['reference']!='D/V2'):
        return 'split'
    witness=people.get(done['actor'])
    if witness is None:
        return 'split'
    if witness.get('authorized') is False:
        return 'unpermitted'
    if available(witness) is None:
        return 'verify'
    if available(witness) is False:
        return 'reconcile'
    if any(not witness.get(k) for k in ('duty','revision','checked_order')):
        return 'unknown'
    if (witness['duty'],witness['revision'],witness['checked_order'])!=('D','V2',j['id']):
        return 'split'
    if (j.get('owner')!='L' or done.get('reference')!='D/V2'
            or done.get('change')!='hold enforced' or done.get('minute') is None):
        return 'unknown'
    if done['minute']>j['deadline']:
        return 'late'
    if done['actor']=='B' and 'A' in people and available(people['A']) is False:
        return 'reserve'
    return 'matched'


def consequence(j):
    """A documented hold may have occurred even when the actor lacked permission."""
    d=j.get('disposition') or {}
    if d.get('order') and d['order']!=j['id']:
        return 'open for target'
    if (d.get('order'),d.get('change'),d.get('reference'))==(j['id'],'hold enforced','D/V2'):
        return 'hold observed'
    if j.get('nonperformance') is True:
        return 'hold omitted'
    return 'open'


def pending(decision,e12='open',observations='—'):
    return [decision,e12,'open','open','open',observations]


def _evaluate(x):
    require(type(x) is dict and x.get('incident')=='C/O1/U1/I4' and x.get('receipt')=='K1')
    f=x.get('result')
    require(f is None or type(f) is dict)
    if not f or f.get('finding')!='a' or f.get('source')!='F1':
        return pending('find-result')
    if type(f.get('day')) is not int or not 1<=f['day']<=30:
        return pending('find-result')
    a=x.get('decision')
    require(a is None or type(a) is dict)
    if not a or (a.get('duty'),a.get('version'))!=('D','V2'):
        return pending('find-disposition')
    if type(a.get('day')) is not int or not f['day']<a['day']<=30:
        return pending('check-timing')
    if a.get('authorized') is not True:
        return pending('review-permission' if a.get('authorized') is False else 'verify-authority-access')
    grounds=a.get('grounds')
    if (a.get('complete') is not True or type(grounds) is not list
            or not grounds or any(g not in ('a','b') for g in grounds)):
        return pending('seek-grounds')
    if 'a' not in grounds:
        return pending('correct-attribution','excluded for a')
    t=x.get('retained')
    require(t is None or type(t) is dict)
    if (not t or t.get('verified') is not True or type(t.get('day')) is not int
            or not a['day']+7<=t['day']<=30 or (t.get('version'),t.get('duty'))!=('V2','D')):
        return pending('test-retention','revision only')
    if x.get('ledger_complete') is not True or x.get('jobs') is None:
        return pending('check-ledger','retained')
    validate_jobs(x['jobs'])
    jobs=sorted([j for j in x['jobs'] if j['comparable'] and 10<=j['day']<=30],
                key=lambda j:(j['day'],j['id']))
    if not jobs:
        return pending('seek-use','retained')
    observed=[inspect_job(j) for j in jobs]
    report=' / '.join(j['id']+' '+s for j,s in zip(jobs,observed))
    if t['day']>=jobs[0]['day']:
        return pending('check-timing','retention order open',report)
    if len(jobs)>1 and len({j['day'] for j in jobs})<len(jobs):
        return pending('review-ties','retained',report)
    first=observed[0]
    single={
        'verify':('verify-authority-access','open','route unresolved'),
        'blocked':('restore-access','blocked now','no authorized route'),
        'unknown':('seek-execution','open','route only'),
        'missing':('recover-first','open','open for first'),
        'omitted':('address-omission','omitted','route only'),
        'unpermitted':('review-permission','open','actor unauthorized'),
        'reconcile':('review-records','open','conflicting access'),
        'split':('repair-join','open','join failed'),
        'late':('review-delay','deadline missed','open'),
        'reserve':('preserve-reserve','one use','reserve joined'),
        'matched':('credit-one','one use','one job joined')}
    decision,e13,e14=single[first]
    e15=consequence(jobs[0])
    # The same recipient must be linked to transfer, recall and the credited use.
    def transferred(j):
        actors=[j['disposition']['actor']]
        return (type(t.get('transfer_day')) is int and a['day']<t['transfer_day']<t['day']
                and all(type(t.get(k)) is list and all(p in t[k] for p in actors)
                        for k in ('received_by','recalled_by')))
    if first in ('matched','reserve') and not transferred(jobs[0]):
        return ['check-transfer','retained, transfer open','open',e14,e15,report]
    if (len(jobs)>1 and jobs[-1]['day']-jobs[0]['day']>=7 and
        all(s in ('reserve','matched') for s in observed)):
        if not all(transferred(j) for j in jobs):
            return ['check-transfer','retained, transfer open',e13,e14,e15,report]
        decision,e13,e14,e15='bounded-repeat','repeated provision','joined twice or more','holds observed'
    return [decision,'retained',e13,e14,e15,report]


def evaluate(x):
    try:
        answer=_evaluate(x)
        # Preserve a directly observed effect even when the attribution path stops early.
        # Do not pick a first order from a partial ledger, a tie or a foreign incident.
        if x.get('ledger_complete') is True and x.get('jobs') is not None:
            validate_jobs(x['jobs'])
            jobs=sorted((j for j in x['jobs'] if j['comparable'] and 10<=j['day']<=30),
                        key=lambda j:j['day'])
            if jobs and (len(jobs)==1 or jobs[0]['day']<jobs[1]['day']):
                if answer[4]=='open':
                    answer[4]=consequence(jobs[0])
        return answer
    except (ValueError, KeyError, TypeError, AttributeError):
        return pending('review-records')


def audit_probes(cases):
    probes=read('boundaries.json')
    require(len(probes)==36 and len({p['probe'] for p in probes})==36)
    for probe in probes:
        c=cases[probe['case']-1]
        x=copy.deepcopy(c['reference'])
        if probe['view']=='decisive':
            x=variant(x,c['change'])
        for key,value in probe['changes'].items():
            record=x
            *fields,final=key.split('.')
            for k in fields:
                record=record[int(k) if k.isdigit() else k]
            if value=='DELETE':
                del record[final]
            else:
                record[final]=value
        if evaluate(x)[0]!=probe['expected']:
            raise ValueError(probe['probe'])
    reserve=cases[3]
    base=reserve['reference']
    for path,value,action,effect in [
            (['decision','authorized'],None,'verify-authority-access','hold observed'),
            (['decision','grounds'],['b'],'correct-attribution','hold observed'),
            (['retained','recalled_by'],['A'],'check-transfer','hold observed'),
            (['jobs',0,'disposition','order'],'O22','repair-join','open for target'),
            (['jobs',0,'disposition','minute'],16,'review-delay','hold observed'),
            (['jobs',0,'disposition'],None,'recover-first','open'),
            (['ledger_complete'],False,'check-ledger','open')]:
        row=evaluate(variant(base,dict(path=path,value=value)))
        require((row[0],row[4])==(action,effect))
    without_permission=evaluate(variant(reserve['reference'],reserve['change']))
    require(without_permission[3:5]==['no authorized route','hold observed'])


def run():
    b=read('basis.json')
    original=here.parent.parent/'o1/histories.json'
    require(hashlib.sha256(original.read_bytes()).hexdigest()==b['source_sha256'])
    history=json.loads(original.read_text(encoding='utf-8'))['histories']['C']['evidence']
    k=b['receipt']
    require(k==history['K1'] and history['F1']['subject']=='I4' and history['I4']['ref']=='U1')
    require((k['history'],k['order'],k['issue'],k['subject'],k['ref'],k['id'],k['minute'],k['actor'],k['choice'])==
            ('C','O1','U1','I4','F1','K1',14,'L','investigate'))
    require(hashlib.sha256((here/'protocol.md').read_bytes()).hexdigest()==b['protocol_sha256'])
    cases=read('cases.json')
    require(len(cases)==6)
    rows=[['case','view','intervention','E12','E13','E14','E15','job evidence']]
    for i,c in enumerate(cases,1):
        a=c['reference']
        vs=[a,variant(a,c['change']),variant(a,c['irrelevant'])]
        answers=[evaluate(v) for v in vs]
        require(answers[0]==answers[2] and answers[0][0]!=answers[1][0])
        require([v[0] for v in answers]==c['expected'])
        for label,answer in zip(['reference','decisive','caption'],answers):rows.append([str(i),label]+answer)
    for n,path,value,expect in [
        (2,['decision','complete'],False,'seek-grounds'),(3,['retained','day'],8,'test-retention'),
        (4,['jobs',0,'disposition','minute'],16,'review-delay'),
        (4,['jobs',0,'operators',1,'revision'],'V1','repair-join'),
        (6,['jobs',1,'day'],10,'review-ties'),(6,['jobs',1,'day'],31,'recover-first')]:
        require(evaluate(variant(cases[n-1]['reference'],dict(path=path,value=value)))[0]==expect)
    x=cases[5]
    y=variant(x['reference'],x['change'])
    require(evaluate(variant(y,dict(path=['jobs',1,'day'],value=12)))[0]=='credit-one')
    require(evaluate(variant(x['reference'],dict(path=['jobs',1,'day'],value=11)))[0]=='recover-first')
    # Review controls. The original cases use one operator across the two orders.
    require(evaluate(variant(y,dict(path=['jobs',1,'day'],value=16)))[0]=='credit-one')
    handoff=copy.deepcopy(y)
    later=handoff['jobs'][1]
    later['operators'][0]['actor']=later['disposition']['actor']='B'
    require(evaluate(handoff)[0]=='check-transfer')
    for key in ('received_by','recalled_by'):
        handoff['retained'][key].append('B')
    require(evaluate(handoff)[0]=='bounded-repeat')
    # Adversarial controls discovered after the first draft. They were not prespecified.
    duplicate=copy.deepcopy(y)
    later=duplicate['jobs'][1]
    later['id']=later['disposition']['order']=later['operators'][0]['checked_order']='O21'
    require(evaluate(duplicate)[0]=='review-records')
    reserve=cases[3]['reference']
    for value in (None, 'unknown', 'false', 1):
        require(evaluate(variant(reserve,dict(path=['jobs',0,'operators',1,'authorized'],value=value)))[0]
                =='verify-authority-access')
    for path,val,decision in [
        (['jobs',0,'operators',1,'timely_access'],None,'verify-authority-access'),
        (['jobs',0,'operators',1,'checked_order'],None,'seek-execution'),
        (['jobs',0,'owner'],'someone else','seek-execution'),
        (['jobs',0,'disposition','minute'],-1,'review-records'),
        (['retained','verified'],'unknown','test-retention'),
        (['decision','grounds'],'a','seek-grounds'),
        (['jobs',0,'comparable'],'false','review-records'),
        (['jobs',0,'operators',1,'actor'],'A','review-records')]:
        require(evaluate(variant(reserve,dict(path=path,value=val)))[0]==decision)
    audit_probes(cases)
    return rows

if __name__=='__main__':
    with (here/'results.csv').open(encoding='utf-8',newline='') as f:require(list(csv.reader(f))==run())
    print('18 readings match the decision key and edge table. 8 earlier and 13 new boundary checks passed. 36 review probes passed. 8 effect checks passed. 3 handoff and timing checks passed.')
