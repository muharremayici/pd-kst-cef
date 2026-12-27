"""Generate the evidence guide and its repository reading, using the existing catalogue."""
import csv
import re
import json
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'docs/layers/evidence'

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def require(ok, label):
    if not ok:
        raise ValueError('Evidence guide: ' + label)

def render_note(write, source, destination, styles, supplement=False):
    """Render the restricted Markdown used in the two notes. Keep the sources readable."""
    home='../index.html' if supplement else 'index.html'
    links={'README.md':home,'../README.md':home,
           '../../o1/README.md':'../../o1/index.html','protocol.md':'#protocol'}
    inline_pattern=re.compile(r'\[([^\]]+)\]\(([^)]+)\)|\*\*(.+?)\*\*|`([^`]+)`')
    def inline(body):
        pieces=[]
        pos=0
        for match in inline_pattern.finditer(body):
            pieces.append(esc(body[pos:match.start()]))
            name,url,bold,code=match.groups()
            if url:
                href=links.get(url,url)
                require(href.startswith('https://') or href in links.values() or
                        href in ('cases.json','boundaries.json','results.csv'),href)
                pieces.append(f'<a href="{esc(href)}">{esc(name)}</a>')
            elif bold:
                pieces.append('<strong>'+esc(bold)+'</strong>')
            else:
                pieces.append('<code>'+esc(code)+'</code>')
            pos=match.end()
        return ''.join(pieces)+esc(body[pos:])
    def blocks(body):
        for block in body.strip().split('\n\n'):
            if block.startswith('## '):
                yield '<h2>'+esc(block[3:])+'</h2>'
            elif block.startswith('|'):
                table=[[cell.strip() for cell in line.strip('|').split('|')] for line in block.splitlines()]
                labels=table[0]
                require(all(s=='---' for s in table[1]) and len(labels)>1,'table header')
                yield '<div class="records">'
                for row in table[2:]:
                    require(len(row)==len(labels),'table cells')
                    tag=labels[0]+' ' if labels[0] in ('Case','Pair') else ''
                    yield '<article><h3>'+esc(tag)+inline(row[0])+'</h3><dl>'
                    for label,value in zip(labels[1:],row[1:]):
                        yield '<dt>'+esc(label)+'</dt><dd>'+inline(value)+'</dd>'
                    yield '</dl></article>'
                yield '</div>'
            else:
                require(not block.startswith(('#','- ','> ')),'note block')
                yield '<p>'+inline(block)+'</p>'
    title,version,body=source.read_text(encoding='utf-8').strip().split('\n\n',2)
    require(title.startswith('# '),'note heading')
    title=esc(title[2:])
    if supplement:
        styles=styles.replace('../../assets/','../../../assets/')
    out=['<!doctype html><html lang="en"><head><meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1">',
         f'<title>{title} · PD-KST / CEF</title><style>{styles}</style></head><body>',
         f'<header><b>PD-KST / CEF</b><a href="{home}">Evidence across seven layers</a></header>',
         f'<main class="reading"><div class="hero"><small>{esc(version)}</small><h1>{title}</h1></div>',
         *blocks(body)]
    if supplement:
        heading,body=(source.parent/'protocol.md').read_text(encoding='utf-8').split('\n\n',1)
        out.extend(['<h2 id="protocol">'+esc(heading[2:])+'</h2>', *blocks(body)])
    out.append(f'</main><footer><a href="{home}">Back to the guide</a></footer></body></html>')
    write(destination,'\n'.join(out))


