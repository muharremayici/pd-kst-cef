"""Finite engineering counterfactuals. No fitted methods, people or language models.
The external score function receives pseudonymous, already adjudicated records.
It cannot attest truth, independence or authorization. Python 3.11+.
"""
import json,sys
from itertools import product
from collections import Counter,defaultdict
from fractions import Fraction
from pathlib import Path
if not __debug__:raise SystemExit('Run without -O')
def require(test,why):
    if not test:raise ValueError(why)
def paired_score(plan,observed):
    """Fixed 2 x 2 blocks. Missing/disputed scores stay in all denominators.
    Keys are plan codes for equivalence classes of justified decisions, not literal prose.
    Same actor cannot see multiple variants in the same family, even across arms.
    """
    fields={'id','family','block','arm','link','noise','actor','key'}
    records={};assigned=set();blocks=defaultdict(dict);seen=set()
    for r in plan:
        require(set(r)==fields and all(type(r[k])is str and r[k].strip()for k in fields-{'link','noise'}) and
           all(type(r[k])is int and r[k]in (0,1)for k in ('link','noise')),'invalid assignment')
        require(all(r[k]==r[k].strip() for k in fields-{'link','noise'}),
                'noncanonical assignment code')
        tag=r['family'],r['actor'];i=r['id'];slot=r['link'],r['noise'];k=r['arm'],r['family'],r['block']
        require(i not in assigned and tag not in seen and slot not in blocks[k],'repeat or contamination')
        assigned.add(i);seen.add(tag);blocks[k][slot]=r
    for x in observed:
        require(set(x)=={'id','decision','supported'} and x['id']in assigned and x['id']not in records and
          (x['decision']is None or type(x['decision'])is str and x['decision'].strip()) and
          (type(x['supported'])is bool or x['supported']is None),'unexpected record')
        # Missing or disputed decisions must be marked unresolved.
        # An adjudicated wrong answer still requires an explicit decision code.
        require(x['decision'] is not None or x['supported'] is None,
                'missing decision requires unresolved support')
        require(x['decision'] is None or x['decision']==x['decision'].strip(),
                'noncanonical decision code')
        records[x['id']]=x
    require(bool(blocks),'no families')
    scales=defaultdict(lambda:defaultdict(lambda:defaultdict(list)));detail=defaultdict(Counter)
    shape=defaultdict(dict)
    for (arm,f,b),q in blocks.items():
        require(len(q)==4 and q[0,0]['key']==q[0,1]['key']!=q[1,1]['key']==q[1,0]['key'],'not a valid matched quartet')
        shape[arm][f,b]=tuple(q[l,n]['key'] for l,n in product(range(2),repeat=2))
        def span(r):
            x=records.get(r['id'])
            pending=x is None or x['supported'] is None
            if pending:
                detail[arm]['unresolved']+=1  # record status, independent of attainable success
            if x is None or x['decision'] is None:
                return 0,1
            if x['decision']!=r['key']:
                return 0,0
            if pending:
                return 0,1
            y=int(x['supported'])
            return y,y
        state={z:span(r)for z,r in q.items()}
        sets=dict(success=[[z]for z in q],change=[[(0,n),(1,n)]for n in (0,1)],
                  stable=[[(l,0),(l,1)]for l in (0,1)],joint=[list(q)])
        for label,groups in sets.items():
            for group in groups:
                val=[min(state[z][j] for z in group)for j in (0,1)]
                scales[arm][f][label].append(val)
                detail[arm][label+'_n']+=1;detail[arm][label+'_confirmed']+=val[0]
    require(all(v==next(iter(shape.values()))for v in shape.values()),'unequal enrolled blocks')
    def avg(a):return sum(a,Fraction(0))/len(a)
    out={}
    for arm,fs in scales.items():
        out[arm]=dict(counts=dict(detail[arm]),families=len(fs),bounds={
           label:[str(avg([avg([p[j]for p in x[label]])for x in fs.values()])) for j in (0,1)] for label in ('success','change','stable','joint')})
    return out

