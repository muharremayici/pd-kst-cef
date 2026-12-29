"""Recount the five tables. Python 3.12+, standard library only."""
import argparse, csv, hashlib, io, itertools, json, re
from pathlib import Path
D=Path(__file__).resolve().parent
rules=('base','weighted')
roles='Reality Purpose Observation Representation Meaning Knowledge Intent Reason Decision Action Result Feedback Learning Capability System'.split()
sizes=('8','16','32','64','128')
controls=('unit','pair','Text','TFIDF','Scope','reverseCEF','reversePKAF','guessCEF',
          'guessPKAF','group13','shuffled','splitUnit','splitPair','splitText','splitScope')
fileset={'check.py','NOTE_EN.md','README.md'}|{'data/'+f for f in
        ('sensitivity.csv','controls.csv','merges.csv','pools.csv','queries.csv','ranking.csv','reported.json')}
def check(ok,why):
    if not ok: raise ValueError(why)
def digest(b):return hashlib.sha256(b).hexdigest()
def integrity(path=D):
    lines=(path/'SHA256SUMS').read_text(encoding='ascii').splitlines()
    files={p.relative_to(path).as_posix():p for p in path.rglob('*') if p.is_file() and p!=path/'SHA256SUMS' and '__pycache__' not in p.parts}
    check(set(files)==fileset,'Use a clean reader directory. Keep optional ranks.csv outside it.')
    checks={x[66:]:x[:64] for x in lines if re.fullmatch('[0-9a-f]{64}  .+',x)}
    check(len(lines)==len(checks)>0 and files.keys()==checks.keys(),'Inventory differs or is empty')
    for f,h in checks.items():
        check(not files[f].is_symlink() and digest(files[f].read_bytes())==h,'Changed file '+f)
def matrix(name,axes,path):
    with (path/(name+'.csv')).open(encoding='ascii',newline='') as f:
        rd=csv.reader(f)
        check(next(rd)==axes.split()+['c'+str(i)+str(j) for i in range(3) for j in range(3)],'CSV header')
        out={}
        for row in rd:
            key=tuple(row[:-9])
            check(len(row)==9+len(axes.split()) and key not in out and all(s.isdigit() for s in row[-9:]),'Row or duplicate '+name)
            out[key]=tuple(map(int,row[-9:]))
    return out
def a4(c):return sum(c[:3])
def b4(c):return sum(c[::3])
def hits(c):return (a4(c),b4(c))
def margins(c):return (a4(c),sum(c[:6]),b4(c),sum(c)-sum(c[2::3]))
def add(x,y):return tuple(a+b for a,b in zip(x,y,strict=True))
def moves(c,k):
    cut={4:1,6:2}[k]
    loss=sum(c[i*3+j] for i in range(cut) for j in range(cut,3))
    gain=sum(c[i*3+j] for i in range(cut,3) for j in range(cut))
    return loss,gain
def net(c,k):
    l,g=moves(c,k)
    return l-g
def public(path):
    raw=Path(path).read_bytes()
    check(digest(raw)== '904b45cda6ac5c11c9ead01c7ca6fdea157ba8936ed839c7ba618afa860cdd62','Use the exact ranks.csv file at the cited commit, including line endings')
    rows=list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
    check(len(rows)==36 and len({(r['case'],r['question']) for r in rows})==36,'Public sample')
    def band(d):return int(d>4)+int(d>6)
    out={}
    for rule in rules:
        c=[0]*9
        for r in rows:
            x,y=[max(int(r[f'{rule}_{w}_{s}']) for w in 'ab') for s in ('CEF15','PKAF4')]
            c[3*band(x)+band(y)]+=1
        out[rule]=tuple(c)
    c=[0]*9
    for row in rows:
        x,y=[max(int(row[f'{rule}_{w}_text']) for w in 'ab') for rule in rules]
        c[3*band(x)+band(y)]+=1
    out['Text']=tuple(c)
    return out