def build(write, folder=FOLDER, language='en', translation=None):
    cat = read(FOLDER.parent / 'catalog.json')
    guide = read(FOLDER / 'guide.json')
    text = read(FOLDER / 'method.json')
    if translation:
        guide, text = translation
    labels = read(folder / 'labels.json')
    layers, roles = cat['layers'], cat['roles']
    with (ROOT/'docs/implementation-runtime/data/dependencies.csv').open(encoding='utf-8', newline='') as f:
        links = list(csv.DictReader(f))
    require(list(guide['layer_tasks']) == [x['id'] for x in layers], 'layer order')
    require([j['id'] for j in guide['judgments']] == ['eligibility','maturity','conformance','compliance'], 'four judgments')
    require([r['id'] for r in links] == list(guide['questions']), 'dependency order')
    require([r['standing'] for r in links] == ['design only']*11+['excluded','excluded','open','design only'], 'Bench A limits')
    require(len(text['transitions']) == len(text['scenarios']) == 6 and len(text['lenses']) == 4, 'scope')
    require(len(text['example']) == len(layers) == 7 and len(roles) == len(links) == 15, 'reading length')
    require(len(text['timeline']) == len(text['changed']) == 6 and len(text['distinctions']) == 3, 'case coverage')
    require(guide['basis']=='0d9927d3881c93237f4be365d743bebc0aaf367d', 'source revision')
    gh, web = cat['github'], cat['web']
    prefix = gh+'/blob/'+guide['basis']+'/'
    sources = 'reader/evidence/sources/'
    targets = [
        prefix+'reader/manuscript/PD-KST_Theory_v1_10_29.md',
        prefix+sources+'method/Boundary_Analysis_Methodology_EDITORIAL_v1_1.md',
        prefix+sources+'amendments/BOUNDARY_ANALYSIS_EVALUATOR_HANDBOOK_v1_1_CORRECTION_CANDIDATE.md',
        prefix+sources+'amendments/PUBLICATION_CORRECTIONS_v1_3_3.md',
        prefix+'docs/erm/contracts/CROSS_CUTTING_AGENCY_AUTHORITY_ACCOUNTABILITY_CONTRACT_v1_0.md',
        prefix+'docs/implementation-runtime/data/dependencies.csv',
        prefix+'docs/layers/o1/README.md',
        gh+'/tree/'+cat['worked_example']['source_commit'],
        cat['example']['url'],
        'https://github.com/muharremayici/nexora-sage/tree/aaecfa6abb9c774009a6a19a6da0967c8a332ba4'
    ]
    require(len(targets)==len(labels['refs']), 'reference count')
    for target in targets:
        if target.startswith(prefix):
            require((ROOT/target[len(prefix):]).is_file(),target)
    def anchor(title,url):
        return f'<a href="{esc(url,quote=True)}">{esc(title)}</a>'
    def mlink(title,url):
        return f'[{title}]({url})'
    def section(i):
        title=labels['nav'][i]
        md.extend(['', '## '+title, ''])
        return f'<section id="s{i}"><small>0{i+1} / 06</small><h2>{esc(title)}</h2>'
    def par(key):
        md.extend([text[key],''])
        return '<p>'+esc(text[key])+'</p>'
    def cards(key,kind):
        values=text[key]
        for k,v in values:
            md.extend([f'**{k}** · {v}',''])
        return f'<div class="{kind}">'+''.join(f'<div><h3>{esc(k)}</h3>{esc(v)}</div>' for k,v in values)+'</div>'
    def pair(item):
        return '<div class="two">'+''.join(f'<div class="{style}"><b>{esc(labels[k])}</b>{esc(item[k])}</div>' for k,style in [('fiction','story'),('application','actual')])+'</div>'
    def pair_md(name,item):
        md.append('| '+' | '.join([name,item['fiction'],item['application']])+' |')
    def start_table(left):
        md.extend(['| '+left+' | '+labels['fiction']+' | '+labels['application']+' |','|---|---|---|'])
    html_title = esc(text['title'])
    md=['# '+text['title'],'',labels['edition'],'',text['lede'],'','[Layer map](../../../LAYERS.md) · [O1](../o1/README.md) · [Application note](application.md) · [Fictional continuation](after-c/README.md)','']
    style=(ROOT/'tools/evidence.css').read_text(encoding='utf-8')
    font=''.join('@font-face{font-family:'+fam+';src:url(../../assets/'+name+'.ttf);font-weight:'+weight+';font-display:swap}' for fam,name,weight in [('DM','DMSans_400Regular','400'),('DM','DMSans_700Bold','700'),('Lora','Lora_400Regular','400'),('Mono','DMMono_400Regular','400')]) if language=='en' else ''
    home = web+'/layers/' if translation else '../index.html'
    original = web+'/layers/o1/' if translation else '../o1/index.html'
    out=[f'<!doctype html><html lang="{language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{html_title} · PD-KST / CEF</title><style>{font}{style}</style></head><body>',
         f'<header><b>{esc(labels["edition"])}</b>{anchor(labels["home"],home)}</header><main><div class="hero"><small>PD-KST / CEF · {cat["theory"]}</small><h1>{html_title}</h1><p>{esc(text["lede"])}</p></div>',
         '<nav>'+''.join(anchor(t,f'#s{i}') for i,t in enumerate(labels['nav']))+'</nav>']
    out+=[section(0),par('scope'),par('exampleNote'),'<ol class="stack">']
    md.extend(['| Layer | Responsibility |','|---|---|'])
    pages=['paper.html']+[x+'/index.html' for x in ('pd-ksrm','erm','sedm','product-architecture','system-specification','implementation-runtime')]
    for i,(l,path) in enumerate(zip(layers,pages),1):
        url=(web+'/' if translation else '../../')+path
        task=guide['layer_tasks'][l['id']]
        version=l['version'].replace(' · reading ',' · '+text['versionWord']+' ')
        if translation:
            version=version.replace('Generic candidate ','Genel aday ').replace('Evidence contracts ','Kanıt sözleşmeleri ')
        out.append(f'<li><span class="num">0{i}</span><div><b>{anchor(l["name"],url)}</b><span class="v">{esc(version)}</span></div><p>{esc(task)}</p></li>')
        md.append(f'| {mlink(l["name"],web+"/"+path)} · {version} | {task} |')
    md.append('')
    out+=['</ol><div class="note">',par('program'),'</div><details id="walk"><summary>'+esc(text['bridgeTitle'])+'</summary>','<ol class="stack">']
    md.extend(['### '+text['bridgeTitle'],''])
    out.insert(-1,par('bridgeIntro'))
    for i,(l,v) in enumerate(zip(layers,text['example']),1):
        out.append(f'<li><span class="num">0{i}</span><b>{esc(l["name"])}</b><p>{esc(v)}</p></li>')
        md.append(f'{i}. **{l["name"]}** · {v}')
    md+=['','### '+text['upTitle'],'']
    out+=['</ol></details><div class="note"><h3>'+esc(text['upTitle'])+'</h3>',par('up'),'</div></section>',section(1),cards('lenses','two'),par('history'),par('owner'),'<div class="note">',par('witness'),'</div>','</section>',section(2),par('separation'),'<ol class="stops">']
    for time,code,body in text['timeline']:
        out.append(f'<li><span class="time">{esc(time)}</span><strong>{esc(code)}</strong>{esc(body)}</li>')
        md.append(f'- {time} · **{code}** · {body}')
    md.append('')
    out+=['</ol>',par('cutoff'),cards('distinctions','three'),anchor(labels['o1'],original),'</section>',section(3)]
    start_table(labels['nav'][3])
    for j in guide['judgments']:
        out.extend([f'<h3>{esc(j["title"])}</h3>',pair(j)])
        pair_md(j['title'],j)
    md.extend(['','### '+text['recordTitle'],''])
    out+=['<aside class="note"><h3>'+esc(text['recordTitle'])+'</h3>',par('record'),par('follow'),'</aside>']
    if not translation:
        md.extend(['[Application note and limits](application.md)',''])
        out.append('<p class="more">'+anchor('Application note and limits', 'application.html')+'</p>')
    out+=['</section>',section(4),par('limits'),
          '<div class="line" hidden id="controls"><button id="expand">'+labels['expand']+'</button><button id="collapse">'+labels['collapse']+'</button><button id="later">E12–E15</button></div><div class="trace">']
    start_table(labels['nav'][4])
    for role,edge in zip(roles,links):
        eid=edge['id']
        q=guide['questions'][eid]
        require(q['function']==role['name']==edge['source'] and role['edge']['target']==edge['target'],eid)
        title=eid+' · '+edge['source']+' → '+edge['target']
        target=home+'#role-'+role['id']
        out.append(f'<details id="{eid}"><summary>{esc(title)}<span>{esc(q["question"])}</span></summary>{pair(q)}<p>{esc(labels["standing"])} · {esc(labels[edge["standing"]])}</p>'+anchor(labels['see']+' · §'+role['section'],target)+'</details>')
        pair_md(mlink(title,web+'/layers/#role-'+role['id'])+' · '+q['question']+' · Bench A, '+edge['standing'],q)
    out+=['</div></section>',section(5),par('after'),par('when'),'<ol class="contrasts">']
    md+=['| # | Initial intervention | Changed record | New decision |','|---|---|---|---|']
    for i,(before,after) in enumerate(text['transitions'],1):
        scene=text['scenarios'][i-1]
        fact=text['changed'][i-1]
        out.append(f'<li><h3>{i} · {esc(scene)}</h3><div class="three">')
        for label,message in [('initial',before),('fact',fact),('change',after)]:
            out.append(f'<div><b>{esc(labels[label])}</b>{esc(message)}</div>')
        out.append('</div></li>')
        md.append(f'| {i} | **{scene}** · {before} | {fact} | {after} |')
    md.append('')
    out+=['</ol>',par('boundary')]
    if not translation:
        out.append('<p class="more">'+anchor('Read the six contrasts', 'after-c/index.html')+' · '+anchor('Decision table (CSV)', 'after-c/results.csv')+'</p>')
        md.extend(['[Read the six contrasts](after-c/README.md) · [Decision table (CSV)](after-c/results.csv)',''])
    md.extend(['### '+text['worksheetTitle'],''])
    out+=['<aside class="worksheet"><h3>'+esc(text['worksheetTitle'])+'</h3>',cards('worksheet','two'),'</aside>']
    md.extend(['## Sources and replay',''])
    out+=['</section><section id="sources"><h2>'+labels['sources']+'</h2>',par('replay'),'<ul class="links">']
    md.extend(['From the repository root, run `python3 -B tools/verify.py` with Python 3.12. To replay only the continuation, run `python3 -B docs/layers/evidence/after-c/check.py`. The reading uses [method.json](method.json), [guide.json](guide.json) and [labels.json](labels.json). The catalogue supplies layer and role identities.',''])
    for name,url in zip(labels['refs'],targets):
        out.append('<li>'+anchor(name,url)+'</li>')
        md.append('- '+mlink(name,url))
    out+=['</ul></section></main><footer><b>PD-KST / CEF</b>'+anchor(labels['top'],'#s0')+'</footer>','''<script>
const el=id=>document.getElementById(id), rows=Array.from(document.querySelectorAll('.trace details'));
function openRows(n){rows.forEach((r,i)=>r.open=i>=n)}
el('controls').hidden=false;
el('expand').onclick=()=>openRows(0);
el('collapse').onclick=()=>openRows(rows.length);
el('later').onclick=()=>{openRows(11);el('E12').querySelector('summary').focus();el('E12').scrollIntoView()};
function follow(){const target=el(location.hash.slice(1));if(rows.includes(target)||target===el('walk'))target.open=true}
window.addEventListener('hashchange',follow);follow();
let before=[];window.onbeforeprint=()=>{before=rows.map(r=>r.open);before.push(el('walk').open);el('walk').open=true;openRows(0)};
window.onafterprint=()=>{el('walk').open=!!before.pop();rows.forEach((r,i)=>r.open=!!before[i])};
</script></body></html>''']
    write(folder/'index.html','\n'.join(out))
    if not translation:
        render_note(write,folder/'application.md',folder/'application.html',font+style)
        render_note(write,folder/'after-c/README.md',folder/'after-c/index.html',font+style,True)
        write(folder/'README.md','\n'.join(md))