# Each visible link is a bijection. A swap preserves both endpoint marginals.
def packet(bits):
    f,r,m,h,k,d,layout=bits
    return dict(focus=('F0','F1')[f],revision=[('F'+str(i),'V'+str((i+r)%2))for i in range(2)],
         authority=[('V'+str(i),'PQ'[(i+m)%2])for i in range(2)],filed='PQ'[h],used='PQ'[k],colour=d)
def oracle(bits):
    f,r,m,h,k,d,layout=bits
    v=f^r;t=v^m
    return ('F'+str(f),'V'+str(v),'PQ'[t],int(t!=h),int(t!=k),True,h==t==k)
def enumerate_key(p):
    rows=[(a,b,t,int(t!=p['filed']),int(t!=p['used']),True,p['filed']==p['used']==t)
         for a,b in p['revision'] for c,t in p['authority'] if a==p['focus']and b==c]
    require(len(rows)==1,'ambiguous join')
    return rows[0]
def compact(p):
    a=p['focus'];b=dict(p['revision'])[a];t=dict(p['authority'])[b]
    return (a,b,t,int(p['filed']!=t),int(p['used']!=t),True,p['filed']==p['used']==t)
def outcome(z):return json.dumps(z,separators=(',',':'))
def controls():
    worlds=list(product((0,1),repeat=7))
    cells=Counter();plan=[];answers=[];decks=[];partial=Counter();incomplete=Counter()
    rules=['join','compact','skip_link','colour_cue','one_repair','no_recheck','wrong_witness','close_early']
    def variant(z,j):return z[:j]+(1-z[j],)+z[j+1:]
    def response(name,p):
        if name=='join':return enumerate_key(p)
        if name=='skip_link':return compact(dict(p,authority=[('V0','P'),('V1','Q')]))
        z=compact(p)
        if name=='colour_cue'and p['colour']:return z[:3]+(1-z[3],)+z[4:]
        if name=='one_repair'and z[3:5]==(1,1):return z[:4]+(0,)+z[5:]
        if name=='no_recheck':return z[:5]+(False,z[-1])
        if name=='wrong_witness':return ('F0' if z[0]=='F1'else 'F1',)+z[1:]
        if name=='close_early':return z[:-1]+(True,)
        return z
    doubles=Counter()
    for j,x in enumerate(worlds):
        f,r,m,h,k,d,s=x;p=packet(x);z=oracle(x);cell=str(z[3])+str(z[4]);cells[cell]+=1
        assert enumerate_key(p)==compact(p)==z
        assert packet(variant(x,2))==dict(p,authority=packet(variant(x,2))['authority'])
        assert oracle(variant(x,2))[2]!=z[2] and oracle(variant(x,5))==z
        assert oracle(variant(x,3))[3]!=z[3] and oracle(variant(x,3))[4]==z[4]
        assert oracle(variant(x,4))[4]!=z[4] and oracle(variant(x,4))[3]==z[3]
        family=str((f,r,h,k));block=str(s)
        for a in rules:
            y=response(a,p);rid=a+'-'+str(j)
            plan.append(dict(id=rid,actor='user-'+rid,family=family,block=block,link=m,noise=d,arm=a,key=outcome(z)))
            answers.append(dict(id=rid,decision=outcome(y),supported=True))
            if cell=='11':doubles[a]+=int(y==z)
        # Two layouts balance order. Nothing in the visible record encodes scores.
        order=['focus','revision','authority','filed','used','colour']
        if s:order[2],order[5]=order[5],order[2]
        decks.append((x,order,p))
    assert cells==dict.fromkeys(('00','10','01','11'),32)
    result=paired_score(plan,answers)
    for a in rules:result[a]['double_confirmed']=doubles[a]
    assert result['compact']==result['join'] and result['compact']['counts']['joint_confirmed']==32
    assert doubles['one_repair']==0 and result['one_repair']['counts']['success_confirmed']==96
    assert not any(result[a]['counts']['success_confirmed']for a in ('no_recheck','wrong_witness'))
    assert result['close_early']['counts']['success_confirmed']==32
    l,c=[result[a]['counts']for a in ('skip_link','colour_cue')]
    assert l['success_confirmed']==c['success_confirmed']==64 and l['change_confirmed']==c['stable_confirmed']==0
    assert l['stable_confirmed']==c['change_confirmed']==32
    # Compare all completions of the observed prefix, never peek at the hidden key to choose.
    def policy(visible):
        candidates={oracle(x) for x,_,a in decks if all(a[k]==v for k,v in visible.items())}
        require(bool(candidates),'incoherent projection')
        if len(candidates)==1:return next(iter(candidates))
        if len({r[2]for r in candidates})==1:return ('target only',next(iter(candidates))[2])
        return ('defer','verify chain')
    budget={}
    for n in range(7):
        a=Counter()
        for x,order,p in decks:
            take={k:p[k] for k in order[:n]}
            y=policy(take)
            if y[0]=='defer':a['defer']+=1
            elif y[0]=='target only':
                assert y[1]==oracle(x)[2]
                a['target_only']+=1
            else:
                assert y==oracle(x)
                a['complete']+=1
        budget[str(n)]=[a[k]for k in ('defer','target_only','complete')]
    assert budget['0']==[128,0,0] and budget['3']==[64,64,0] and budget['5']==[64,0,64] and budget['6']==[0,0,128]
    # Mirror a fifth lookup. Both routes use the same four common facts, spend five requests and
    # differ only in which file they open next. The labels of the two remaining files are opaque.
    access={}
    for s in (0,1):
        for side in ('left','right'):
            row=Counter()
            for x,_,p in decks:
                if x[-1]!=s:continue
                common=['focus','revision','filed','used']
                slots=['authority','colour'][::(-1 if s else 1)]
                if side=='right':slots.reverse()
                for n in (4,5,6):
                    answer=policy({key:p[key] for key in (common+slots)[:n]})
                    row[str(n)]+=int(answer==oracle(x))
            access[str(s)+'_'+side]=dict(row)
            assert [row[str(x)]for x in (4,5,6)]==[0,64*int((side=='right')==bool(s)),64]
    assert sum(access[str(s)+'_left']['5']for s in (0,1))==sum(access[str(s)+'_right']['5']for s in (0,1))==64
    # Separate uncertainty cohort. Project away the authority link and deduplicate visible packets.
    masks={}
    for x,_,p in decks:
        v={k:g for k,g in p.items()if k!='authority'}
        masks.setdefault(outcome(v),(v,set()))[1].add(oracle(x)[2])
    for v,targets in masks.values():
        assert targets=={'P','Q'} and policy(v)==('defer','verify chain')
        incomplete['defer_supported']+=1
        incomplete['certain_target_supported']+=int(len(targets)==1)
    assert len(masks)==32 and not incomplete['certain_target_supported']
    # Missing and disputed data and actual actor reuse.
    sparse=paired_score(plan,answers[1:]);assert sparse['join']['bounds']['joint']==['31/32','1']
    for invalid in [plan[1:],[dict(plan[0],actor=plan[len(rules)]['actor'])]+plan[1:]]:
        try:paired_score(invalid,answers)
        except ValueError:pass
        else:raise AssertionError('missing or exposed pair admitted')
    signs=[]
    for a,b in [('join','one_repair'),('join','compact'),('one_repair','join')]:
        signs.append(result[a]['counts']['success_confirmed']-result[b]['counts']['success_confirmed'])
    assert signs==[32,0,-32]
    return dict(synthetic=True,people=0,models=0,permission=False,variants=len(worlds),cells=dict(cells),
            projections=result,mirrored_access=access,access=budget,access_order=['defer','target_only','complete'],missing_link=dict(incomplete),
            swapped_net_counts=signs,one_missing_joint=sparse['join']['bounds']['joint'],interpretation='Finite controls only. No ranking of deployed tools.')
if __name__=='__main__':
    r=controls()
    if len(sys.argv)>1:
        (Path(sys.argv[1])/'paired87.json').write_text(json.dumps(r,sort_keys=True,indent=2)+'\n')
    print(json.dumps({a:r[a]for a in ('cells','access','missing_link','swapped_net_counts')}))
