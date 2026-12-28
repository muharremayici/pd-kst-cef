"""Cross-check the reading against the named public examples, without network access."""
from pathlib import Path
import csv
import json
from html.parser import HTMLParser

root=Path(__file__).resolve().parents[2]
layers=root/'docs/layers'
guide=layers/'evidence'
def load(p):
    return json.loads(p.read_text(encoding='utf-8'))
def need(ok,key):
    if not ok:
        raise ValueError(key)
def table(p):
    with p.open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))

class Reading(HTMLParser):
    def __init__(self):
        super().__init__()
        self.records=[]
        self.roles=[]
        self.labels=[]
        self.ids=[]
        self.refs=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            self.ids.append(a['id'])
        if a.get('href','').startswith('#'):
            self.refs.append(a['href'][1:])
        if tag=='details' and a.get('id','').startswith('E'):
            self.records.append(a.get('id'))
        if tag=='a' and '#role-' in a.get('href',''):
            self.roles.append(a['href'].split('#role-')[-1])
        if tag=='div' and a.get('class') in ('story','actual'):
            self.labels.append(a['class'])

cat=load(layers/'catalog.json')
q=load(guide/'guide.json')
m=load(guide/'method.json')
need(cat['worked_example']['edition']=='1.1' and cat['theory']=='v1.10.29','baseline')
need(cat['example']['version'].startswith('software v1.4.0'),'original program example')
need('v1.10.0' in m['program'] and 'v1.4.0' in m['program'],'program versions')
need(cat['layers'][4]['id']=='family' and 'Optional' in cat['layers'][4]['access'],'optional family')
need(list(q['questions'])==[f'E{n:02d}' for n in range(1,16)],'canonical dependencies')
need([x['id'] for x in q['judgments']]==['eligibility','maturity','conformance','compliance'],'judgments')
need(all(i['fiction'] and i['application'] and i['fiction']!=i['application']
         for i in [*q['judgments'],*q['questions'].values()]),'case readings')
v=Reading()
v.feed((guide/'index.html').read_text(encoding='utf-8'))
v.close()
need(len(set(v.ids))==len(v.ids) and set(v.refs)<=set(v.ids),'guide anchors')
need({'start','revision','reason','execution','learning','review','walk','sources',
      'timeline','contrasts','pairs','record',*(f's{i}' for i in range(6))}<=set(v.ids),'guide routes')
need(all(m[k].strip() for k in ('start','finding','revise','stop','control')),'essential fields')
need(all(a.strip() and b.strip() for a,b in m['worksheet']),'conditional questions')
need(all(j['title'] in m['worksheet'][3][1] for j in q['judgments']),'shared judgment names')
need(v.records==list(q['questions']) and v.roles==[x['id'] for x in cat['roles']],'role destinations')
need(v.labels==['story','actual']*19,'19 paired readings')
hist=load(layers/'o1/histories.json')['histories']['C']
need(hist['station']['use']==9 and hist['station']['grant']=='no','C use')
r=hist['evidence']
need([(r[k]['minute'],r[k]['state']) for k in ('W1','S1','F1','K1')]==
     [(8,'aware'),(8,'omitted'),(12,'filed'),(14,'received')],'C evidence')
need(r['F1']['subject']==r['K1']['subject']=='I4' and r['K1']['ref']=='F1','same incident')
need([i[0] for i in m['timeline']]==['09.05','09.08','09.09','09.10–09.11','09.12','09.14'],'times')
rows=[x for x in table(layers/'o1/results.csv') if x['history']=='C']
need([(x['use'],x['pre'],x['post']) for x in rows]==
     [('breach','failed','open')]*2+[('breach','failed','supported')]*2,'separate decisions')
expected=[('find-result','find-disposition'),('correct-attribution','seek-use'),
          ('restore-access','seek-execution'),('preserve-reserve','restore-access'),
          ('repair-join','credit-one'),('recover-first','bounded-repeat')]
rows=table(guide/'after-c/results.csv')
need(len(rows)==18 and [r['intervention'] for r in rows]==
     [v for a,b in expected for v in (a,b,a)],'contrasts')
need(hist['station']['opening']==5 and hist['station']['classification']==10 and
     r['I4']['minute']==11 and r['I4']['ref']=='U1' and r['W1']['ref']=='G1','incident timeline')
need(q['version']==load(root/'tools/evidence_source.json')['edition']['version'] and len(m['changed'])==6 and len(m['worksheet'])==4,'changed facts')
need([x['change']['path'] for x in load(guide/'after-c/cases.json')]==[
    ['result'],['decision','grounds',0],['jobs',0,'operators',0,'timely_access'],
    ['jobs',0,'operators',1,'authorized'],['jobs',0,'disposition','order'],
    ['jobs',0,'disposition']],'one fact per contrast')
need(rows[10]['E15']=='hold observed' and rows[10]['E14']=='no authorized route','effect vs authority')
need(rows[15]['E13']=='open' and rows[15]['job evidence']=='O21 missing / O22 matched','first opportunity')
need(all(key in m['bridgeIntro'] for key in ('M1','M2','M3')),'distinct application decisions')
for html in (guide/'index.html',guide/'application.html',guide/'after-c/index.html'):
    page=html.read_text(encoding='utf-8')
    need('href="index.html"' in page or 'href="../index.html"' in page,'return link')
    need(not any(part.split('"')[0].endswith('.md') for part in page.split('href="')[1:]
                 if not part.startswith('https://')), 'no local Markdown reading on Pages')
print('Evidence guide verified · two separate scopes · 4 judgments · 15 dependencies · 6 contrasts')
