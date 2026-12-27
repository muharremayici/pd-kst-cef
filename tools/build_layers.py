"""Regenerate the two public views of the layer catalogue. Python 3.9+, standard library."""
from pathlib import Path
from html import escape as h
import json,re,sys,csv,hashlib

base=Path(__file__).resolve().parents[1]
folder=base/'docs/layers'
d=json.loads((folder/'catalog.json').read_text(encoding='utf-8'))
ex=d.get('example')
L,R,M=d['layers'],d['roles'],d['elements']
gh,web=d['github'],d['web']
pdf=d['companion']+'.pdf'
tfile='PD-KST_Theory_'+d['theory'].replace('.','_')+'.pdf'
theory=base/'reader/manuscript'/tfile.replace('.pdf','.md')
registry=base/'docs/pd-ksrm/data/pdksrm_architectural_mapping_registry_v1_0.json'
def require(ok,why):
 if not ok: raise ValueError(why)
eng=d['engineering']
ef=folder.parent/'erm'
ec=next(l for l in L if l['id']=='engineering')
ed=eng['edition']
def asset_hash(file):
 return hashlib.sha256((ef/file).read_bytes()).hexdigest()
basis={r['version']:r['sha256'] for r in d['reading_basis'] if r['layer']=='engineering'}
require(basis['editorial '+ed]==asset_hash(eng['stem']+'.md'),'engineering reader')
require(eng['public_model_sha256']==asset_hash('contracts/ERM_Reference_Model_EDITORIAL_v1_0.md'),'engineering source')
require(ec['url']=='../erm/index.html' and ec['access']==eng['status'] and ed in ec['version'],'engineering entry')
with (ef/'data/roles.csv').open(encoding='utf-8',newline='') as f:
 erows=list(csv.DictReader(f))
require([(a['id'],a['name'],a['engineering'],a['section']) for a in R]==[(a['role_id'],a['role'],a['engineering'],a['theory_section']) for a in erows],'engineering role mapping')
with (ef/'data/dependencies.csv').open(encoding='utf-8',newline='') as f:
 deps=list(csv.DictReader(f))