def shifts():
    # A shift is a 9-bit matrix. Bit 3*i+j permits provider j to cover duty i.
    plans=[sum(1<<(3*i+j) for i,j in enumerate(p)) for p in itertools.permutations(range(3))]
    def enough(m):
        rows=[(m>>(3*i))&7 for i in range(3)]
        for subset in range(1,8):
            providers=0
            for i in range(3):
                if subset>>i&1:providers|=rows[i]
            if providers.bit_count()<subset.bit_count():return False
        return True
    states=range(512)
    local=[all(m & (7<<(3*i)) for i in range(3)) for m in states]
    feasible=[sum(1<<j for j,t in enumerate(plans) if m&t==t) for m in states]
    capacity=[enough(m) for m in states]
    counts=[0,0,0]
    for x,y in itertools.product(states,repeat=2):
        each=local[x] and local[y]
        free=bool(feasible[x] and feasible[y])
        kept=bool(feasible[x]&feasible[y])
        literal=any(x&t==t and y&t==t for t in plans)
        check(kept==literal==capacity[x&y] and kept<=free<=each,'Shift disagreement')
        counts[0]+=each;counts[1]+=free;counts[2]+=kept
    # Inclusion and exclusion over the 63 nonempty subsets of assignment plans.
    def F(q):
        total=0
        for n in range(1,7):
            for subset in itertools.combinations(plans,n):
                edges=0
                for p in subset:edges|=p
                total+=(-1)**(n+1)*q**(9-edges.bit_count())
        return total
    check(counts==[7**6,F(2)**2,F(4)],'Shift polynomial')
    return counts
