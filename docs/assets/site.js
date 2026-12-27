'use strict';
(()=>{
const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];
const data=JSON.parse($('#data').textContent);
function bind(sel,fn){all(sel).forEach(b=>b.addEventListener('click',e=>fn(b,e)))}
function closeMenu(){ $('#menu').classList.remove('open'); $('#mobile').setAttribute('aria-expanded','false') }
bind('#mobile',b=>b.setAttribute('aria-expanded',$('#menu').classList.toggle('open')));
bind('#menu a,.brand',closeMenu);
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeMenu()});
document.addEventListener('click',e=>{if(!e.target.closest('.mast'))closeMenu()});
let role=12,rank='weighted',cards=6,current=19;
const review=document.querySelector('[data-review]');
const local=!!review||location.protocol==='file:'||['localhost','127.0.0.1','[::1]'].includes(location.hostname);
const cleanNumber=(value,max,fallback)=>/^\d+$/.test(value)&&Number(value)>=1&&Number(value)<=max?Number(value):fallback;
const viewHash=section=>'#'+section+'?'+new URLSearchParams({role:role+1,record:current+1,rank,cards});
function remember(section){
 const hash=viewHash(section);
 if(location.hash===hash)return;
 try{history.replaceState(null,'',hash)}catch{location.replace(hash)}
}
function updateRole(n,manual=false){
 role=(n+15)%15;
 all('.role-list [data-role]').forEach(x=>x.setAttribute('aria-pressed',+x.dataset.role===role));
 all('.orb-point').forEach(x=>x.setAttribute('aria-current',+x.dataset.role===role));
 all('.role-view').forEach(x=>x.hidden=+x.dataset.index!==role);
 if(manual)remember('role-map');
}
bind('[data-role]',(b,e)=>{
 e.preventDefault();updateRole(+b.dataset.role,true);
 if(b.closest('.orbit')){
  const btn=$('.role-list [aria-pressed="true"]');
  btn.focus({preventScroll:true});
  $(window.innerWidth<=900?'.role-detail':'#role-map').scrollIntoView({block:'center'});
 }else if(window.innerWidth<=900&&$('.role-detail').getBoundingClientRect().bottom>innerHeight)$('.role-detail').scrollIntoView({block:'center'});
});
bind('.home-role',()=>{
 updateRole(0,true);
 const btn=$('.role-list [aria-pressed="true"]');
 btn.focus({preventScroll:true});
 $(window.innerWidth<=900?'.role-detail':'#role-map').scrollIntoView({block:'center'});
});
bind('[data-step]',b=>updateRole(role+Number(b.dataset.step),true));
const mat=$('#matrix'),rows=data.rows,verdicts={pass:'Linked',gap:'Gap between checks',fail:'Local check failed'};
const cells=rows.map(([x,r,u,v],i)=>{
 const b=document.createElement('button');
 b.type='button';b.className='cell '+v; b.title='Record '+(i+1)+' · '+verdicts[v];b.setAttribute('aria-label',b.title);
 b.addEventListener('click',()=>select(i)); mat.append(b);return b
});
function select(index,manual=true){
 current=index;
 const [x,r,u,v]=rows[current];
 cells.forEach((b,j)=>{b.setAttribute('aria-pressed',j===current);b.tabIndex=j===current?0:-1});
 $('#number').value=String(index+1);
 $('#prevrec').disabled=index===0;$('#nextrec').disabled=index===rows.length-1;
 const links=r.split(' '),good=links.filter(k=>x.includes(k[0])&&u.includes(k[1]));
 const remap=[...u].map(c=>c==='P'?'Q':'P').sort().join('');
 const changed=links.some(k=>x.includes(k[0])&&remap.includes(k[1]));
 const effect=changed?(good.length?'a link remains visible':'a link appears'):(good.length?'the link disappears':'no link appears');
 $('#swapped').textContent='Record '+(index+1)+' · The later log now shows '+[...remap].join(' and ')+'. With the original labels on the earlier record, '+effect+'.';
 const fmt=k=>k[0]+' → '+k[1];
 $('#case-id').textContent='Record '+(index+1)+' / 135';
 $('#cx').textContent=[...x].join(', ');$('#cu').textContent=[...u].join(', ');
 $('#cr').textContent=links.map(fmt).join(' · ');
 $('#verdict').textContent=verdicts[v];$('#verdict').className=v==='gap'?'rust':'';
 const left=links.some(k=>x.includes(k[0])),right=links.some(k=>u.includes(k[1]));
 $('#reason').textContent=good.length?'A relevant finding reaches a duty that staff used. '+good.map(fmt).join(' and ')+'.':
 left&&right?'Both local checks pass. No relevant finding leads to a duty that staff used.':
 [!left?'No relevant finding informed a change.':'',!right?'No duty used has a documented reason.':''].join(' ').trim();
 $('#csvline').textContent='CSV line '+(index+2)+' · X='+x+' · R='+r+' · U='+u;
 if(manual)remember('records');
}
const gaps=rows.map((r,i)=>r[3]==='gap'?i:-1).filter(i=>i>=0);
bind('#gap',()=>select(gaps.find(x=>x>current)??gaps[0]));
bind('#prevrec',()=>select(Math.max(0,current-1)));
bind('#nextrec',()=>select(Math.min(rows.length-1,current+1)));
$('#number').addEventListener('change',e=>select(cleanNumber(e.target.value,135,current+1)-1));
bind('#example20',()=>{select(19);$('#number').focus({preventScroll:true});$('#records').scrollIntoView({block:'start'})});
mat.addEventListener('keydown',e=>{
 const columns=getComputedStyle(mat).gridTemplateColumns.split(' ').length;
 const move={ArrowRight:1,ArrowLeft:-1,ArrowUp:-columns,ArrowDown:columns,Home:-current,End:134-current};
 if(!(e.key in move))return;
 e.preventDefault();select(Math.min(134,Math.max(0,current+move[e.key])));cells[current].focus();
});
function graph(manual=false){
 all('[data-rank]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.rank===rank));
 all('[data-cards]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.cards===cards));
 const [a,b]=data.ranks[rank], counts=[0,0,0,0], lines=[];
 a.forEach((x,i)=>{
  const which=(x<=cards?0:2)+(b[i]<=cards?0:1);
  counts[which]++;
  if(which===1||which===2)lines.push(i);
 });
 all('.hits>div').forEach((el,i)=>{
 const hits=counts[0]+counts[1+i];
 el.querySelector('span').style.width=(hits/36*100)+'%';
 el.querySelector('b').textContent=hits+' / 36';
 });
 all('.breakdown b').forEach((el,i)=>el.textContent=counts[i]);
 const charge=arr=>arr.reduce((v,n)=>v+Math.min(n,cards),0);
 $('#effort').textContent='Counting up to '+cards+' cards per question gives '+charge(a)+' positions for CEF15 and '+charge(b)+' for PKAF4.'+
  (rank==='weighted'&&cards===6?' PKAF4 gains one hit at a cost of 11 extra positions. The difference comes from question 1 in V06.':'');
 const table=document.createElement('table');
 table.createCaption().textContent='Positions needed under the two wordings, taking the larger value';
 const head=table.createTHead().insertRow();
 for(const t of ['Case · question','CSV line','CEF15','PKAF4']){
  const th=document.createElement('th');th.scope='col';th.textContent=t;head.append(th);
 }
 const body=table.createTBody();
 for(const i of lines){
  const row=body.insertRow(), key=data.keys[i];
  const th=document.createElement('th');th.scope='row';th.textContent=key[0]+' · '+key[1];row.append(th);
  row.insertCell().textContent=i+2;
  for(const score of [a[i],b[i]]){
   const cell=row.insertCell();cell.textContent=score+(score<=cards?' ✓':'');
  }
 }
 const note=document.createElement('small');note.textContent='✓ Both targets were found within the selected budget. Line numbers include the CSV header.';
 const output=$('#differences');output.textContent='';output.append(table,note);
 if(manual)remember('retrieval');
}
bind('[data-rank]',b=>{rank=b.dataset.rank;graph(true)});
bind('[data-cards]',b=>{cards=+b.dataset.cards;graph(true)});
function restore(initial=false){
 const [section,params]=location.hash.slice(1).split('?');
 if(!initial&&!params){
  if(document.getElementById(section)) remember(section);
  return;
 }
 const state=new URLSearchParams(params||'');
 rank=state.get('rank')==='base'?'base':'weighted';
 cards=state.get('cards')==='4'?4:6;
 updateRole(cleanNumber(state.get('role'),15,13)-1);
 select(cleanNumber(state.get('record'),135,20)-1,false);
 graph();
 if(params&&document.getElementById(section)){
  const focus=section==='role-map'&&window.innerWidth<900?$('.role-detail'):document.getElementById(section);
  requestAnimationFrame(()=>focus.scrollIntoView({block:'start',behavior:'instant'}));
 }
}
restore(true);
window.addEventListener('hashchange',()=>restore(false));
bind('[data-link]',async btn=>{
 const h=viewHash(btn.dataset.link);
 remember(btn.dataset.link);
 const value=local?h:location.origin+location.pathname+h;
 const span=btn.querySelector('span');
 const label=span.dataset.label||span.textContent;span.dataset.label=label;
 if(!local){
  try{await navigator.clipboard.writeText(value);span.textContent='Link copied';
   setTimeout(()=>span.textContent=label,2300);return}catch{}
 }
 const dialog=$('#share-fallback');
 dialog.querySelector('p').textContent=local?'Local preview. Append this fragment to the address of the same file to reopen this selection. The published site will copy a full link.':'Copy the address below to share this selection.';
 const box=dialog.querySelector('textarea');box.value=value;dialog.showModal();box.select();
});
bind('[data-cite]',b=>{
 all('[data-cite]').forEach(x=>x.setAttribute('aria-pressed',x===b));
 $('#plain').hidden=b.dataset.cite!=='text';$('#bib').hidden=!$('#plain').hidden;
 $('#copy span').textContent='Copy citation';
});
let timer;
bind('#copy',async b=>{
 const source=$('#plain').hidden?$('#bib'):$('#plain'),txt=source.textContent;
 let ok=false;
 try{await navigator.clipboard.writeText(txt);ok=true}catch{
 const range=new Range(); range.selectNodeContents(source);const sel=getSelection();sel.removeAllRanges();sel.addRange(range);
 try{ok=document.execCommand('copy')}catch{}if(ok)sel.removeAllRanges();
 }
 $('#copy span').textContent=ok?'Copied':'Selected · use your copy command';
 clearTimeout(timer);timer=setTimeout(()=>$('#copy span').textContent='Copy citation',2400);
});
bind('[data-close]',b=>b.closest('dialog').close());
all('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target===d&&e.clientX>=0){const r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close()}}));
const figure=$('#figure'),frame=$('.figframe'),pic=frame.querySelector('img');
function zoom(on){frame.classList.toggle('zoom',on);$('#zoom').textContent=on?'Fit figure':'Enlarge';frame.scrollTo(0,0)}
bind('[data-fig]',b=>{
 const i=+b.dataset.fig;
 const title=i===1?'Figure 1 · Functional dependencies':'Figure 2 · Progressive specialization';
 $('#figure strong').textContent=title;pic.alt=title;pic.src=data.figures[i-1];$('#figure p').textContent=data.alts[i-1];zoom(false);figure.showModal();
});
bind('#zoom',()=>zoom(!frame.classList.contains('zoom')));
function message(title,explain,url){
 const d=$('#message');d.querySelector('strong').textContent=title;
 const area=d.querySelector('.dialog-body');area.textContent='';
 for(const [tag,txt] of [['p',explain],['pre',url],['p','Local preview. No request or message has been sent.']]){
 const el=document.createElement(tag);el.textContent=txt;area.append(el)}
 d.showModal()
}
if(local){
 if(!review){
  if(local){
   for(const a of all('[data-source]'))a.href='../'+a.dataset.source;
  }
  const archive=$('[data-download="reader"]');
  if(location.protocol==='file:')archive.href='../../release-v1.10.29/assets/PD-KST_CEF_v1_10_29_Okur.zip';
  else archive.addEventListener('click',e=>{e.preventDefault();message('Reader archive','In the review kit, open release-v1.10.29/assets. The planned GitHub download is',archive.href)});
 }
 bind('[data-gh]',(b,e)=>{
 e.preventDefault();
 if(window.openReview&&b.dataset.gh==='repo'){window.openReview('repo');return}
 const copy={repo:['Repository preview','The project files are in the pd-kst-cef folder of the review package. Proposed GitHub location'],discussions:['Discussion preview','Which claim would you challenge? Give the section, the competing account and an observation that could distinguish them. Proposed destination'],issues:['Issue preview','Describe the affected section, the evidence, how to reproduce the discrepancy and what conclusion changes. Proposed destination']};
 message(...copy[b.dataset.gh],b.href)
 });
}
})();