require([tuple(r['edge'][k] for k in ('id','source','target','left','right')) for r in R]==[tuple(r[k] for k in ('id','source','target','parent_left','parent_right')) for r in deps],'engineering dependency mapping')
etext=(ef/'index.html').read_text(encoding='utf-8')
require(all(('id="role-'+r['id']+'"') in etext and ('../layers/index.html#role-'+r['id']+'"') in etext for r in R),'ERM role anchors')
sd=d['software']
sc=next(l for l in L if l['id']=='software')
sv=sd['edition']
sf=folder.parent/'sedm'
sp={r['version']:r['sha256'] for r in d['reading_basis'] if r['layer']=='software'}
require(sp['editorial '+sv]==hashlib.sha256((sf/(sd['stem']+'.md')).read_bytes()).hexdigest(),'software reading')
require(sp['v1.0']==hashlib.sha256((sf/'contracts/SEDM_FULL_SPECIFICATION_v1_0.md').read_bytes()).hexdigest(),'software contract')
require(sc['url']=='../sedm/index.html' and sc['access']==sd['status'] and sv in sc['version'],'software entry')
def table(name):
 with (sf/'data'/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
sr=table('roles.csv')
require([(r['id'],r['name'],r['software'],r['section']) for r in R]==[(r['role_id'],r['role'],r['software'],r['theory_section']) for r in sr],'software role mapping')
se=table('dependencies.csv')
require([tuple(r[k] for k in ('id','source','target','engineering_left','engineering_right')) for r in deps]==[tuple(r[k] for k in ('id','source','target','ERM left','ERM right')) for r in se],'software dependency mapping')
sa=table('architecture.csv')
with (ef/'data/architecture.csv').open(encoding='utf-8',newline='') as f:ea=list(csv.DictReader(f))
triples=lambda t:{(r['PD-KSRM'],r['ERM'],r['region'])for r in t}
require(triples(ea)==triples(sa) and len({r['SEDM']for r in sa})==len(sa)==19,'software responsibilities')
stext=(sf/'index.html').read_text(encoding='utf-8')
require(all(('id="role-'+r['id']+'"') in stext and ('../layers/index.html#role-'+r['id']+'"') in stext for r in R),'software anchors')
pa=d['product']
pc=next(l for l in L if l['id']=='family')
pv=pa['edition']
pf=folder.parent/'product-architecture'
pb={r['version']:r['sha256'] for r in d['reading_basis'] if r['layer']=='family'}
require(pb['editorial '+pv]==hashlib.sha256((pf/(pa['stem']+'.md')).read_bytes()).hexdigest(),'family reading')
require(pb['v1.0']==hashlib.sha256((pf/'contracts/SOFTWARE_PRODUCT_ARCHITECTURE_FULL_SPECIFICATION_v1_0.md').read_bytes()).hexdigest(),'family contract')
require(pc['url']=='../product-architecture/index.html' and pc['access']=='Optional · '+pa['status'] and pv in pc['version'] and pc['parent']=='software','optional product layer')
def family_table(name):
 with (pf/'data'/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
pr=family_table('roles.csv')
require([(r['id'],r['name'],r['family'],r['section']) for r in R]==[(r['role_id'],r['role'],r['family'],r['theory_section']) for r in pr],'product role mapping')
pe=family_table('dependencies.csv')
parent_keys=('id','source','target','SEDM left','SEDM right')
require([tuple(r[k] for k in parent_keys) for r in se]==[tuple(r[k] for k in parent_keys) for r in pe],'product dependency mapping')
ps=family_table('architecture.csv')
up=lambda t:{tuple(r[k] for k in ('PD-KSRM','ERM','SEDM','region'))for r in t}
require(up(sa)==up(ps) and len({r['product']for r in ps})==len(ps)==22,'family responsibilities')
require([sum(x['region']==key for x in ps)for key in ('knowledge_loop','model_zone','operational_zone')]==[7,6,9],'product inventory')
realizations={(r['SEDM'],r['product'])for r in ps}
require(all((row['SEDM '+side],row['product '+side]) in realizations for row in pe for side in ('left','right')),'product dependency examples')
require([int(r['Product v1.0 section']) for r in family_table('alignment.csv')]==list(range(1,30)),'section coverage')
ptext=(pf/'index.html').read_text(encoding='utf-8')
require(all(('id="role-'+r['id']+'"') in ptext and ('../layers/index.html#role-'+r['id']+'"') in ptext and ('../sedm/index.html#role-'+r['id']+'"') in ptext for r in R),'family anchors')
ss=d['specification']
cs=next(l for l in L if l['id']=='system')
vs=ss['edition']
fs=folder.parent/'system-specification'
sb={r['version']:r['sha256'] for r in d['reading_basis'] if r['layer']=='system'}
require(sb['editorial '+vs]==hashlib.sha256((fs/(ss['stem']+'.md')).read_bytes()).hexdigest(),'system reading')
require(sb['candidate v1.0']==hashlib.sha256((fs/'contracts/GENERIC_SYSTEM_SPECIFICATION_CONTRACT_v1_0.md').read_bytes()).hexdigest(),'generic candidate')
require(cs['url']=='../system-specification/index.html' and cs['access']==ss['status'] and vs in cs['version'] and cs['parent'] in ['software','family'],'system entry')
def local_table(name):
 with (fs/'data'/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
sr=local_table('roles.csv')
require([(r['id'],r['name'],r['system'],r['section'])for r in R]==[(r['role_id'],r['role'],r['system'],r['theory_section'])for r in sr],'system role mapping')
se=local_table('dependencies.csv')
cols=('id','source','target','product left','product right')
require([[r[c]for c in cols]for r in pe]==[[r[c]for c in cols]for r in se],'system dependency mapping')
require([r['standing']for r in se]==['design only']*11+['excluded','excluded','open','design only'],'partial design')
require([int(r['G section']) for r in local_table('alignment.csv')]==list(range(1,16)),'generic sections')
require([r['criterion'] for r in local_table('acceptance.csv')]==['AC-1','AC-2','AC-3','AC-4'],'acceptance criteria')
stext=(fs/'index.html').read_text(encoding='utf-8')
require(all(('id="role-'+r['id']+'"') in stext and ('../layers/index.html#role-'+r['id']+'"') in stext and ('../product-architecture/index.html#role-'+r['id']+'"') in stext for r in R),'system anchors')
ir=d['runtime']
ic=next(l for l in L if l['id']=='implementation')
vi=ir['edition']
fi=folder.parent/'implementation-runtime'
ib={r['version']:r['sha256'] for r in d['reading_basis'] if r['layer']=='implementation'}
for title,path in [('editorial '+vi,ir['stem']+'.md'),('evidence reading v1.1','contracts/Evidence_contract_v1_1_reading.md'),('binding reading v1.1','contracts/Binding_contract_v1_1_reading.md')]:
 require(ib[title]==hashlib.sha256((fi/path).read_bytes()).hexdigest(),'implementation source '+title)
require(ic['url']=='../implementation-runtime/index.html' and ic['access']==ir['status'] and vi in ic['version'] and ic['parent']=='system','implementation entry')
def ir_table(name):
 with (fi/'data'/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
irrows=ir_table('roles.csv')
require([(r['id'],r['name'],r['implementation'],r['section'])for r in R]==[(r['role_id'],r['role'],r['implementation'],r['theory_section'])for r in irrows],'implementation role mapping')
def same_fields(parent,child,keys):
 return [[r[k]for k in keys]for r in parent]==[[r[k]for k in keys]for r in child]
require(same_fields(se,ir_table('dependencies.csv'),['id','source','target','from','to','standing']),'inherited dependency limits')
require([int(r['section'])for r in ir_table('alignment.csv')]==list(range(1,12)),'evidence sections')
for f in ('acceptance.csv','architecture.csv'):
 parent=local_table(f)
 require(same_fields(parent,ir_table(f),list(parent[0])),'station handoff '+f)
itext=(fi/'index.html').read_text(encoding='utf-8')
require(all(('id="role-'+r['id']+'"') in itext and ('../layers/index.html#role-'+r['id']+'"') in itext and ('../system-specification/index.html#role-'+r['id']+'"') in itext for r in R),'implementation anchors')
if ex: require(ex['layer']=='implementation' and ex['parent']=='family','example scope')
require(len(L)==len({x['id'] for x in L}) and L[0]['parent'] is None,'layer identities')
known=set()
for l in L:
 require(not known or l['parent'] in known,'missing or circular parent')
 known.add(l['id'])
require(len(R)==15 and [r['name'] for r in R]==re.findall(r'^## 5\.\d+ (\w+) — ',theory.read_text(encoding='utf-8'),re.M),'role order')
require(M==json.loads(registry.read_text(encoding='utf-8'))['pdksrm_elements'],'mapping differs from its source')
require(len(M)==17 and sum(len(m['cef_roles']) for m in M)==40,'mapping counts')
am=base/'reader/evidence/sources/amendments'
e=json.loads(next(am.glob('cef_edge_registry_v1_2*.json')).read_text(encoding='utf-8'))
require(d['other_relations']==e['candidate_relations'],'context or returns changed')
for i,r in enumerate(R):
 a=r['edge']
 require(r['id']==r['name'].lower() and r['section']==f'5.{i+1}','role identity')
 require((a['id'],a['source'].lower(),a['target'].lower())==tuple(e['canonical_spine'][i][k] for k in ('id','source','target')),'edge identity')
 for k,j in [('source','left'),('target','right')]:
  require(any(a[j]==m['element'] and a[k].lower() in m['cef_roles'] for m in M),'example endpoint')
require((folder.parent/'pd-ksrm'/pdf).is_file() and (folder.parent/tfile).is_file(),'missing manuscript')
def write(path,body):
 body=body.rstrip()+'\n'
 if '--check' in sys.argv:
  require(path.is_file() and path.read_text(encoding='utf-8')==body,'stale output '+str(path))
 else:
  path.write_bytes(body.encode('utf-8'))
def link(label,href,kind=''):
 return f'<a class="{kind}" href="{h(href,quote=True)}">{h(label)}</a>'
# Show current access without changing the historical PD-KSRM source table.
with (folder.parent/'pd-ksrm/data/sources.csv').open(encoding='utf-8',newline='') as f:
 historical={(r['source'],r['sha256']) for r in csv.DictReader(f)}
source_links=[]
source_md=[]
for key,label,source_folder in [('software','SEDM',sf),('family','Software Product Architecture',pf)]:
 record,=[r for r in d['reading_basis'] if r['layer']==key and r['version']=='v1.0']
 path=base/record['path']
 require(path.parent==source_folder/'contracts' and path.is_file(),'contract path '+key)
 digest=hashlib.sha256(path.read_bytes()).hexdigest()
 require(digest==record['sha256'] and (path.name,digest) in historical,'PD-KSRM source mismatch '+key)
 title=label+' '+record['version']
 ref=record['source_commit']
 require(re.fullmatch('[a-f0-9]{40}',ref),'source commit '+key)
 source_links.append(link(title,gh+'/blob/'+ref+'/'+record['path']))
 source_md.append('['+title+']('+record['path']+')')
access_note='Both texts match the checksums in the original PD-KSRM source list. Their headings predate approval.'
# O1 uses the existing seven entries. It has no parent role or layer of its own.
import runpy
worked=d['worked_example']
require(worked['id']=='O1' and worked['path']=='docs/layers/o1','O1 path')
require(worked['layers']==[x['id'] for x in L] and len(L)==7,'O1 reading order')
runpy.run_path(str(base/'tools'/'build_o1.py'))['build'](d, '--check' in sys.argv)
case_url=web+'/layers/o1/'
case_label='O1 · '+worked['title']
case_md=f"[{case_label}]({case_url}) · [Records and replay]({worked['path']}/README.md)"
def names(r):
 return [m for m in M if r['id'] in m['cef_roles']]
def artwork():
 parts=[];md=[]
 for i,l in enumerate(L):
  term=l['name'];p=next((x['name'] for x in L if x['id']==l['parent']),'')
  href=l['url']
  if l['id']=='reference':href='../pd-ksrm/index.html'
  if l['id']=='theory':href='../paper.html'
  name=link(term,href) if href else h(term)
  label='Realizes obligations of ' if l['kind']=='evidence' else 'Specializes '
  if l['kind']=='reference':label='Realizes '
  title=h(label+p if i else 'Explanatory foundation')
  if l['id']=='system':title='Inherits SEDM directly or through an intermediate model'
  example_link=('<p>'+link('Program example · '+ex['title'],'#program-example')+'</p>') if ex and l['id']==ex['layer'] else ''
  parts.append(f'''<li class="level {l['kind']}"><span class="ord">{i+1:02d}</span>
   <div><small>{h(l['scope'])}</small><h3>{name}</h3><span>{h(l['version'])}</span></div>
   <div><b>{title}</b><p>{h(l['description'])}</p>{example_link}</div><strong>{h(l['access'])}</strong></li>''')
  target='docs/implementation-runtime/README.md' if l['id']=='implementation' else 'docs/system-specification/README.md' if l['id']=='system' else 'docs/product-architecture/README.md' if l['id']=='family' else 'docs/sedm/README.md' if l['id']=='software' else 'docs/erm/README.md' if l['id']=='engineering' else 'docs/pd-ksrm/README.md' if l['id']=='reference' else l['url']
  name=f'[{term}]({target})' if target else term
  if ex and l['id']==ex['layer']:name+=f" · [Example — {ex['title']}]({ex['repository']})"
  md.append(f"| {name} | {l['version']} | {title} | {l['access']} |")
 return '\n'.join(parts),'\n'.join(md)
def cards():
 jumps=[];views=[];md=[]
 labels={'strong_direct':'direct','strong_realization':'realization','candidate_many_to_many':'candidate'}
 for i,r in enumerate(R,1):
  a=r['edge'];n=r['name'];s=f"{i:02d}";id='role-'+r['id']
  tw='../index.html#role-map?role='+str(i)
  jumps.append(f'<a href="#{id}"><small>{s}</small> {h(n)}</a>')
  names0=names(r)
  els=', '.join(y['element'] for y in names0)
  elemhtml=''.join('<li>'+h(y['element'])+' <small>'+labels[y['authority']]+'</small></li>' for y in names0)
  rows=''.join('<dt>'+h(x['name'])+'</dt><dd>'+h(r[x['id']])+'</dd>' for x in L if x['id'] in ('engineering','software','family','system','implementation'))
  md.append(f"| [{n}]({web}/layers/#{id}) | {els} | [{r['engineering']}](docs/erm/README.md#{id}) | [{r['software']}](docs/sedm/README.md#{id}) | [{r['family']}](docs/product-architecture/README.md#{id}) | [{r['system']}](docs/system-specification/README.md#{id}) | [{r['implementation']}](docs/implementation-runtime/README.md#{id}) |")
  peer=link('Theory §'+r['section'],'../'+tfile+'#page='+str(r['theory_page']))
  views.append(f'''<article class="trace" id="{id}" tabindex="-1">
  <div class="rolehead"><div><small>CEF · {s} / 15</small><h3>{h(n)}</h3><p>{h(r['meaning'])}</p></div>
  <div>{peer} · {link('ERM',ec['url']+'#'+id)} · {link('SEDM',sc['url']+'#'+id)} · {link('Product',pc['url']+'#'+id)} · {link('System spec',cs['url']+'#'+id)} · {link('Runtime',ic['url']+'#'+id)} · {link('CEF map',tw)} · {link('All roles','#trace')}</div></div>
  <div class="maprow"><div><b>PD-KSRM associations</b><ul class="tags">{elemhtml}</ul>
  <p>{link('Mapping registry','../pd-ksrm/index.html#p20')}</p></div>
  <dl>{rows}</dl></div>
  <div class="next"><small>{a['id']} · {h(a['source'])} → {h(a['target'])}</small>
  <p><b>{h(a['left'])} → {h(a['right'])}</b> · {h(a['check'])}</p><p>Possible error — {h(a['limit'])}</p>
  {link('Follow '+a['target'],'#role-'+a['target'].lower())} · {link('Worked dependency','../pd-ksrm/index.html#p'+('21' if i<=8 else '22'))}</div></article>''')
 return ''.join(jumps),'\n'.join(views),'\n'.join(md)
parts,md=artwork()
jumps,views,mdroles=cards()
guide='PD-KST explains how a system uses knowledge to pursue an aim. CEF identifies the functions and their dependencies. The reference architecture makes its responsibilities explicit. A domain can specialize them through zero or more intermediate models before a system specification identifies actual providers. Implementation and operational records show what those providers did.'
note=f"The role examples below are editorial readings of ERM {ed} ({eng['status'].lower()}), SEDM {sv} ({sd['status'].lower()}) and Software Product Architecture {pv} ({pa['status'].lower()}), interpreted with the current paper. The last two columns concern the reporting service. The System spec and Runtime links follow the same role in the Bench A case. Both evidence contracts are editorial readings. The generic contract retains its candidate status. Separate entries in the catalogue identify the reading versions and the approved contracts. This map makes no claim that the downstream texts have completed alignment or that a provider executed a duty."
example_html=f'''<div class="example" id="program-example"><small>One program example · Implementation layer</small><h3>{h(ex['title'])}</h3>
<p>{h(ex['description'])}</p><p>In this example, the system specification {h(ex['specification'])} names the software product architecture as its parent.</p>
<div class="booklinks">{link('GitHub · '+ex['title'],ex['repository'])}{link('Reviewed snapshot · '+ex['version'],ex['url'])}{link('Evidence limits in §14','../pd-ksrm/index.html#p15')}</div></div>
''' if ex else ''
example_md=f'''### One program example at the implementation layer

[{ex['title']} on GitHub]({ex['repository']}) · [Reviewed snapshot · {ex['version']}]({ex['url']}) · {ex['description']} The associated system specification {ex['specification']} names Software Product Architecture as its immediate parent.

''' if ex else ''
article=f'''<section class="intro" id="layers"><small>PD-KST · Architecture guide</small><h1>From theory to <em>practice</em></h1>
<p>{guide}</p><div class="buttons">{link('Trace a role','#trace','primary')}{link('Check the evidence','evidence/index.html')}{link('Follow one order · O1','#order-o1')}{link('Read PD-KSRM','../pd-ksrm/index.html')}{link('Read ERM',ec['url'])}{link('Read SEDM',sc['url'])}{link('Product architecture',pc['url'])}{link('System specification',cs['url'])}{link('Implementation and runtime',ic['url'])}{link('Theory '+d['theory'],L[0]['url'])}</div></section>
<section class="band"><small>01 / Structure</small><h2>One engineering branch</h2>
<p>{h(d['scope'])} Access labels describe what this collection includes. Separate model versions preserve the history of each layer.</p>
<div class="paths"><b>Two paths to a system specification</b><p>Direct · SEDM → System specification</p><p>Family · SEDM → Software Product Architecture → System specification</p>{link('Compare both routes',pc['url']+'#p3')}
<p id="source-texts"><b>Full specifications</b> · {' · '.join(source_links)}</p>
<p>{h(access_note)}</p></div>
<ol class="levels">{parts}</ol>
<div class="paths" id="order-o1"><b>Worked example · O1 · v{worked['edition']}</b>
<p>{link(case_label,'o1/index.html')} Compare four fictional histories of one order across these seven layers. Separate the use of a reply from the duty to hold it and the later incident response.</p></div>
{example_html}
<div class="paths" id="evidence-guide"><b>Evidence across layers</b>
<p>{link("Compare four judgments","evidence/index.html#s3")} in a fictional order and a first-party application. {link("Follow the fifteen dependencies","evidence/index.html#s4")} or {link("continue beyond the investigation choice","evidence/index.html#s5")} in a separate fictional exercise.</p></div>
<aside><b>What runs across these layers?</b> Research and evidence inform the theory. Boundary analysis tests which system is in view. Conformance asks what a specialization preserves. Governance and evidence checks apply wherever the claim requires them. These activities do not add steps to the chain.</aside></section>
<section class="band" id="trace"><small>02 / A role across layers</small><h2>Choose a function</h2><p>Select a role to follow it into a design and inspect its outgoing dependency. Multiple elements may support the same role. A candidate association is an editorial proposal. Evidence strength requires a separate check. Read the last two entries as design and inspection examples for a fictional reporting service.</p>
<div class="jump">{jumps}</div>
<details><summary>Sources and limits</summary><p>{note}</p><p>{link('Source catalogue','catalog.json')} · {link('Checks and sources','../pd-ksrm/index.html#sources')}</p></details>
<p class="hint">For a concrete contrast, compare {link('Learning','#role-learning')} with {link('Capability','#role-capability')}. The service may retain a rule after access disappears.</p>{views}</section>
<div class="buttons">{link('Return to the map','#layers')}{link('Open the companion','../pd-ksrm/index.html','primary')}</div>'''
template=(base/'tools/layers.template.html').read_text(encoding='utf-8')
write(folder/'index.html',template.replace('<!-- CONTENT -->',article))
write(base/'LAYERS.md',f"""# From theory to practice

[Open the layer map]({web}/layers/) · [PD-KSRM companion](docs/pd-ksrm/README.md) · [ERM {ed}](docs/erm/README.md) · [SEDM {sv}](docs/sedm/README.md) · [Product architecture {pv}](docs/product-architecture/README.md) · [System specification {vs}](docs/system-specification/README.md) · [Implementation and runtime {vi}](docs/implementation-runtime/README.md) · [Theory {d['theory']}]({L[0]['url']})

{guide}

**Worked example** · {case_md}

**Evidence across layers** · [Methods and four judgments](docs/layers/evidence/README.md) · [First-party application](docs/layers/evidence/application.md) · [After C · fictional continuation](docs/layers/evidence/after-c/README.md)

## One engineering branch

| Layer | Version | Relationship | Access in this collection |
|---|---|---|---|
{md}

The governed capability evolution view covers part of ERM. A product family is optional. This path illustrates one such choice. Research, boundary analysis, conformance and governance cut across the chain.

**Full specifications** · {' · '.join(source_md)}

{access_note}

{example_md}
## Trace the fifteen functions

{note}

| CEF | PD-KSRM | Engineering | Software | Product family | System specification | Implementation evidence |
|---|---|---|---|---|---|---|
{mdroles}

## Maintain this map

Edit [catalog.json](docs/layers/catalog.json) and run `python3 tools/build_layers.py`. Verify generated outputs with `python3 tools/build_layers.py --check`. Keep the scope of any view, each parent version and the status of each text distinct. Only add an access link when its target exists. The catalogue controls these navigation views. Each cited manuscript governs its own content.
""")
def marked(p,body):
 start='<!-- LAYERS:BEGIN -->';stop='<!-- LAYERS:END -->'
 t=p.read_text(encoding='utf-8')
 require(t.count(start)==t.count(stop)==1,'navigation markers')
 write(p,t.split(start)[0]+start+'\n'+body+'\n'+stop+t.split(stop)[1])
example_readme=f"\n\n**Program example** · [{ex['title']}]({ex['repository']}) · [Reviewed software snapshot]({ex['url']}) · [What the evidence covers]({web}/pd-ksrm/#p15)" if ex else ""
marked(base/'README.md',f"""## Follow the architecture

[All layers and 15 roles](LAYERS.md) · [Interactive guide]({web}/layers/) · [Evidence across seven layers](docs/layers/evidence/README.md) · [O1 worked example]({case_url}) · [PD-KSRM {d['edition']}](docs/pd-ksrm/README.md) · [Companion PDF](docs/pd-ksrm/{pdf}) · [ERM {ed} · {eng['status']}](docs/erm/README.md) · [SEDM {sv} · {sd['status']}](docs/sedm/README.md) · [Product architecture {pv} · {pa['status']}](docs/product-architecture/README.md) · [System specification {vs} · {ss['status']}](docs/system-specification/README.md) · [Implementation and runtime {vi} · {ir['status']}](docs/implementation-runtime/README.md)

PD-KST and its CEF core supply the theory. PD-KSRM organizes the architectural responsibilities. One engineering branch continues through ERM and SEDM. A system specification may inherit SEDM directly or use a product architecture. Each document keeps its own scope and version. The final layer asks which providers supplied evidence of actual work. The original [theory release]({L[0]['url']}) stays fixed.{example_readme}""")
marked(base/'docs/index.html',f''' <p><b>From theory to practice.</b> Explore the {link('layer map','layers/index.html','link')} or read the {link("PD-KSRM companion "+d["edition"],'pd-ksrm/index.html','link')}, {link('ERM '+ed,'erm/index.html','link')}, {link('SEDM '+sv,'sedm/index.html','link')}, the optional {link('product architecture','product-architecture/index.html','link')}, the {link('system specification','system-specification/index.html','link')} and {link('implementation evidence','implementation-runtime/index.html','link')} to see how a duty is assigned and checked. {link('Follow one order across the seven layers','layers/o1/index.html','link')}.</p>''')
marked(base/'docs/paper.html',f'''<p class="paperfoot">Related architecture · {link('PD-KSRM '+d['edition'],'pd-ksrm/index.html','link')} · {link('ERM '+ed,'erm/index.html','link')} · {link('SEDM '+sv,'sedm/index.html','link')} · {link('Product architecture','product-architecture/index.html','link')} · {link('System specification','system-specification/index.html','link')} · {link('Implementation and runtime','implementation-runtime/index.html','link')} · {link('All layers','layers/index.html','link')}</p>''')
runpy.run_path(str(base/'tools/build_evidence.py'))['build'](write)
print('Layer catalogue verified · 15 roles · 15 dependencies · 17 elements · 40 associations · ERM '+ed+' · SEDM '+sv+' · Product architecture '+pv+' · System specification '+vs+' · Implementation and runtime '+vi)