def calculate(data=D/'data',ranks=None):
    p=matrix('pools','bank size rule',data)
    q=matrix('queries','test group rule',data)
    m=matrix('merges','first second rule',data)
    z=matrix('ranking','cell',data)
    s=json.loads((data/'reported.json').read_text(encoding='ascii'))
    pub=public(ranks) if ranks else None
    tests=['one','soft','topics','estimated','scoped','scoped_est']
    check(set(p)==set(itertools.product('AB',sizes,rules)),'Pool coverage')
    check(set(q)==set(itertools.product(tests,['same','different'],rules)),'Query coverage')
    check(set(m)=={(u,v,r) for u,v in itertools.combinations(roles,2) for r in rules},'Merge coverage')
    check(set(z)=={(k,) for k in ['15Known','8Known','15Guess','8Guess']} and set(s['lookup'])=={k[0] for k in z},'Direct coverage')
    rows=[[],[],[],[],[]]
    for bank,n in itertools.product('AB',sizes):
        N= (36*(1 if n=='8' else 96)) if bank=='A' else (900*(1 if n=='32' else 16))
        vals=[]
        for r in rules:
            c=p[bank,n,r]
            check(sum(c)==N,'Pool denominator')
            if pub and (bank,n)==('A','8'):check(pub[r]==c,'Published ranks')
            vals.extend(hits(c))
        rows[0].append([N]+vals)
    blocked=[s['blocked_B128_'+tag] for tag in ('CEF15','PKAF4')]
    check(set(s)=={'lookup','blocked_B128_CEF15','blocked_B128_PKAF4'},'Reported fields')
    check(all(type(n)==int and 0<=n<=14400-max(rows[0][-1][i+1::2]) for i,n in enumerate(blocked)),'Reported priority bounds')
    variants=matrix('controls','method',data)
    check(set(variants)=={(k,) for k in controls} and all(sum(x)==900 for x in variants.values()),'Control panel')
    panel={k:margins(variants[k,]) for k in controls}
    check(all(variants['TFIDF',][i]==0 for i in [1,2,3,5,6,7]),'TF-IDF is fixed')
    def both(t,r):return add(q[t,'same',r],q[t,'different',r])
    for t in tests:
        for r in rules:
            check(sum(q[t,'same',r])==360 and sum(q[t,'different',r])==540,'Group denominator')
            if t=='one':
                check(both(t,r)==p['B','32',r] and b4(q[t,'different',r])==0,'Subgroup or 32-card result')
        prefix={'one':'','soft':'soft','topics':'split','estimated':'splitGuess','scoped':'splitScope','scoped_est':'splitScopeGuess'}[t]
        for j,index in enumerate(('CEF','PKAF')):
            panel[prefix+index]=tuple(v for r in rules for v in margins(both(t,r))[2*j:2*j+2])
        for g in (['same','different','all'] if t=='one' else ['all']):
            x,y=[q[t,g,r] if g!='all' else both(t,r) for r in rules]
            rows[1].append([sum(x),*hits(x),*hits(y)])
    overlap={}
    for key in ['15Known','8Known','15Guess','8Guess']:
        cell=s['lookup'][key];c=z[key,]
        hist=cell['sizes'];direct=cell['direct']
        check(all(type(v)==int for v in [direct,*cell['direct_only'],*hist.values()]),'Integer counts')
        check(set(cell)==({'direct','direct_only','sizes'} if key.endswith('Known') else {'direct','direct_only','sizes','ascending','descending'}),'Summary fields')
        check(sum(c)==sum(hist.values())==900 and all(n in '1234' and len(n)==1 and type(k)==int and k>=0 for n,k in hist.items()),'Candidate sizes')
        total=sum(int(n)*k for n,k in hist.items())
        if key.startswith('15'):check(hist=={'2':900},'Fine slots')
        # Input from the archived comparison between each ranker and direct lookup.
        check(cell['direct_only']==[0,0] and 0<=direct<=c[0],'Missing inclusion witness')
        known=key.endswith('Known')
        if known:check(direct==c[0]==900,'Known topics')
        up,dn=(direct,direct) if known else (cell['ascending'],cell['descending'])
        check(type(up)==type(dn)==int and direct<=up<=900 and direct<=dn<=900,'Fill bound')
        if key.startswith('15'):
            t='scoped' if known else 'scoped_est'
            check(hits(c)==tuple(a4(both(t,r)) for r in rules),'Scope link')
        rows[2].append([direct,total,up,dn,*hits(c)])
        overlap[key]=[c[0]-direct,a4(c)-c[0],b4(c)-c[0],900-a4(c)-b4(c)+c[0]]
    check(len(panel)==27 and all(sum(v)+s['lookup'][k]['direct']==900 and min(v)>=0 for k,v in overlap.items()),'Panel or intersections')
    for (u,v,r),c in m.items():
        check(sum(c)==900 and margins(c)[:2]==margins(p['B','32',r])[:2],'Merge baseline')
    system={k:[u for u in roles[:-1] if all(net(m[u,'System',r],k)>0 for r in rules)] for k in (4,6)}
    losses={};gains={}
    for cut in (4,6):
        signs=[[net(m[u,v,r],cut) for r in rules] for u,v in itertools.combinations(roles,2)]
        losses[cut]=sum(min(a)>0 for a in signs)
        gains[cut]=sum(max(a)<0 for a in signs)
    for u,v in [('Meaning','Knowledge'),('Decision','Action'),('Capability','System')]:
        x,y=[m[u,v,r] for r in rules]
        rows[3].append([*moves(x,4),*moves(y,4),net(x,6),net(y,6)])
    check([net(m['Reality','System',r],6) for r in rules]==[0,1],'Reality at six')
    check(set(roles[:-1])-set(system[6])=={'Reality','Capability'},'System exception set')
    check(all(a>b for a,b in zip(rows[1][2][1::2],rows[1][2][2::2])),'Overall direction')
    check(all(a<b for a,b in zip(rows[1][0][1::2],rows[1][0][2::2])),'Subgroup direction')
    rows[4]=[[x] for x in shifts()]
    # Inspect the four controls across sizes. The local B panel already contains B32.
    sens=matrix('sensitivity','bank size method',data)
    keys=('Text','TFIDF','softCEF','softPKAF')
    check(set(sens)=={(b,n,k) for b in 'AB' for n in sizes for k in keys if (b,n)!=('B','32')},'Sensitivity coverage')
    if pub:check(sens['A','8','Text']==pub['Text'],'Published text ranks')
    grid={}
    for (b,n),row in zip(itertools.product('AB',sizes),rows[0],strict=True):
        scores={method:tuple(v for r in rules for v in margins(p[b,n,r])[2*j:2*j+2])
                for j,method in enumerate(['CEF','PKAF'])}
        if (b,n)==('B','32'):
            check(all(panel[k]==v for k,v in scores.items()),'Local link')
            scores.update({k:panel[k] for k in keys})
        else:
            for k in keys:
                c=sens[b,n,k]
                check(sum(c)==row[0] and (k!='TFIDF' or all(c[i]==0 for i in [1,2,3,5,6,7])),'Benchmark')
                scores[k]=margins(c)
        grid[b+n]=scores
    return rows,dict(grid=grid,overlap=overlap,system=system,losses=losses,gains=gains,panel=panel,
                     shared=both('soft','weighted')[0],blocked=blocked,source=s)

def blocks(rows,a):
    def n(v):return f'{v:,}'
    def pair(values):return ' / '.join(map(n,values))
    def table(headers,labels,values):
        def line(group):return '| '+' | '.join(group)+' |'
        lines=[line(headers),line(['---']+['---:']*(len(headers)-1))]
        for label,group in zip(labels,values,strict=True):
            check(len(group)==len(headers)-1,'Column count')
            lines.append(line([label]+group))
        return '\n'.join(lines)
    def twin(title,count,labels,t):
        return table([title,count,'Base, CEF15 / PKAF4','Weighted, CEF15 / PKAF4'],labels,
                     [[n(v),pair([b,c]),pair([d,e])] for v,b,c,d,e in t])
    banks,queries,lookup,merges,duty=rows
    out={}
    b=a['grid']['B128']
    total=banks[-1][0]
    x,y=a['blocked']
    def at4(v):return pair(v[::2])
    check(all(b['Text'][i]>max(b[k][i] for k in ['CEF','PKAF']) for i in [0,2]),'Text comparison')
    out['banks']=twin('Bank · cards','Question–pool pairs',[k+' · '+j for k in 'AB' for j in sizes],banks)
    at6=a['grid']['A8']
    check(at6['CEF'][3]<at6['PKAF'][3],'A8 budget reversal')
    out['banks']+=f"""

The budget matters even on the published sample. At A8, weighted CEF15 leads by {banks[0][3]-banks[0][4]} at four and trails {at6['CEF'][3]} to {at6['PKAF'][3]} at six.

At B128, text alone recovered both cards in **{at4(b['Text'])}** pairs (base / weighted), ahead of both full-priority indexes. Bounded priority gave {at4(b['softCEF'])} for CEF15 and {at4(b['softPKAF'])} for PKAF4. The TF–IDF control gave {b['TFIDF'][0]} with its own fixed scoring rule.

The archive reports that the first group already excluded the second target from the first four positions in {n(x)} pairs for CEF15 and {n(y)} for PKAF4. That leaves at most {n(total-x)} and {n(total-y)} possible successes respectively. The grouped retrieval counts alone cannot verify these ceilings."""
    q=queries
    diff=lambda r:[r[1]-r[2],r[3]-r[4]]
    within,cross,full,soft=map(diff,q[:4])
    check([x+y for x,y in zip(within,cross)]==full and soft[1]==0 and 0<soft[0]<full[0],'Priority differences')
    same=a['shared']
    out['queries']=twin('Search and available information','Questions',
        ['One, full priority, same broad heading','One, full priority, different headings',
         'One, full priority, all','One, bounded priority, all','Two, topics supplied','Two, topics estimated',
         'Two, scope and topics supplied','Two, scope supplied, topics estimated'],q)
    out['queries']+=f"""

**Where the gap comes from.** With full priority, CEF15 gains {cross[0]} successes across headings and loses {-within[0]} within a heading, leaving {full[0]} on balance. The weighted figures give {cross[1]} − {-within[1]} = {full[1]}. With bounded priority the gaps fall to {soft[0]} and {soft[1]}. The weighted tie at {q[3][3]} includes {same} shared successes and {q[3][3]-same} unique to each index.

Two searches without topic labels gave {at4(a['panel']['splitText'])} successes with text alone and {at4(a['panel']['splitScope'])} with scope (base / weighted). Combining supplied PKAF4 labels with producing-unit labels gave {at4(a['panel']['splitPair'])}. This composite uses an additional field. With scope supplied, the text-and-scope control beats estimated PKAF4 and trails estimated CEF15 under both rankings."""
    check(all(q[-1][i+1]<a['panel']['splitScope'][i-1]<q[-1][i] for i in (1,3)),'Scope comparison')
    out['lookup']=table(['Index and topics','Direct hits','Candidate cards','Fill ↑ / ↓','Ranked, base / weighted'],
                         ['15 supplied','8 supplied','15 estimated','8 estimated'],
                         [[n(x),n(y),pair([u,v]),pair([r,s])] for x,y,u,v,r,s in lookup])
    fine,coarse=lookup[2:]
    check(fine[0]<coarse[0] and min(fine[4:])>max(coarse[4:]) and coarse[4]==coarse[5],'Lookup comparison')
    h=a['source']['lookup']['8Known']['sizes']
    common,onlyb,onlyw,miss=a['overlap']['8Guess']
    j=coarse[0]+common
    out['lookup']+=f"""

Across 60 workplaces with two desks each, grouping reduces desk-specific headings from {n(60*2*15)} to {n(60*2*8)} while retaining {n(60*2*15)} current card assignments. With supplied topics, the eight-heading lookup returned {h['2']} sets of two, {h['3']} of three and {h['4']} of four, for {n(lookup[1][1]-lookup[0][1])} extra candidate slots. With estimated topics it led direct lookup by {coarse[0]-fine[0]} hits, but the fifteen-heading index led ranked search by {fine[4]-coarse[4]} and {fine[5]-coarse[5]}.

**Equal totals can hide different questions.** The two eight-heading rankers with estimated topics shared {j} successes out of {coarse[4]} each. The archive reports zero direct-only hits against either ranker. Given that inclusion, the {coarse[0]} direct hits lie inside the shared set. The rankers recovered {common+onlyb+onlyw} distinct additional questions, with {common} recovered by both, {onlyb} by base alone and {onlyw} by weighted alone. The fill controls added {coarse[2]-coarse[0]} or {coarse[3]-coarse[0]} hits. Their overlap with ranked gains is unknown."""
    out['merges']=table(['Merged pair','Base, lost / gained at four','Weighted, lost / gained at four','Net loss at six, base / weighted'],
                        ['Meaning + Knowledge','Decision + Action','Capability + System'],
                        [[pair(r[:2]),pair(r[2:4]),pair(r[4:])] for r in merges])
    d=merges[1]
    check(d[2]==d[3]>0 and len(a['system'][4])==14 and a['losses'][4]==103 and
          all(min(r[0]-r[1],r[2]-r[3])<=0 for r in merges[:2]) and merges[2][4]<0<merges[2][5],'Illustrations')
    coasked={tuple(sorted((i,(i+d)%15))) for i in range(15) for d in (1,-1,2,5)}
    out['merges']+=f"""

Only {len(coasked)} pairs occur together as topics. Of {len(roles)*(len(roles)-1)//2} mergers, {a['losses'][4]} reduced hits under both rankings at four cards. At six, {a['losses'][6]} reduced hits under both and {a['gains'][6]} increased them under both. The weighted Decision + Action tie exchanged {d[2]} successes for {d[3]} others.

All {len(a['system'][4])} mergers involving System reduced hits under both rankings at four cards. At six, {len(a['system'][6])} did. The exceptions were Reality + System (net losses 0 and 1) and Capability + System ({merges[2][4]} and {merges[2][5]})."""
    out['duty']=table(['Test',f'Ordered pairs out of {n(512**2)}'],
                      ['Each duty has a provider in each shift','Each shift admits a full assignment',
                       'The same assignment works on both shifts'],[[n(x)] for x, in duty])
    out['duty']+=f"""

Requiring continuity rules out {n(duty[1][0]-duty[2][0])} pairs that permit a full assignment on each shift separately."""
    return out

def compare(rows,a,note):
    expected=blocks(rows,a)
    found=re.findall(r'<!-- (\w+) -->\n(.*?)\n<!-- end -->',note,re.S)
    check([k for k,_ in found]==list(expected) and note.count('<!--')==10,'Note sections')
    for key,body in found:
        check(expected[key]==body,'Check table, headings and linked text in '+key)
    check(sum(line.startswith('|') for line in note.splitlines())==sum(len(t)+2 for t in rows),'Unexpected table')
    return sum(map(len,rows))

if __name__=='__main__':
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--ranks',type=Path,help='Exact public CSV at the linked revision')
    arg.add_argument('--controls',action='store_true',help='Show the 27 local B methods')
    arg.add_argument('--pools',action='store_true',help='Show six methods across both pool series')
    opts=arg.parse_args()
    integrity()
    rows,a=calculate(ranks=opts.ranks)
    count=compare(rows,a,(D/'NOTE_EN.md').read_text(encoding='utf-8'))
    print('Five tables and linked text matched.',count,'data rows.')
    print('Public A8 ranks:', 'verified for CEF15, PKAF4 and text.' if opts.ranks else 'optional file omitted. Used packaged counts.')
    print('Aggregate and reported inputs only. No private retrieval rerun.')
    if opts.controls or opts.pools:
        print('Pool,method,base4,base6,weighted4,weighted6')
        def show(pool,methods):
            for key,nums in methods.items():print(pool,key,*nums,sep=',')
        if opts.controls:show('B32',a['panel'])
        if opts.pools:
            for k,methods in a['grid'].items():show(k,methods)
    else:
        for section in blocks(rows,a).values():print('\n'+section)

