/* ===== v6 (27/12/2026): model v4.6, capítols per triar, consum per habitant, cascada i diagrama de flux ===== */
const NH=N.H, cpcOf=c=>C[c].final*1000/C[c].pop, CPCM=d3.sum(COMS,c=>C[c].final)*1000/d3.sum(COMS,c=>C[c].pop);
const RECV={};V['C2|com|unit'].m.mixt.f.forEach(([a,b,v])=>RECV[COMS[b]]=(RECV[COMS[b]]||0)+v);
const TRV=d3.sum(Object.values(RECV)), METRO=['Vallès Occidental','Baix Llobregat','Vallès Oriental','Maresme'];
const skBtn=k=>`<p class="vz-tx"><button class="btn" data-view="flux-${k}"><svg class="ico"><use href="#i-endavant"/></svg>Veure el diagrama de flux ${k==='avui'?"d'avui":'del 2050'}</button></p>`;
window.stEtca=b=>{S.etca=S.etca==='1'?'0':'1';b.setAttribute('aria-pressed',S.etca==='1');render();stLegend();};

/* ---------- new screens ---------- */
const NEW={
 consum:{id:'consum',t:'Qui consumeix més',cap:'Energia final per habitant, 2023',map:sst({sc:'B',metric:'cpc',noboxes:true,hl:'Barcelonès',etca:'0'}),
  src:'ICAEN i CORES 2023 (consum comarcal); Idescat, padró 2024 i població estacional ETCA 2024.',
  more:()=>`<p>A casa, el consum va de 2,7 MWh per persona al Barcelonès a 4,4 a l'Aran. Les grans diferències venen de la indústria, els serveis i el transport. Sense indústria, el Barcelonès consumeix ${nf1.format((C['Barcelonès'].final-C['Barcelonès'].cons.ind)*1000/C['Barcelonès'].pop)} MWh per habitant, per sota de la mitjana.</p>`,
  body:()=>`<p>Un habitant del Barcelonès consumeix ${nf1.format(cpcOf('Barcelonès'))} MWh d'energia l'any, el ${pct(cpcOf('Barcelonès')/CPCM)} de la mitjana de les comarques. És la xifra més baixa del país, també si es compten els turistes. El Tarragonès, amb la refineria i la petroquímica, en consumeix ${nf0.format(cpcOf('Tarragonès'))}.</p>
   <p>Barcelona no consumeix molt per persona: concentra molta gent en poc territori i no té on produir. Les comarques industrials cremen energia per a tothom.</p>
   ${big([[nf1.format(cpcOf('Barcelonès')),'MWh per habitant al Barcelonès'],[nf1.format(CPCM),'mitjana de les comarques']])}
   <div class="ch2"><div class="chips"><button class="chip" aria-pressed="${S.etca==='1'}" onclick="stEtca(this)">comptar-hi els turistes</button></div></div>`},
 tarragones:{id:'tarragones',t:'I si la refineria no tanca?',cap:'El Tarragonès el 2050',map:sst({sel:'Tarragonès'}),
  src:'ICAEN 2023; elaboració pròpia. Supòsit S28: la refineria tanca la part energètica el 2050.',
  body:()=>{const t=C['Tarragonès'],b=V['C2|com|unit'].bal['Tarragonès'],open=b-t.refgas*0.75*(1+LOSS);
   return `<p>Avui el Tarragonès transforma el petroli de tothom i té el consum per habitant més alt del país: ${nf0.format(cpcOf('Tarragonès'))} MWh. Una part, ${nf1.format(t.refgas/1000)} TWh, són els gasos de la refineria que crema la química.</p>
   <p>El model suposa que el 2050 la refineria tanca la part energètica, per coherència amb la neutralitat climàtica; no hi ha cap pla anunciat. Llavors al Tarragonès li'n faltarien ${nf1.format(-b/1000)} TWh, el segon dèficit del país. Si la química n'hagués de substituir la calor amb electricitat, en serien ${nf1.format(-open/1000)}.</p>
   ${big([[nf1.format(b/1000).replace('-','−'),'TWh el 2050, si la refineria tanca'],[nf1.format(open/1000).replace('-','−'),'TWh si la química n\'ha de substituir la calor']])}
   ${sbar(`Consum del Tarragonès avui · TWh`,[{l:'2023',segs:[{v:t.refgas/1000,c:K.ink,l:'gasos de refineria'},{v:(t.cons.ind-t.refgas)/1000,c:K.mut,l:'resta d\'indústria'},{v:t.cons.transp/1000,c:K.sand,l:'transport'},{v:(t.cons.serv+t.cons.llar+t.cons.prim)/1000,c:K.gh,l:'llars i serveis'}]}])}
   <p>La petroquímica continuaria i necessitaria 35 TWh de petroli com a matèria primera.</p>`;}},
 calcul:{id:'calcul',t:'Com ho hem calculat?',nomap:true,map:sst({}),
  body:()=>`<p>Totes les xifres surten de fonts oficials i es poden reproduir. El consum és el del Balanç energètic de Catalunya 2023, repartit amb les dades municipals d'electricitat i gas i els carburants per comarca. La generació d'avui és la de l'ICAEN; la del 2050, la potència del PLATER amb la producció del PROENCAT.</p>
   ${big([['34','comprovacions contra fonts oficials i del model'],['29','supòsits documentats']])}
   <p>Només dues decisions canvien el relat: si l'energia d'avui compta on es transforma o on s'origina, i si la refineria tanca el 2050.</p>
   <div class="calc-go">${[['sensibilitat','Què mou el resultat'],['metode','Mètode'],['limits','Límits'],['auditoria','Auditoria i fonts'],['totes','Totes les comarques']].map(([k,l])=>`<button class="btn" data-go="x:${k}">${l}<svg class="ico"><use href="#i-endavant"/></svg></button>`).join('')}</div>`}};
SCR.splice(SCR.findIndex(s=>s.id==='fora')+1,0,NEW.consum);
SCR.push(NEW.tarragones,NEW.calcul);
SCR.find(s=>s.id==='fora').views=['mapa','flux-avui'];SCR.find(s=>s.id==='sortida').views=['mapa','flux-2050'];
SCR.find(s=>s.id==='fora').body=(f=>()=>f()+skBtn('avui'))(SCR.find(s=>s.id==='fora').body);
SCR.find(s=>s.id==='sortida').body=(f=>()=>f()+skBtn('2050'))(SCR.find(s=>s.id==='sortida').body);
XS.sensibilitat={act:'Què mou el resultat',sec:'sensibilitat',nomap:true};

/* ---------- chapters ---------- */
const CHAPS=[
 {id:'dep',n:'I',t:'Dependència',d:'D\'on ve l\'energia, qui la consumeix i qui la transforma.',ids:['fora','origen','fluxavui','consum','transforma']},
 {id:'sor',n:'II',t:'La sortida',d:'Electrificar i fer-ho amb renovables.',ids:['sortida','flux50','vent']},
 {id:'int',n:'III',t:'Interdependència',d:'Prou energia, però no on la necessitem.',ids:['viatjar','poblacio','pendent']},
 {id:'ema',n:'IV',t:'Emancipació',d:'Un pacte entre el camp i la ciutat.',ids:['camp','final']},
 {id:'ref',t:'I si la refineria no tanca?',d:'El Tarragonès avui i el 2050.',ids:['tarragones'],extra:true},
 {id:'calc',t:'Com ho hem calculat?',d:'Fonts, supòsits, comprovacions i límits.',ids:['calcul'],extra:true}];
const SOON=['Avions i vaixells','El que no es pot electrificar','Quant territori ocupa la transició?','Escenaris de grans projectes','Com arriba l\'electricitat a Barcelona?'];
const chapOf=i=>CHAPS.find(c=>c.ids.includes(SCR[i]&&SCR[i].id));
const chapLab=c=>(c.n?`Capítol ${c.n} · `:'')+c.t;
const firstOf=c=>SCR.findIndex(s=>s.id===c.ids[0]);
SCR.forEach(s=>{const c=CHAPS.find(x=>x.ids.includes(s.id));if(c) s.act=chapLab(c);});
function coverChaps(){return `<div class="cv-ch"><div class="cv-ch-h">Tria per on vols començar</div><div class="cv-ch-g">${CHAPS.map(c=>`<button data-ch="${c.id}" class="${c.extra?'x':''}"><b>${c.n||'+'}</b><span>${c.t}<i>${c.ids.length} ${c.ids.length===1?'pantalla':'pantalles'}</i></span></button>`).join('')}</div></div>`;}
var openChaps=function(){document.getElementById('st-index').classList.add('on');};
document.addEventListener('click',e=>{const b=e.target.closest('[data-ch]');if(b){const c=CHAPS.find(x=>x.id===b.dataset.ch);document.getElementById('st-index').classList.remove('on');stGo(firstOf(c));}});
function stProg(){const el=document.getElementById('st-prog'),c=ST.x?null:chapOf(ST.i);
  if(!c){el.style.gridTemplateColumns='1fr';el.innerHTML=`<span class="st-chn">${ST.x?'Fora del relat':'Inici'}</span>`;return;}
  const idx=c.ids.map(id=>SCR.findIndex(s=>s.id===id));
  el.style.gridTemplateColumns=`auto repeat(${idx.length},minmax(0,1fr))`;
  el.innerHTML=`<button class="st-chn" id="st-chn" aria-label="Capítols">${chapLab(c)}</button>`+idx.map(i=>`<button aria-label="${SCR[i].t}" class="${i===ST.i?'on':i<ST.i?'done':''}" data-i="${i}"></button>`).join('');
  el.querySelectorAll('button[data-i]').forEach(b=>b.onclick=()=>stGo(+b.dataset.i));document.getElementById('st-chn').onclick=openChaps;}
function stIndex(){const cur=chapOf(ST.i);
  let h=`<a href="#inici" data-i="0" class="${ST.i===0&&!ST.x?'on':''}"><span>↩</span>Inici</a><h3>El relat</h3>`;
  const one=c=>`<div class="ix-ch${c===cur?' on':''}"><button data-ch="${c.id}" class="ix-t"><b>${c.n||'+'}</b><span>${c.t}<i>${c.d}</i></span></button>${(c.ids.length<2?[]:c.ids).map(id=>{const i=SCR.findIndex(s=>s.id===id);return `<a href="#${id}" data-i="${i}" class="${i===ST.i&&!ST.x?'on':''}"><span>${c.ids.indexOf(id)+1}</span>${SCR[i].t}</a>`;}).join('')}</div>`;
  h+=CHAPS.filter(c=>!c.extra).map(one).join('');
  h+=`<h3>Més capítols</h3>`+CHAPS.filter(c=>c.extra).map(one).join('')+SOON.map(t=>`<div class="ix-soon">${t}<i>aviat</i></div>`).join('');
  h+=`<h3>Fora del relat</h3>`+Object.entries(XS).map(([k,x])=>`<a href="#${k}" data-x="${k}" class="${ST.x===k?'on':''}"><span>→</span>${x.act}</a>`).join('');
  const L=document.getElementById('st-index-list');L.innerHTML=h;
  L.querySelectorAll('a').forEach(a=>a.onclick=e=>{e.preventDefault();document.getElementById('st-index').classList.remove('on');if(a.dataset.x) stExit(a.dataset.x);else stGo(+a.dataset.i);});}
function stGo(i,push){ST.i=Math.max(0,Math.min(SCR.length-1,i));const s=SCR[ST.i];clearTimeout(window.MORPH);clearInterval(window.WLT);ST.x=null;park();document.getElementById('story').classList.remove('xmode');
  S.etca=(s.map&&s.map.etca)||'0';window.STCAP=typeof s.cap==='function'?s.cap():s.cap;Object.assign(S,typeof s.map==='function'?s.map():s.map);render();stLegend();
  document.getElementById('story').classList.toggle('nomap',!!s.nomap);document.getElementById('story').classList.toggle('light',!!s.nomap&&!s.cover);document.body.classList.toggle('oncover',!!s.cover);const p=document.getElementById('st-panel');p.className='st-panel'+(s.cover?' cover':'');
  const c=chapOf(ST.i),k=c?c.ids.indexOf(s.id):-1,last=c&&k===c.ids.length-1,nxt=c&&!c.extra?CHAPS.filter(x=>!x.extra)[CHAPS.filter(x=>!x.extra).indexOf(c)+1]:null;
  const nextBtn=!last?`<button class="btn primary" data-go="next">Següent<svg class="ico"><use href="#i-endavant"/></svg></button>`:nxt?`<button class="btn primary" data-go="next">Capítol ${nxt.n} · ${nxt.t}<svg class="ico"><use href="#i-endavant"/></svg></button>`:`<button class="btn primary" data-go="chaps"><svg class="ico"><use href="#i-ranquing"/></svg>Tria un altre capítol</button>`;
  p.innerHTML=`<div class="act">${s.cover?s.act:`${s.act} · ${k+1} de ${c.ids.length}`}</div><h2>${s.t}</h2>${s.body()}`+(s.more?`<details class="st-more"><summary>Saber-ne més</summary>${typeof s.more==='function'?s.more():s.more}</details>`:'')+(s.src?`<p class="st-src">Fonts: ${s.src}</p>`:'')
    +(s.cover?'':`<div class="st-nav"><button class="btn" data-go="prev" ${k===0?'data-first="1"':''}><svg class="ico"><use href="#i-enrere"/></svg>${k===0?'Capítols':'Anterior'}</button>${nextBtn}</div>`);
  p.scrollTop=0;
  p.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>{const g=b.dataset.go;if(g==='next')stGo(ST.i+1);else if(g==='prev'){if(b.dataset.first)openChaps();else stGo(ST.i-1);}else if(g==='chaps')openChaps();else if(g.startsWith('x:'))stExit(g.slice(2));else stExit('explora');});
  const sel=document.getElementById('st-com');if(sel) sel.onchange=()=>{ST.com=sel.value;stGo(ST.i);};
  setView(s.view||'mapa',s);
  if(s.anim) stAnim(s.anim);
  stProg();stIndex();if(push!==false) history.replaceState(null,'','#'+s.id);}
// swipe and arrow keys stay inside the chapter's screens (ST.i±1 still works across chapters, which is the reading order)

/* ---------- cascade ---------- */
defs.append('marker').attr('id','ar-casc').attr('viewBox','0 0 10 10').attr('refX',8).attr('refY',5).attr('markerWidth',9).attr('markerHeight',9).attr('markerUnits','userSpaceOnUse').attr('orient','auto').append('path').attr('d','M0,0 L10,5 L0,10 z').attr('fill','var(--futurs-ink-dark)');
var gCasc=svg.append('g').attr('class','casc');
function cascOK(){return S.sc==='C2'&&S.mar==='com'&&S.nt==='unit'&&S.method==='mixt';}
/* v6.8: flow trees. Each supplier sends one line that splits, Sankey-style, until it reaches every comarca it
   supplies; width = TWh (the trunk is the sum of its branches). Lines follow the shortest path in borders
   (ties: the neighbour closest to the target, as in 08_narrativa.py), and shared stretches are drawn once.
   Without a selection: the main suppliers, one colour each. With a comarca selected: its own tree, or, if it
   receives energy, the lines from each of its suppliers converging on it. */
var FLOWCOL=['var(--elec)','#d9822b','#7b5ea7','#c44e52','#2a7f8f','#8c6d31'];
/* v6.12 motorway trees (Jan's sketches, 29/12/2026). One straight trunk from the supplier towards
   the direction where most of its energy goes.
   Every other destination leaves by the outer lane on its side: the lane first runs parallel to the trunk and then
   bends away gradually (tangent and with no curvature at the exit), so nothing kinks. The other edge of the trunk stays
   straight. Destinations more than ~50 degrees off the trunk get a trunk of their own.
   rev=true draws the mirror image: suppliers merging into the receiver. Branches under 5% of the total are not drawn. */
// a selected comarca shows every flow (v7.13): thickness is linear from 1 TWh up, and logarithmic below, so the small ones stay visible and can be told apart
const FW=v=>v>=1000?v/1000*2.2:1+1.2*Math.log10(Math.max(1,v))/3;FW.min=0;
function drawSpine(g,root,items,col,W,rev,rootAt){
  const pos=d=>d.at||CEN[d.to],nm=x=>x===P?'Consums sense territori':x===XK?'Xarxa exterior':x;
  const tot=d3.sum(items,i=>i.v),R0=rootAt||CEN[root],U=(x,y)=>{const L=Math.hypot(x,y)||1;return [x/L,y/L];};
  const ord=items.slice().sort((a,b)=>b.v-a.v);let todo=ord.filter(i=>i.v>=tot*(W.min??0.05));if(!todo.length)todo=ord.slice(0,3);todo.forEach(d=>{if(d.to===P||d.to===XK)EXTB.add(d.to);});
  const lines=[],heads=[],f1=p=>p.map(x=>x.toFixed(1)).join(','),tip=(d)=>(rev?`${nm(d.to)} → ${nm(root)}`:`${nm(root)} → ${nm(d.to)}`)+`: ${nf1.format(d.v/1000)} TWh`;
  const head=(q,d,w)=>{const hl=w*.6+7,hw=w/2+3.5,E=[q[0]-d[0]*hl,q[1]-d[1]*hl];heads.push(`M${f1(q)} L${f1([E[0]-d[1]*hw,E[1]+d[0]*hw])} L${f1([E[0]+d[1]*hw,E[1]-d[0]*hw])} Z`);return hl;};
  while(todo.length){
    // aim the trunk where most energy goes: the best 15-degree cone, and in it the largest destination
    const an=d=>Math.atan2(pos(d)[1]-R0[1],pos(d)[0]-R0[0]),near=(a,b)=>{const x=Math.abs(an(a)-an(b));return Math.min(x,2*Math.PI-x)<.262;};
    const cone=todo.map(d=>todo.filter(e=>near(d,e))).sort((a,b)=>d3.sum(b,e=>e.v)-d3.sum(a,e=>e.v))[0],main=cone[0],M=pos(main),Ls=Math.hypot(M[0]-R0[0],M[1]-R0[1])||1,dir=U(M[0]-R0[0],M[1]-R0[1]),n=[-dir[1],dir[0]];
    const pt=(t,o)=>[R0[0]+dir[0]*t+n[0]*o,R0[1]+dir[1]*t+n[1]*o],mine=[],rest=[];
    todo.filter(d=>d!==main).forEach(d=>{const p=pos(d),x=p[0]-R0[0],y=p[1]-R0[1],t=x*dir[0]+y*dir[1],h=x*n[0]+y*n[1];
      if(t<Math.abs(h)*.85)rest.push(d);else mine.push({...d,p,t,h});});
    const w0=W(d3.sum(mine,d=>d.v)+main.v),h0=rev?w0*.6+7:0;
    // exit early enough for a gentle bend: the further aside the destination, the longer the lead
    mine.forEach(d=>{const lead=Math.max(48,Math.abs(d.h)*1.7);d.x=Math.max(h0,Math.min(Ls*.78,d.t-lead));});
    mine.sort((a,b)=>a.x-b.x);
    // the trunk is as wide as the energy that still runs in it, W(sum), and not the sum of the branches' widths: with a logarithmic scale those differ. A branch leaves along the outer edge
    const ws=mine.map(d=>W(d.v)),wm=W(main.v),left=mine.map((d,i)=>main.v+d3.sum(mine.slice(i),x=>x.v)).concat(main.v).map(W),sum=left[0];let lo=-sum/2,hi=sum/2,t0=h0;
    mine.forEach((d,i)=>{const w=ws[i],c=(lo+hi)/2,cut=left[i]-left[i+1];
      lines.push({d:`M${f1(pt(t0,c))} L${f1(pt(d.x+1,c))}`,w:hi-lo,tip:tip(main)});
      const o=d.h>=0?hi-w/2:lo+w/2;if(d.h>=0)hi-=cut;else lo+=cut;
      const S=pt(d.x-.5,o),f=d.t-d.x,c1=pt(d.x+f*.38,o),c2=pt(d.x+f*.68,o),et=U(d.p[0]-c2[0],d.p[1]-c2[1]);
      const hl=rev?0:head(d.p,et,w),E=[d.p[0]-et[0]*(hl-.5),d.p[1]-et[1]*(hl-.5)];
      lines.push({d:`M${f1(S)} C${f1(c1)} ${f1(c2)} ${f1(E)}`,w,tip:tip(d)});t0=d.x;});
    const c=(lo+hi)/2,hl=rev?0:head(pt(Ls,c),dir,wm);
    lines.push({d:`M${f1(pt(t0,c))} L${f1(pt(Ls-hl+.5,c))}`,w:wm,tip:tip(main)});
    if(rev)head(R0,[-dir[0],-dir[1]],sum);
    todo=rest;}
  const add=(d,x)=>g.append('path').attr('d',d).attr('fill','none').attr('stroke-width',x);
  lines.forEach(l=>add(l.d,l.w+2.5).attr('stroke','var(--futurs-paper)'));
  heads.forEach(h=>add(h,2.5).attr('stroke','var(--futurs-paper)'));
  lines.forEach(l=>add(l.d,l.w).attr('stroke',col).append('title').text(l.tip));
  heads.forEach(h=>add(h,0).attr('fill',col));}
// where a line meets one of the boxes outside the map
function boxEdge(k,from){const b=k===P?BOS:BX[k];if(!b)return CEN[k];const c=[b.x+b.w/2,b.y+b.h/2],dx=from[0]-c[0],dy=from[1]-c[1],t=Math.min(1,(b.w/2+3)/Math.abs(dx||1e-6),(b.h/2+3)/Math.abs(dy||1e-6));return [c[0]+dx*t,c[1]+dy*t];}
// the metropolitan area as one destination: lines stop just inside its edge
function metroEdge(from,grp,sh){sh=sh||[0,0];const c=[d3.mean(grp,x=>CEN[x][0])+sh[0],d3.mean(grp,x=>CEN[x][1])+sh[1]],L=Math.hypot(c[0]-from[0],c[1]-from[1]),u=[(c[0]-from[0])/L,(c[1]-from[1])/L];
  for(let t=0;t<L;t+=3){const q=new DOMPoint(from[0]+u[0]*t,from[1]+u[1]*t);if(grp.some(x=>paths[x].node().isPointInFill(q))){t=Math.min(L,t+16);return [from[0]+u[0]*t,from[1]+u[1]*t];}}return c;}
function metroOutline(grp,v){const g=gCasc.append('g').style('pointer-events','none'),m=g.append('mask').attr('id','met-mask').attr('maskUnits','userSpaceOnUse').attr('x',-50).attr('y',-50).attr('width',1200).attr('height',1100);
  m.append('rect').attr('x',-50).attr('y',-50).attr('width',1200).attr('height',1100).attr('fill','#fff');grp.forEach(c=>m.append('path').attr('d',OG.paths[c]).attr('fill','#000'));
  const o=g.append('g').attr('mask','url(#met-mask)');grp.forEach(c=>o.append('path').attr('d',OG.paths[c]).attr('fill','none').attr('stroke','var(--futurs-ink)').attr('stroke-width',5).attr('stroke-linejoin','round'));
  if(v==null)return;const [x,y]=CEN['Barcelonès'];[['Àrea metropolitana',0],[`en rep ${nf0.format(v/1000)} TWh`,PH?50:17]].forEach(([t,dy])=>gCasc.append('text').attr('class','tk').attr('x',x+26).attr('y',y+48+dy).attr('fill','var(--futurs-ink)').text(t));}
var NETPOS=null,TREEKEY=null,EXTB=new Set();
// "Tres llocs": what leaves the refinery and the two nuclear plants, in the same line style as every other flow
function drawPlants(){const egen=d3.sum(COMS,c=>C[c].elec+C[c].loss),met=['Barcelonès',...METRO],W=v=>Math.max(1.4,v/1000*.8);W.min=.03;
  const src=[['Tarragonès',c=>FSH*fuelOf(c),'#4a3f33'],["Ribera d'Ebre",c=>NUC["Ribera d'Ebre"]/egen*(C[c].elec+C[c].loss),'var(--elec)'],['Baix Camp',c=>NUC['Baix Camp']/egen*(C[c].elec+C[c].loss),'var(--elec)']];
  gFlow.selectAll('path').remove();gCase.selectAll('path').remove();let got=0;
  if(document.body.classList.contains('storymode')&&!ST.x)COMS.forEach(c=>paths[c].style('fill',src.some(x=>x[0]===c)?'#8f8879':'#cfc7b7'));
  // destinations by region, so the map shows that everyone depends on them
  const reg=c=>met.includes(c)?'Àrea metropolitana':{Girona:'Comarques gironines',Lleida:'Ponent i Pirineu',Barcelona:'Catalunya central',Tarragona:'Camp i Ebre'}[OG.prov[c]],R={};
  COMS.forEach(c=>{const k=reg(c),w=d3.sum(src,x=>x[0]===c?0:x[1](c));(R[k]=R[k]||{v:0,x:0,y:0,m:[]}).m.push(c);R[k].v+=w;R[k].x+=w*CEN[c][0];R[k].y+=w*CEN[c][1];});
  {const g=R['Catalunya central'],b=CEN['Bages'];g.x=b[0]*g.v;g.y=b[1]*g.v;}
  W.min=0;src.forEach(([a,f,col],i)=>{const it=Object.entries(R).filter(([k])=>k!=='Camp i Ebre').map(([k,g])=>{const o=[[7,5],[-9,-7],[-1,-1]][i],m=k==='Àrea metropolitana';return {to:k,v:d3.sum(g.m.filter(c=>c!==a),f),at:m?metroEdge(CEN[a],met,[[0,30],[0,-60],[0,-15]][i]):[g.x/g.v+o[0],g.y/g.v+o[1]]};});
    drawSpine(gCasc.append('g'),a,it,col,W);});
  Object.entries(R).forEach(([k,g])=>{const m=k==='Àrea metropolitana',b=CEN['Barcelonès'],q=k==='Camp i Ebre'?[118,850]:m?[b[0]+26,b[1]+48]:[g.x/g.v,g.y/g.v-30];(PH&&!m?[nf0.format(g.v/1000)+' TWh']:[k,nf0.format(g.v/1000)+' TWh']).forEach((t,n)=>gCasc.append('text').attr('class','tk').attr('x',q[0]).attr('y',q[1]+n*(PH?50:17)).attr('text-anchor',m?'start':'middle').attr('fill','var(--futurs-ink)').text(t));});
  metroOutline(met,null);gLbl.selectAll('text').remove();
  gLbl.raise();gCasc.selectAll('text.tk').raise();}
function drawCasc(){if(!gCasc)return;gCasc.selectAll('*').remove();NETPOS=null;TREEKEY=null;EXTB.clear();
  const focus=!!S.sel&&(COMS.includes(S.sel)||(S.sel===P&&S.nt==='unit'));
  if(S.plants&&S.sc==='B'&&!focus){drawPlants();return;}
  if(S.sc==='B'||S.plants||!(S.fl==='all'||S.fl==='casc'||focus))return;
  const FX=links().filter(l=>l.v>0&&!l.card&&!(S.noboxes&&(l.a===XK||l.b===XK))).map(l=>[l.a,l.b,l.v]),F=FX.filter(f=>COMS.includes(f[0])&&COMS.includes(f[1]));
  if(!FX.length)return;
  gFlow.selectAll('path').remove();gCase.selectAll('path').remove();
  const W=v=>Math.max(1.4,v/1000*2.2),U=units(S);
  if(S.fl==='casc'&&!focus){
    const out={},lev={};F.forEach(([a,b,v])=>{out[a]=(out[a]||0)+v;lev[a]=(lev[a]||0)+v*LV[COMS.indexOf(a)][COMS.indexOf(b)];});
    NETPOS={};COMS.forEach(c=>{NETPOS[c]=U[c].bal<0?'rep':out[c]&&lev[c]/out[c]>2.5?'lluny':out[c]?'prop':'self';paths[c].style('fill',{rep:'var(--futurs-ghost)',prop:'var(--sur2)',lluny:'var(--sur4)',self:'var(--sur1)'}[NETPOS[c]]);});
    const SL=COMS.map(c=>({c,v:Math.min(U[c].gen,U[c].cons)})).filter(d=>d.v>=300),ld=d=>{const [x,y]=CEN[d.c],r=11;return `M${x+r},${y} A${r},${r} 0 1 1 ${x},${y-r}`;};
    gCasc.selectAll('path.cl').data(SL).join('path').attr('class','cl').attr('d',ld).attr('fill','none').attr('stroke','var(--futurs-ink-dark)').attr('stroke-opacity',.45).attr('stroke-width',d=>W(d.v)).append('title').text(d=>`${d.c}: ${nf1.format(d.v/1000)} TWh produïts i consumits a la comarca`);}
  if(focus){const s=S.sel,rootAt=s===P?boxEdge(P,CEN['Anoia']):null,R=rootAt||CEN[s],end=x=>COMS.includes(x)?null:boxEdge(x,R);
    const outF=FX.filter(f=>f[0]===s),inF=FX.filter(f=>f[1]===s),so=d3.sum(outF,f=>f[2]),si=d3.sum(inF,f=>f[2]);
    if(so&&so>=si) drawSpine(gCasc.append('g'),s,outF.map(([,b,v])=>({to:b,v,at:end(b)})),'var(--elec)',FW,false,rootAt);
    else if(si) drawSpine(gCasc.append('g'),s,inF.map(([a,,v])=>({to:a,v,at:end(a)})),'var(--elec)',FW,true,rootAt);
    gLbl.raise();return;}
  const tot={};F.forEach(([a,,v])=>tot[a]=(tot[a]||0)+v);
  const main=Object.entries(tot).sort((x,y)=>y[1]-x[1]).slice(0,6).map(x=>x[0]);TREEKEY=main.map((c,i)=>({c,col:FLOWCOL[i],v:tot[c]}));
  const met=['Barcelonès',...METRO].filter(c=>U[c]&&U[c].bal<0),metV=d3.sum(F.filter(f=>met.includes(f[1])),f=>f[2]);if(met.length>1)metroOutline(met,metV);
  main.slice().reverse().forEach(c=>{const i=main.indexOf(c),mine=F.filter(f=>f[0]===c),grp=met.length>1?met:[],mv=d3.sum(mine.filter(f=>grp.includes(f[1])),f=>f[2]);
    const it=mine.filter(f=>!grp.includes(f[1])).map(([,b,v])=>({to:b,v}));if(mv)it.push({to:'Àrea metropolitana',v:mv,at:metroEdge(CEN[c],grp)});
    drawSpine(gCasc.append('g'),c,it,FLOWCOL[i],W);});
  // supplier names at the root of each tree
  TREEKEY.forEach(t=>{const [x,y]=CEN[t.c];gCasc.append('text').attr('x',x).attr('y',y-14).attr('text-anchor','middle').attr('class','tk').attr('fill',t.col).text(PH?`${t.c} ${nf0.format(t.v/1000)}`:`${t.c} · ${nf1.format(t.v/1000)} TWh`);});
  gLbl.selectAll('text').filter(function(){return main.concat(met.length>1?METRO:[]).some(c=>this.textContent&&this.textContent.toUpperCase().startsWith(c.toUpperCase()));}).remove();gLbl.raise();gCasc.selectAll('text.tk').raise();}

/* ---------- Sankey ---------- */
const REN=['Renovables catalanes','Solar en teulades','Solar en sòl artificialitzat','Solar en sòl agrari i natural','Eòlica terrestre','Eòlica marina','Hidràulica','Altres renovables','Renovables tèrmiques','Calor renovable'];
// transformation losses today: urani and gas burnt for electricity, minus the electricity they give; refinery input minus output (ICAEN 2023)
const SKTL=(()=>{const sk=N.sankey.avui,o=n=>d3.sum(sk.filter(l=>l[0]===n&&l[1]==='Electricitat'),l=>l[2]),T='Pèrdues de transformació';
  return [['Urani importat',T,IMP.urani_primari-o('Urani importat')],['Gas importat',T,IMP.gas_elec-o('Gas importat')],['Petroli importat',T,IMP.refineria_entrada-IMP.refineria_sortida]].filter(l=>l[2]>0.05);})();
const skL=k=>k==='avui'?N.sankey.avui.concat(SKTL):N.sankey[k];
const SKMAX=Math.max(...['avui','2050'].map(k=>{const L=skL(k);return d3.sum(L.filter(l=>!L.some(m=>m[1]===l[0])),l=>l[2]);}));
const CAR={'Petroli importat':'pet','Productes petrolífers':'pet','Gas importat':'gas','Gas':'gas','Urani importat':'ura','Electricitat importada':'ele','Electricitat':'ele','Calor renovable':'cal','Renovables tèrmiques':'cal'};
const CARC={pet:'#4a3f33',gas:'#8a8f99',ura:'#c9b27c',ele:'var(--elec)',cal:'var(--sur2)',ren:'var(--sur3)',loss:'var(--futurs-ghost)',sec:'var(--futurs-ink)',exc:'var(--sur4)'};
function carOf(n){if(CAR[n])return CAR[n];if(REN.includes(n))return 'ren';if(n.startsWith('Pèrdues')||n.startsWith('Ajust'))return 'loss';if(n==='Excedent')return 'exc';return 'sec';}
function nodeColor(n){return CARC[carOf(n)];}
const SKORD=['Petroli importat','Gas importat','Urani importat','Electricitat importada','Renovables catalanes','Eòlica terrestre','Eòlica marina','Solar en sòl agrari i natural','Solar en sòl artificialitzat','Solar en teulades','Hidràulica','Altres renovables','Renovables tèrmiques',
 'Productes petrolífers','Gas','Electricitat','Calor renovable','Transport','Indústria','Serveis','Llars','Primari','Excedent','Pèrdues','Pèrdues i sector energètic','Ajust (any hidràulic mitjà)'];
// v7.1: labels never sit on the flows. Side labels wrap in two lines, middle labels go inside the bars, and small items are grouped
const SKG={'Productes petrolífers':'Carburants','Calor renovable':'Calor','Pèrdues i sector energètic':'Pèrdues i ajustos','Ajust (any hidràulic mitjà)':'Pèrdues i ajustos','Solar en sòl agrari i natural':'Solar en sòl','Solar en sòl artificialitzat':'Solar en sòl','Hidràulica':'Hidràulica i altres','Altres renovables':'Hidràulica i altres'};
const SKO2=['Petroli importat','Gas importat','Urani importat','Electricitat importada','Renovables catalanes','Eòlica terrestre','Eòlica marina','Solar en sòl','Solar en teulades','Hidràulica i altres','Renovables tèrmiques','Carburants','Gas','Electricitat','Calor','Transport','Indústria','Serveis','Llars','Primari','Excedent','Pèrdues','Pèrdues i ajustos','Pèrdues de transformació'];
function drawSankey(host,k){const M={};skL(k).forEach(([a,b,v])=>{const s=SKG[a]||a,t=SKG[b]||b,q=s+'|'+t;(M[q]=M[q]||{s,t,v:0}).v+=v;});
  const links=Object.values(M).filter(l=>l.v>0.05),names=[...new Set(links.flatMap(l=>[l.s,l.t]))],Nn={};
  const col=n=>n==='Carburants'?CARC.pet:n==='Gas'||n==='Gas importat'?'#6d727c':n==='Calor'?CARC.cal:n.startsWith('Solar')||n.startsWith('Hidr')?CARC.ren:nodeColor(n);
  names.forEach(n=>Nn[n]={in:0,out:0});links.forEach(l=>{Nn[l.s].out+=l.v;Nn[l.t].in+=l.v;});names.forEach(n=>{const x=Nn[n];x.col=x.in===0?0:(x.out===0?2:1);x.v=Math.max(x.in,x.out);});
  const cw=host.clientWidth||760,Wd=Math.max(cw,470),Hh=Math.max(330,Math.min(680,(+host.dataset.h||host.clientHeight||520)*Wd/cw)),nw=12,mw=26,cx=document.createElement('canvas').getContext('2d');cx.font='600 14px Figtree, system-ui, sans-serif';
  const tw=t=>cx.measureText(t).width,wrap=n=>{const w=n.split(' '),o=[];w.forEach(x=>{const l=o[o.length-1];if(l!=null&&tw(l+' '+x)<=92)o[o.length-1]=l+' '+x;else o.push(x);});return o;};
  const cols=[0,1,2].map(c=>names.filter(n=>Nn[n].col===c).sort((a,b)=>SKO2.indexOf(a)-SKO2.indexOf(b)));
  cols[0].concat(cols[2]).forEach(n=>Nn[n].ls=wrap(n));
  const lw=n=>Math.max(...Nn[n].ls.map((t,i)=>tw(t)+(i===Nn[n].ls.length-1?tw(' '+nf1.format(Nn[n].v))+5:0)))+12,gL=Math.max(...cols[0].map(lw)),gR=Math.max(...cols[2].map(lw));
  // one scale for both diagrams, whatever the number of bars
  const pad=14,K2=(Hh-12-pad*6)/SKMAX,xs=[gL,(gL+Wd-gR-mw)/2,Wd-gR-nw],ww=[nw,mw,nw];
  cols.forEach((c,ci)=>{let y=6;c.forEach(n=>{const x=Nn[n];x.x=xs[ci];x.w=ww[ci];x.y=y;x.h=Math.max(2,x.v*K2);y+=x.h+pad;x.so=0;x.ti=0;});});
  links.sort((a,b)=>Nn[a.t].y-Nn[b.t].y||Nn[a.s].y-Nn[b.s].y);let h='',lab='';
  links.forEach(l=>{const a=Nn[l.s],b=Nn[l.t],w=Math.max(.8,l.v*K2),a0=a.y+a.so,b0=b.y+b.ti;a.so+=w;b.ti+=w;const x0=a.x+a.w,x1=b.x,mx=(x0+x1)/2,c=col(a.col===0&&carOf(l.s)==='ren'||l.s.startsWith('Hidr')||l.s.startsWith('Solar')?l.t:l.s);
    h+=`<path d="M${x0},${a0} C${mx},${a0} ${mx},${b0} ${x1},${b0} L${x1},${b0+w} C${mx},${b0+w} ${mx},${a0+w} ${x0},${a0+w} Z" fill="${c}" fill-opacity=".5"><title>${l.s} → ${l.t}: ${nf1.format(l.v)} TWh</title></path>`;});
  names.forEach(n=>{const x=Nn[n];h+=`<rect x="${x.x}" y="${x.y}" width="${x.w}" height="${x.h}" fill="${col(n)}"/>`;});
  // middle: name inside the bar, turned; the figure only if it fits
  cols[1].forEach(n=>{const x=Nn[n],v=nf1.format(x.v),full=tw(n+'  '+v)+10<x.h,fit=tw(n)+4<x.h;if(!fit){if(n==='Calor')lab+=`<text x="${x.x+x.w/2}" y="${x.y+x.h+16}" text-anchor="middle"><tspan font-weight="600">Calor</tspan><tspan dx="5" fill="var(--futurs-muted)">${v}</tspan></text>`;return;}const X=x.x+x.w/2+5,Y=x.y+x.h/2;
    lab+=`<text transform="translate(${X},${Y}) rotate(-90)" text-anchor="middle" style="stroke:none;fill:${n==='Calor'?'var(--futurs-ink)':'#fff'}"><tspan font-weight="600">${n}</tspan>${full?`<tspan dx="6">${v}</tspan>`:''}</text>`;});
  // sides: keep every label next to its bar and clear of its neighbours
  [0,2].forEach(ci=>{const L=cols[ci].map(n=>({n,h:Nn[n].ls.length*17,y:Nn[n].y+Nn[n].h/2}));
    for(let i=1;i<L.length;i++)L[i].y=Math.max(L[i].y,L[i-1].y+(L[i-1].h+L[i].h)/2+1);
    let max=Hh-2;for(let i=L.length-1;i>=0;i--){L[i].y=Math.min(L[i].y,max-L[i].h/2);max=L[i].y-L[i].h/2-1;}
    L.forEach(l=>{const x=Nn[l.n],X=ci?x.x+x.w+8:x.x-8,an=ci?'start':'end';x.ls.forEach((t,i)=>{lab+=`<text x="${X}" y="${l.y-l.h/2+13+i*17}" text-anchor="${an}"><tspan font-weight="600">${t}</tspan>${i===x.ls.length-1?`<tspan dx="5" fill="var(--futurs-muted)">${nf1.format(x.v)}</tspan>`:''}</text>`;});});});
  host.innerHTML=`<svg viewBox="0 0 ${Wd} ${Hh}" preserveAspectRatio="xMidYMin meet" style="width:100%;height:${host.dataset.h?host.dataset.h+'px':'100%'};font-size:14px" class="sk" role="img" aria-label="Diagrama de flux">${h}${lab}</svg>`;}

/* ---------- alternative views in the map space (v6.3) ----------
   A screen can set views:['mapa','flux-avui'] (switch shown on top of the map space)
   and view:'flux-avui' to open on a view other than the map. New views are added to VIEWS. */
const SKTXT={avui:['D\'on ve i on va l\'energia avui','2023 · TWh l\'any','«Pèrdues de transformació»: calor que es perd a les centrals nuclears i de gas, i a la refineria. «Pèrdues i ajustos»: xarxa, sector energètic i correcció per pluja. No hi surt el petroli de la química (35) ni el de vaixells i avions internacionals (26).'],
 '2050':['D\'on vindria i on aniria l\'energia el 2050','2050 · TWh l\'any, a la mateixa escala que avui','Consum electrificat; la refineria tanca la part energètica. La química i el transport internacional (61 TWh) queden fora.']};
const skView=k=>h=>{const put=q=>{const [t,e,n]=SKTXT[q];h.innerHTML=`<div class="vz-h"><span class="vz-k">${e}</span><h3>${t}</h3></div><div class="vz-b"></div><p class="vz-n">${n}</p>`;return h.querySelector('.vz-b').clientHeight;};
  // same drawing height for both years, so that "a la mateixa escala" holds at any window size
  const H=Math.min(put(k==='avui'?'2050':'avui'),put(k)),b=h.querySelector('.vz-b');b.dataset.h=H;drawSankey(b,k);};
const VIEWS={mapa:{l:'Mapa'},'flux-avui':{l:'Diagrama de flux',draw:skView('avui')},'flux-2050':{l:'Diagrama de flux',draw:skView('2050')}};
const stMap=document.getElementById('st-map'),vzEl=document.createElement('div'),vsEl=document.createElement('div');
vzEl.className='st-viz';vzEl.id='st-viz';vsEl.className='st-vsw';vsEl.id='st-vsw';stMap.append(vzEl,vsEl);
function setView(v,s){s=s||SCR[ST.i];const vs=s.views||(s.view?[s.view]:['mapa']);if(!VIEWS[v]||!vs.includes(v))v=vs[0];ST.v=v;
  const on=v!=='mapa';document.getElementById('story').classList.toggle('vizon',on);
  vsEl.innerHTML='';vsEl.hidden=true;
  if(on){vzEl.innerHTML='';VIEWS[v].draw(vzEl);}else vzEl.innerHTML='';
  document.querySelectorAll('#st-panel [data-view]').forEach(b=>{const m=b.dataset.view===v;b.innerHTML=`<svg class="ico"><use href="#i-${m?'enrere':'endavant'}"/></svg>`+(m?'Torna al mapa':b.dataset.lab||(b.dataset.lab=b.textContent));b.dataset.to=m?'mapa':b.dataset.view;});}
document.addEventListener('click',e=>{const b=e.target.closest('[data-view]');if(!b||!document.body.classList.contains('storymode'))return;setView(b.dataset.to||b.dataset.view);});
let vzT;window.addEventListener('resize',()=>{clearTimeout(vzT);vzT=setTimeout(()=>{if(ST.v&&ST.v!=='mapa'&&VIEWS[ST.v].draw)VIEWS[ST.v].draw(vzEl);},150);});

/* ===== catàleg de capítols (pòsters, com una plataforma de sèries) ===== */
const SEEN=(()=>{try{return new Set(JSON.parse(localStorage.getItem('sob-seen')||'[]'));}catch(e){return new Set();}})();
function markSeen(id){if(!id||SEEN.has(id))return;SEEN.add(id);try{localStorage.setItem('sob-seen',JSON.stringify([...SEEN]));}catch(e){}}
const NEWIDS=new Set(['consum','origen','fluxavui','flux50','viatjar','vent','tarragones','calcul']);
const ART={dep:{st:sst({sc:'B',fuel:'orig'})},sor:{st:sst({})},int:{st:sst({}),casc:true},ema:{st:sst({metric:'pc'})},
  ref:{only:'Tarragonès'},calc:{mesh:true}};
const ARTCACHE={};
function posterArt(id){if(ARTCACHE[id])return ARTCACHE[id];const a=ART[id]||{soon:true};if(a.svg)return ARTCACHE[id]=a.svg;let fill={};
  if(a.st){const keep={...S};Object.assign(S,a.st);const U=units(a.st);COMS.forEach(c=>fill[c]=colorFor(metricVal(U[c])));for(const k in S)delete S[k];Object.assign(S,keep);}
  else COMS.forEach(c=>fill[c]=a.only?(c===a.only?'var(--futurs-paper)':'rgba(255,255,255,.08)'):a.mesh?'rgba(255,255,255,.04)':'rgba(255,255,255,.07)');
  let lines='';
  if(a.bub)lines=COMS.map(c=>`<circle cx="${CEN[c][0]}" cy="${CEN[c][1]}" r="${Math.sqrt(C[c].pop)/14}" fill="rgba(22,20,15,.45)" stroke="#16140f"/>`).join('');
  if(a.casc){const F=V['C2|com|unit'].m.mixt.f.map(([x,y,v])=>[COMS[x],COMS[y],v]),tot={},met=['Barcelonès',...METRO],g=d3.create('svg:g');F.forEach(([x,,v])=>tot[x]=(tot[x]||0)+v);
    Object.entries(tot).sort((x,y)=>y[1]-x[1]).slice(0,6).forEach(([c])=>{const mine=F.filter(f=>f[0]===c),it=mine.filter(f=>!met.includes(f[1])).map(([,b,v])=>({to:b,v})),mv=d3.sum(mine.filter(f=>met.includes(f[1])),f=>f[2]);if(mv)it.push({to:'Àrea metropolitana',v:mv,at:metroEdge(CEN[c],met)});
      drawSpine(g,c,it,'var(--futurs-ink-dark)',v=>Math.max(3,v/1000*4));});g.selectAll('title').remove();lines=g.html();}
  const st=a.mesh?'rgba(255,255,255,.55)':a.soon?'rgba(255,255,255,.12)':'rgba(22,20,15,.35)';
  let vb='213 45 633 950';if(a.only){const [cx,cy]=CEN[a.only];vb=`${cx-200} ${cy-330} 400 600`;}
  ARTCACHE[id]=`<svg viewBox="${vb}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${COMS.map(c=>`<path d="${OG.paths[c]}" fill="${fill[c]}" stroke="${st}" stroke-width="${a.mesh?1.6:2}"/>`).join('')}${lines}</svg>`;
  return ARTCACHE[id];}
const epTeaser=s=>{try{const d=document.createElement('div');d.innerHTML=s.body();const t=(d.querySelector('p')||d).textContent.trim();return t.length>150?t.slice(0,t.lastIndexOf(' ',148))+'…':t;}catch(e){return '';}};
function poster(c,small){const done=c.ids?c.ids.filter(id=>SEEN.has(id)).length:0,isNew=c.ids&&c.ids.some(id=>NEWIDS.has(id));
  return `<button class="pst${small?' sm':''}${c.ids?'':' soon'}" ${c.ids?`data-pst="${c.id}"`:'disabled'} aria-label="${c.ids?chapLab(c):c.t+' (aviat)'}">
   <span class="pst-art">${posterArt(c.id)}</span>${isNew&&!small?'<span class="pst-new">Episodis nous</span>':''}
   <span class="pst-txt"><span class="pst-n">${c.n?'Capítol '+c.n:c.ids?'Especial':'Aviat'}</span><span class="pst-t">${c.t}</span>${small?'':`<span class="pst-m">${c.ids?c.d:'en preparació'}</span>`}</span>
   ${done?`<span class="pst-bar"><i style="width:${done/c.ids.length*100}%"></i></span>`:''}</button>`;}
function nextUp(){const main=CHAPS.filter(c=>!c.extra);for(const c of main){const id=c.ids.find(x=>!SEEN.has(x));if(id)return {c,i:SCR.findIndex(s=>s.id===id),k:c.ids.indexOf(id)};}return null;}
function catHtml(){const nu=nextUp(),main=CHAPS.filter(c=>!c.extra),ext=CHAPS.filter(c=>c.extra),soon=SOON.map((t,j)=>({id:'soon'+j,t}));
  const row=(t,items,sub)=>`<section class="cat-row"><h3>${t}${sub?`<span>${sub}</span>`:''}</h3><div class="cat-sc">${items.map(c=>poster(c)).join('')}</div></section>`;
  return `<div class="cat-top"><div><div class="cat-k">Sobirania energètica comarcal</div><h2>Tria què vols veure</h2></div><button class="btn" id="cat-x"><svg class="ico"><use href="#i-tancar"/></svg>Tanca</button></div>
   ${nu&&SEEN.size?`<div class="cat-cont"><span>Continua veient</span><button class="btn primary" data-ep="${nu.i}"><svg class="ico"><use href="#i-endavant"/></svg>${chapLab(nu.c)} · episodi ${nu.k+1}: ${SCR[nu.i].t}</button></div>`:`<div class="cat-cont"><span>${SEEN.size&&!nu?'Ja has vist tot el relat. Continua amb els especials, o torna-hi:':'Primera vegada?'}</span><button class="btn primary" data-ep="${firstOf(main[0])}"><svg class="ico"><use href="#i-endavant"/></svg>Comença pel capítol I</button></div>`}
   ${row('El relat',main,'quatre capítols, millor en ordre')}${row('Especials',ext,'per anar més a fons')}${row('Properament',soon)}
   <section class="cat-row cat-x"><h3>Fora del relat</h3><div class="cat-links">${Object.entries(XS).filter(([k])=>['explora','totes','auditoria'].includes(k)).map(([k,x])=>`<button class="btn" data-xs="${k}">${x.act}</button>`).join('')}</div></section>`;}
function detailHtml(c){return `<div class="cd-in"><div class="cd-art">${posterArt(c.id)}<div class="cd-h"><span class="pst-n">${c.n?'Capítol '+c.n:'Especial'}</span><h3>${c.t}</h3><p>${c.d}</p>
   <button class="btn primary" data-ep="${firstOf(c)}"><svg class="ico"><use href="#i-endavant"/></svg>${c.ids.some(id=>SEEN.has(id))?'Torna a començar':'Comença'}</button></div><button class="btn cd-x" id="cd-x"><svg class="ico"><use href="#i-tancar"/></svg></button></div>
   <ol class="cd-ep">${c.ids.map((id,k)=>{const i=SCR.findIndex(s=>s.id===id),s=SCR[i];return `<li><button data-ep="${i}"><b>${k+1}</b><span><em>${s.t}${NEWIDS.has(id)?' <i class="nw">nou</i>':''}${SEEN.has(id)?' <i class="sn">vist</i>':''}</em><small>${epTeaser(s)}</small></span></button></li>`;}).join('')}</ol></div>`;}
const cat=document.createElement('div');cat.className='cat';cat.id='cat';cat.setAttribute('role','dialog');cat.setAttribute('aria-modal','true');cat.setAttribute('aria-label','Capítols');document.body.appendChild(cat);
const cdl=document.createElement('div');cdl.className='cd';cdl.id='cd';cdl.setAttribute('role','dialog');cdl.setAttribute('aria-modal','true');document.body.appendChild(cdl);
function openCat(){cat.innerHTML=catHtml();cat.classList.add('on');document.getElementById('cat-x').focus();}
function closeCat(){cat.classList.remove('on');cdl.classList.remove('on');}
function openDetail(id){const c=CHAPS.find(x=>x.id===id);cdl.innerHTML=detailHtml(c);cdl.classList.add('on');document.getElementById('cd-x').focus();}
document.addEventListener('click',e=>{
  const p=e.target.closest('[data-pst]');if(p){const c=CHAPS.find(x=>x.id===p.dataset.pst),id=c.ids.find(x=>!SEEN.has(x));const i=id?SCR.findIndex(s=>s.id===id):firstOf(c);closeCat();if(!document.body.classList.contains('storymode'))stEnter(i);else stGo(i);return;}
  const ep=e.target.closest('[data-ep]');if(ep){closeCat();if(!document.body.classList.contains('storymode'))stEnter(+ep.dataset.ep);else stGo(+ep.dataset.ep);return;}
  const xs=e.target.closest('[data-xs]');if(xs){closeCat();stExit(xs.dataset.xs);return;}
  if(e.target.closest('#cat-x'))closeCat();if(e.target.closest('#cd-x')||e.target===cdl)cdl.classList.remove('on');});
document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(cdl.classList.contains('on'))cdl.classList.remove('on');else if(cat.classList.contains('on'))closeCat();});
openChaps=openCat;
document.getElementById('st-open-index').onclick=openCat;
function coverChaps(){return `<div class="cv-ch"><div class="cv-ch-h">Tria quin capítol vols veure</div><div class="cv-pst">${CHAPS.filter(c=>!c.extra).map(c=>poster(c,true)).join('')}</div><button class="cv-all" data-allcat="1">Tots els capítols i especials →</button></div>`;}
document.addEventListener('click',e=>{if(e.target.closest('[data-allcat]'))openCat();});
{const _go=stGo;stGo=function(i,push){_go(i,push);markSeen(SCR[ST.i]&&!SCR[ST.i].cover?SCR[ST.i].id:null);};}

/* ===== v6.4 (27/12/2026): polish for a simple, guided story =====
   one message per screen, at most one guided control, no settings in the story */
(()=>{const S_=id=>SCR.find(s=>s.id===id);
 // the map space can show the hourly chart
 VIEWS.dies={l:'Dia a dia',draw:h=>{h.innerHTML=`<div class="vz-h"><span class="vz-k">2050 · un dia real escalat al 2050</span><h3>Hora a hora, l'energia no sempre quadra</h3></div><div class="vz-b vz-d">${days4()}</div><p class="vz-n">Demanda horària de la Generalitat (2025) i eòlica diària de Red Eléctrica, escalades al consum i a les renovables del 2050.</p>`;}};
 const so=S_('sortida');
 so.body=()=>`<p>Una bomba de calor o un cotxe elèctric fan la mateixa feina amb una tercera part de l'energia. Electrificant, el consum baixaria de 167 a 103 TWh, i les renovables previstes en farien un 12% més del que caldria.</p>
   ${big([['−40%','de consum en electrificar'],['112%','el que generarien les renovables previstes',1]])}${skBtn('2050')}`;
 so.src='ICAEN 2023; PLATER i PROENCAT 2050. Elaboració pròpia.';so.more=null;
 const vent={id:'vent',act:so.act,t:'Quan no fa vent',cap:'El 2050 electrificat',map:sst({}),view:'dies',views:['dies'],
  src:'Demanda horària: dades obertes de la Generalitat (2025). Eòlica diària: Red Eléctrica. Emmagatzematge: PROENCAT 2050.',
  body:()=>`<p>El 112% és el balanç de l'any. Hora a hora no quadra: un dia de vent hi ha energia de sobres gairebé tot el dia, i un dia sense vent en falta, fins i tot al juliol.</p>
   <p>Per cobrir aquestes hores caldrà guardar energia i continuar intercanviant electricitat amb la resta de l'Estat i amb França.</p>
   <p class="vz-tip">Tria un dia a sobre del gràfic per comparar-los.</p>`,
  more:`<p>La PROENCAT preveu 3,7 GW de bombament i 3,5 GW de bateries el 2050. Guardar energia en perd una part. El que canviaria respecte d'avui és que, en el balanç de l'any, Catalunya en produiria més de la que fa servir.</p>`};
 SCR.splice(SCR.indexOf(so)+1,0,vent);
 // one message per screen: secondary paragraphs go to "Saber-ne més"
 const fo=S_('fora'),foB=fo.body;
 fo.body=()=>`<p>El 2023, de cada 100 kWh que vam consumir a casa, a la feina o en el transport, 90 sortien de petroli, gas o urani importats. El petroli entra pel port de Tarragona, el gas sobretot pel de Barcelona, i l'urani arriba per carretera a Ascó i Vandellòs.</p>
   ${pairs('D\'on venen les importacions de l\'Estat, 2023 · %',[{l:'petroli cru',c:K.ink},{l:'gas',c:K.mut}],[{l:'Àfrica',v:[30.1,46.3]},{l:'Amèrica del Nord',v:[30.3,20.9]},{l:'Europa i Euràsia',v:[11.3,25.7]},{l:'Centre i Sud-amèrica',v:[16.5,2.7]},{l:'Orient Mitjà',v:[11.7,4.3]}])}${skBtn('avui')}`;
 fo.more=`<p>Les dades de l'Estat diuen d'on ve, i Catalunya compra en aquest mateix mercat. El preu i la seguretat del subministrament depenen de conflictes llunyans, i l'extracció deixa costos en territoris que no veiem.</p>`;
 const co=S_('consum'),coM=co.more;
 co.body=()=>`<p>Un habitant del Barcelonès consumeix ${nf1.format(cpcOf('Barcelonès'))} MWh d'energia l'any, el ${pct(cpcOf('Barcelonès')/CPCM)} de la mitjana de les comarques: la xifra més baixa del país. El Tarragonès, amb la refineria i la petroquímica, en consumeix ${nf0.format(cpcOf('Tarragonès'))}.</p>
   <p>Barcelona no consumeix molt per persona: concentra molta gent en poc territori i no té on produir.</p>
   ${big([[nf1.format(cpcOf('Barcelonès')),'MWh per habitant al Barcelonès'],[nf1.format(CPCM),'mitjana de les comarques']])}`;
 co.more=()=>coM()+`<p>Comptant-hi els turistes (població estacional de l'Idescat), el Barcelonès en consumeix ${nf1.format(C['Barcelonès'].final*1000/N.etca['Barcelonès'])} per habitant i continua sent el més baix.</p>`;
 const cm=S_('comarca');
 cm.map=sst({sc:'B',fuel:'orig',noboxes:true});
 cm.body=()=>{const a=ratioOf(sst({sc:'B',fuel:'orig'}),null),b=ratioOf(sst({}),null);
  return `<p>Mirades una per una, gairebé totes les comarques depenen d'aquesta energia de fora. Catalunya genera el ${pc0(a)} de l'energia que consumeix, si només comptem la que s'origina al seu territori. Les poques comarques en verd són les dels embassaments del Pirineu.</p>
   ${big([[pc0(a),'avui, només el que s\'origina aquí'],[pc0(b),'el 2050, amb renovables i consum electrificat',1]])}`;};
 const po=S_('poblacio'),poM=po.more;
 po.body=()=>`<p>Cap al 2048 Catalunya tindria 8,9 milions d'habitants, gairebé un milió més que avui, i el creixement es concentraria on ja viu més gent. Tot i així, amb el consum electrificat cada persona necessitaria uns 11 MWh l'any, quan avui en fa servir 20.</p>
   ${big([['8,9 M','habitants el 2048 (avui 8,0)'],['11 MWh','per persona i any el 2050 (avui 20)',1]])}`;
 po.more=`<p>La transició pot ser l'ocasió per diversificar l'economia cap a activitats que contaminin menys i deixin més benestar per persona.</p>`+poM;
 const ca=S_('camp'),caB=ca.body,caM=ca.more;
 ca.body=()=>{const h=caB(),ch=h.slice(h.indexOf('<div class="ch">'),h.lastIndexOf('</div>')+6);
  return `<p>Per habitant, la Terra Alta generaria 332 MWh l'any i el Barcelonès quedaria 6 per sota. Les comarques que en tindrien de sobres són sobretot rurals; les que en necessitarien concentren la gent.</p>
   ${ch}
   <p>La relació va en els dos sentits: el camp dona energia, aliments i aigua, i les ciutats concentren hospitals, universitats, el port i l'administració de tot el país. Un pacte just fa visibles els dos sentits, i el territori que acull els parcs n'ha de treure profit.</p>`;};
 ca.more=`<p>No és un paper nou per al camp. Durant segles, la llenya i el carbó vegetal dels boscos van escalfar les cases i els forns de tot el país. La indústria tèxtil es va instal·lar a les colònies del Ter i del Llobregat per aprofitar la força de l'aigua, i a principis del segle XX les centrals del Pirineu ja portaven electricitat a Barcelona. Aquesta vegada no pot ser com quan els embassaments van negar pobles sencers.</p>`+caM;
 const fi=S_('final');
 fi.map=sst({fl:'all'});fi.cap='Catalunya el 2050';
 fi.body=()=>`<p>Avui l'energia es compra fora i es transforma en tres punts del país. El 2050 es tornaria a produir aquí, com quan el país funcionava amb la llenya dels boscos i l'aigua dels rius, però repartida entre moltes comarques i amb tecnologies que ja funcionen.</p>
   <p>L'energia sempre ha estat un projecte de país: com la produïm decideix com de sobirans i resilients som.</p>
   <p class="vz-tip">Vols veure la teva comarca? Al mapa complet pots triar-la i veure'n el balanç.</p>
   <p><button class="btn" data-go="explora"><svg class="ico"><use href="#i-mapa"/></svg>Obrir el mapa complet</button></p>`;
 const ta=S_('tarragones'),taB=ta.body;ta.body=()=>taB().replace(/<p>La petroquímica continuaria[^<]*<\/p>/,'');
 // cover: one entry point (the posters) plus "start"; the map stays in the header
 const iv=S_('inici'),ivB=iv.body;iv.body=()=>ivB().replace(/<button class="btn" data-go="explora">[\s\S]*?<\/button>/,'');
 // what is drawn on the map: no settings badges, no units outside the map unless the screen needs them
 const SHOW={sortida:['marina'],vent:['marina'],viatjar:['marina'],final:['marina']};
 window.stCalm=()=>{const on=document.body.classList.contains('storymode')&&!ST.x,sh=on?(SHOW[SCR[ST.i].id]||[]):null;
  nb.style('display',on&&!EXTB.has(P)?'none':null);
  if(on&&!sh.includes('marina'))gOff.style('display','none');
  gBox.selectAll('g.bx').style('display',b=>on&&b&&b.k===XK&&SCR[ST.i].id!=='fora'&&!EXTB.has(XK)?'none':null);
  [gGate,gGateL,gFlow,gCase].forEach(g=>g.selectAll('path,text,g').filter(d=>d&&typeof d==='object').style('display',d=>on&&(d.a===XK||d.b===XK||d.a===P||d.b===P||(d.a==='marina'&&!sh.includes('marina')))?'none':null));};
 render=(f=>function(){f.apply(this,arguments);try{stCalm();}catch(e){}})(render);
})();

/* ===== v6.5 (27/12/2026): one visual per screen. No switches: the Sankey diagrams are screens of their own,
   and each text explains only what its visual shows. Secondary charts go to "Saber-ne més". ===== */
(()=>{const S_=id=>SCR.find(s=>s.id===id);
 const skv=(k,n)=>{const L=N.sankey[k];return Math.max(d3.sum(L.filter(l=>l[0]===n),l=>l[2]),d3.sum(L.filter(l=>l[1]===n),l=>l[2]));};
 const t1=v=>nf1.format(v), t0=v=>nf0.format(v);
 const SRC0=N.sankey.avui.filter(l=>!N.sankey.avui.some(m=>m[1]===l[0])).map(l=>l[0]),TOT0=d3.sum([...new Set(SRC0)],n=>skv('avui',n));
 const SEC=['Llars','Serveis','Indústria','Primari','Transport'],USE0=d3.sum(SEC,n=>skv('avui',n));
 const fo=S_('fora');
 fo.body=()=>`<p>El 2023, de cada 100 kWh que vam consumir a casa, a la feina o en el transport, 90 sortien de petroli, gas o urani importats.</p>
   <p>El mapa mostra per on entren: el petroli pel port de Tarragona, el gas sobretot pel de Barcelona, i l'urani per carretera fins a Ascó i Vandellòs.</p>
   ${big([['141','TWh de petroli, pel port de Tarragona'],['53','TWh de gas, pel port de Barcelona']])}`;
 fo.more=()=>`<p>Les dades de l'Estat diuen d'on ve, i Catalunya compra en aquest mateix mercat. El preu i la seguretat del subministrament depenen de conflictes llunyans, i l'extracció deixa costos en territoris que no veiem.</p>
   ${pairs('D\'on venen les importacions de l\'Estat, 2023 · %',[{l:'petroli cru',c:K.ink},{l:'gas',c:K.mut}],[{l:'Àfrica',v:[30.1,46.3]},{l:'Amèrica del Nord',v:[30.3,20.9]},{l:'Europa i Euràsia',v:[11.3,25.7]},{l:'Centre i Sud-amèrica',v:[16.5,2.7]},{l:'Orient Mitjà',v:[11.7,4.3]}])}`;
 delete fo.views;
 const fa={id:'fluxavui',act:fo.act,t:'On acaba l\'energia que importem',cap:'',map:sst({sc:'B',fuel:'orig',noboxes:true}),view:'flux-avui',views:['flux-avui'],
  src:'ICAEN, Balanç energètic de Catalunya 2023. Elaboració pròpia.',
  body:()=>`<p>El diagrama segueix l'energia d'un any, d'esquerra a dreta. A l'esquerra, d'on surt: ${t0(skv('avui','Petroli importat'))} TWh de petroli, ${t0(skv('avui','Gas importat'))} de gas, ${t0(skv('avui','Urani importat'))} d'urani i només ${t0(skv('avui','Renovables catalanes'))} de renovables catalanes.</p>
   <p>Al mig, en què es converteix. A la dreta, qui la fa servir: el transport i la indústria se n'emporten el ${pct((skv('avui','Transport')+skv('avui','Indústria'))/USE0)}.</p>
   ${big([[t0(skv('avui','Transport')),'TWh per al transport, gairebé tot petroli'],[pct(skv('avui','Renovables catalanes')/TOT0),'surt de renovables catalanes',1]])}`};
 SCR.splice(SCR.indexOf(fo)+1,0,fa);
 const tr=S_('transforma'),trM=tr.more;
 tr.body=()=>`<p>L'energia importada s'ha de transformar abans de fer-la servir. Les línies negres són els carburants de la refineria de Tarragona, que en fa la major part dels que es cremen a Catalunya. Les blaves, l'electricitat d'Ascó i Vandellòs, que en fan la meitat.</p>
   <p>Arriben a totes les comarques. Tres punts concentren els riscos, les emissions i els residus d'una energia que es fa servir a tot arreu.</p>`;
 tr.more=()=>trM()+`<p>Per disposar de 161 TWh, el sistema en mou 292, i 61 es perden pel camí.</p>`+sbar('Energia que entra i on va, 2023 · TWh',[{l:'entra',segs:[{v:140.7,c:K.ink,l:'petroli'},{v:70.9,c:K.sand,l:'urani'},{v:52.6,c:K.mut,l:'gas'},{v:17.3,c:K.t2,l:'renovables'},{v:10.7,c:K.gh,l:'electricitat i altres'}]},{l:'on va',segs:[{v:161,c:K.t3,l:'ús final'},{v:61,c:K.loss,l:'es perd'},{v:35,c:K.gh,l:'química'},{v:26,c:K.gh,l:'vaixells i avions'},{v:9,c:K.loss,l:'xarxa i consums propis'}]}]);
 const so=S_('sortida');delete so.views;
 so.body=()=>`<p>Amb les renovables previstes per al 2050 i el consum electrificat, el mapa canvia de color. En verd, les comarques que generarien més energia de la que consumeixen; en gris, les que en necessitarien d'altres.</p>
   <p>Electrificar estalvia energia: una bomba de calor o un cotxe elèctric fan la mateixa feina amb una tercera part. El consum baixaria de 167 a 103 TWh, i les renovables en farien un 12% més.</p>
   ${big([['−40%','de consum en electrificar'],['112%','el que generarien les renovables previstes',1]])}`;
 const f5={id:'flux50',act:so.act,t:'El 2050, tot passa per l\'electricitat',cap:'',map:sst({}),view:'flux-2050',views:['flux-2050'],
  src:'PLATER i PROENCAT 2050; consum electrificat. Elaboració pròpia.',
  body:()=>`<p>El mateix diagrama, a la mateixa escala que el d'avui. A l'esquerra ja no hi ha importacions: eòlica terrestre (${t0(skv('2050','Eòlica terrestre'))} TWh), solar al sòl (${t0(skv('2050','Solar en sòl agrari i natural')+skv('2050','Solar en sòl artificialitzat'))}), solar a les teulades (${t0(skv('2050','Solar en teulades'))}) i eòlica marina (${t0(skv('2050','Eòlica marina'))}).</p>
   <p>Gairebé tot es converteix en electricitat abans d'arribar a les llars, les empreses i el transport. El diagrama és més estret perquè electrificar fa la mateixa feina amb menys energia, i encara en sobra.</p>
   ${big([[t0(skv('2050','Electricitat')),`TWh d'electricitat, ${nf1.format(skv('2050','Electricitat')/skv('avui','Electricitat'))} vegades la d'avui`],[t0(skv('2050','Excedent')),'TWh que sobren',1]])}`};
 SCR.splice(SCR.indexOf(so)+1,0,f5);
 const ta=S_('tarragones'),taB=ta.body;
 ta.body=()=>{const h=taB();const i=h.indexOf('<div class="ch');const j=h.indexOf('</div></div>',i);return (i>0&&j>0?h.slice(0,i)+h.slice(j+12):h)+`<p>Al mapa, les comarques veïnes que cobririen aquest dèficit amb els seus excedents.</p>`;};
 const taM=ta.more;ta.more=()=>{const t=C['Tarragonès'];return (taM?(typeof taM==='function'?taM():taM):'')+sbar(`Consum del Tarragonès avui · TWh`,[{l:'2023',segs:[{v:t.refgas/1000,c:K.ink,l:'gasos de refineria'},{v:(t.cons.ind-t.refgas)/1000,c:K.mut,l:'resta d\'indústria'},{v:t.cons.transp/1000,c:K.sand,l:'transport'},{v:(t.cons.serv+t.cons.llar+t.cons.prim)/1000,c:K.gh,l:'llars i serveis'}]}]);};
})();

/* ===== v6.6 (27/12/2026): "De cada 100 kWh" and "Comarca a comarca" merged; the origin of imports gets its own screen ===== */
(()=>{const S_=id=>SCR.find(s=>s.id===id),fo=S_('fora'),cm=S_('comarca');
 fo.map=sst({sc:'B',fuel:'orig'});
 fo.body=()=>{const a=ratioOf(sst({sc:'B',fuel:'orig'}),null);
  return `<p>El 2023, de cada 100 kWh que vam consumir a casa, a la feina o en el transport, 90 sortien de petroli, gas o urani importats.</p>
   <p>Per això el mapa és gairebé tot negre: comptant només l'energia que s'origina al seu territori, gairebé cap comarca s'abasteix. Les poques en verd són les dels embassaments del Pirineu. Les caixes mostren per on entra la resta: el petroli pel port de Tarragona, el gas sobretot pel de Barcelona, i l'urani per carretera fins a Ascó i Vandellòs.</p>
   ${big([[pc0(a),'de l\'energia que consumim s\'origina a Catalunya'],['141','TWh de petroli entren pel port de Tarragona']])}`;};
 fo.src='ICAEN, Balanç energètic de Catalunya 2023; dades municipals d\'electricitat i gas i carburants (ICAEN, CORES).';
 fo.more=cm.more;
 SCR.splice(SCR.indexOf(cm),1);
 VIEWS.origen={l:'Origen',draw:h=>{h.innerHTML=`<div class="vz-h"><span class="vz-k">2023 · % de les importacions de l'Estat</span><h3>D'on venen el petroli i el gas</h3></div><div class="vz-b vz-o">${pairs('',[{l:'petroli cru',c:K.ink},{l:'gas',c:K.mut}],[{l:'Àfrica',v:[30.1,46.3]},{l:'Amèrica del Nord',v:[30.3,20.9]},{l:'Europa i Euràsia',v:[11.3,25.7]},{l:'Centre i Sud-amèrica',v:[16.5,2.7]},{l:'Orient Mitjà',v:[11.7,4.3]}])}</div><p class="vz-n">CORES, importacions de cru i de gas natural 2023, conjunt de l'Estat. L'urani no hi surt: CORES només publica els orígens del petroli i el gas.</p>`;}};
 const og={id:'origen',act:fo.act,t:'Comprem en un mercat llunyà',cap:'',map:sst({sc:'B',fuel:'orig',noboxes:true}),view:'origen',views:['origen'],
  src:'CORES, importacions de cru i de gas natural 2023 (conjunt de l\'Estat).',
  body:()=>`<p>Catalunya compra el petroli i el gas al mateix mercat que la resta de l'Estat. El petroli cru arriba sobretot d'Àfrica i d'Amèrica del Nord, gairebé un terç de cada lloc. El gas ve sobretot d'Àfrica, i una quarta part d'Europa i Euràsia.</p>
   <p>El preu i la seguretat del subministrament depenen de conflictes llunyans, i l'extracció deixa costos en territoris que no veiem.</p>
   ${big([['30%','del petroli ve d\'Àfrica, i un altre 30%, d\'Amèrica del Nord'],['46%','del gas ve d\'Àfrica',1]])}`};
 SCR.splice(SCR.indexOf(fo)+1,0,og);
 S_('fluxavui').body=(f=>()=>f())(S_('fluxavui').body);
})();

/* ===== v6.14 (29/12/2026): "No tot va a Barcelona" merged into "Prou energia, però no on la necessitem" (Jan) ===== */
(()=>{const s=SCR.find(x=>x.id==='viatjar'),mt=d3.sum(METRO,m=>RECV[m]),B=RECV['Barcelonès'],T=RECV['Tarragonès'];
 s.body=()=>`<p>El 2050, 30 comarques generarien més energia de la que consumeixen. A les altres 13, on viu el 78% de la població, en faltaria. Cada any canviarien de comarca uns ${nf0.format(TRV/1000)} TWh.</p>
   <p>No tot va a Barcelona: les línies dels sis proveïdors més grans arriben a tota l'àrea metropolitana i al Tarragonès.</p>
   ${big([['3 de cada 10','kWh que canvien de comarca van al Barcelonès']])}
   ${sbar(`On acaben els ${nf0.format(TRV/1000)} TWh que canvien de comarca`,[{l:'2050',segs:[{v:B/1000,c:K.ink,l:'Barcelonès'},{v:mt/1000,c:K.mut,l:'resta metropolitana'},{v:T/1000,c:K.sand,l:'Tarragonès'},{v:(TRV-B-mt-T)/1000,c:K.gh,l:'altres'}]}])}
   <p>Dependre d'altres comarques es pot negociar i planificar.</p>`;
 s.more=()=>`<p>Avui depenem de països llunyans; el 2050 dependríem sobretot d'altres comarques.</p><p>Abans de cedir-ne, cada comarca cobreix el seu consum: el ${pct(NH.self/NH.c2_cons)} de l'energia es produeix i es consumeix a la mateixa comarca. Comptant-la, el ${pct(NH.near_incl_self)} es cobreix dins la comarca o a dues fronteres com a molt.</p>
   ${hist('Quantes fronteres creua cada kWh que canvia de comarca',[{l:'1',v:N.H.bydist['1']*100},{l:'2',v:N.H.bydist['2']*100},{l:'3',v:N.H.bydist['3']*100},{l:'4 o més',v:N.H.bydist['4']*100}])}
   <p>És una manera de repartir l'excedent, no el camí físic de l'electricitat, que segueix les línies de transport. El balanç és anual: no diu si a cada hora hi ha prou energia ni si les línies elèctriques tenen prou capacitat. Això ho tractarà el capítol sobre la xarxa.</p>
   <p>L'àrea metropolitana són aquí el Barcelonès, els dos Vallesos, el Baix Llobregat i el Maresme. Al mapa complet, tocant una comarca se'n veuen els fluxos un per un.</p>`;
 // old links to merged screens
 const old={cascada:'viatjar',comarca:'fora'}[location.hash.slice(1)];if(old)history.replaceState(null,'','#'+old);
 // hover label: always inside the visible map area; below the pointer when there is no room above
 showTip=(f=>function(e,c){f(e,c);const r=mapbox.getBoundingClientRect(),st=document.body.classList.contains('storymode'),box=st?document.getElementById('st-map').getBoundingClientRect():{left:0,right:innerWidth,top:0,bottom:innerHeight},m=6;
   tip.style.whiteSpace='nowrap';tip.style.maxWidth='';const L=Math.max(0,box.left)+m,R=Math.min(innerWidth,box.right)-m,T=Math.max(0,box.top)+m;
   if(tip.offsetWidth>R-L){tip.style.whiteSpace='normal';tip.style.maxWidth=(R-L)+'px';}
   const w=tip.offsetWidth,h=tip.offsetHeight,x=Math.max(L+w/2,Math.min(R-w/2,e.clientX));let y=e.clientY-12;if(y-h<T)y=e.clientY+20+h;
   tip.style.left=(x-r.left)+'px';tip.style.top=(y-r.top)+'px';})(showTip);
})();

/* ===== v7.0 (29/12/2026): the story in 8 episodes; origin, population and the hourly chart become specials (Jan) ===== */
(()=>{const S_=id=>SCR.find(s=>s.id===id),t0=v=>nf0.format(v),t1=v=>nf1.format(v),SEC=['Llars','Serveis','Indústria','Primari','Transport'];
 const skv=(k,n)=>{const L=N.sankey[k];return Math.max(d3.sum(L.filter(l=>l[0]===n),l=>l[2]),d3.sum(L.filter(l=>l[1]===n),l=>l[2]));};
 const use=k=>d3.sum(SEC,n=>skv(k,n)),U0=use('avui'),U5=use('2050'),src0=['Petroli importat','Gas importat','Urani importat','Electricitat importada','Renovables catalanes'],T0=d3.sum(src0,n=>skv('avui',n));
 const fos=d3.sum(src0.slice(0,3),n=>skv('avui',n))/T0,ele=skv('avui','Electricitat importada')/T0,POP=d3.sum(COMS,c=>C[c].pop),even=c=>(C[c].final-CPCM*C[c].pop/1000)/1000,sg=v=>(v<0?'−':'+')+t0(Math.abs(v));

 // 1
 let s=S_('fora');
 s.body=()=>`<p>El 2023, de cada 100 kWh que vam fer servir, 90 venien de fora: ${t0(fos*100)} de petroli, gas i urani, i ${t0(ele*100)} d'electricitat importada.</p>
   <p>Per això el mapa és gairebé tot negre: poques comarques generen, amb recursos propis, tanta energia com consumeixen. Les que ho fan, en verd, tenen salts d'aigua o molt de vent i poca població.</p>
   ${big([['90%','de l\'energia ve de fora'],['10%','són renovables catalanes',1]])}`;
 s.more=(m=>`<p>El petroli entra pel port de Tarragona, el gas sobretot pel de Barcelona, i l'urani per carretera fins a Ascó i Vandellòs. Les caixes compten tot el que entra, també el que es perd o torna a sortir.</p>${m}`)(s.more);
 // 2
 s=S_('fluxavui');
 s.body=()=>`<p>Dels 292 TWh que Catalunya importa i genera, només ${t0(U0)} acaben fent servei. Uns 70 es perden pel camí: en forma de calor quan l'urani es converteix en electricitat o el petroli en carburants, i a la xarxa. La resta és el petroli que la química fa servir com a matèria primera i el que carreguen els vaixells i avions internacionals.</p>
   <p>De tota l'energia que es fa servir, el transport i la indústria se n'emporten el ${pct((skv('avui','Transport')+skv('avui','Indústria'))/U0)}, i la major part és d'origen fòssil.</p>
   ${big([[t0(U0),'TWh fets servir el 2023'],[t0(skv('avui','Transport')),'TWh per al transport, gairebé tot petroli']])}`;
 // 3
 s=S_('transforma');s.cap='D\'on surten els carburants i l\'electricitat nuclear';
 s.body=()=>`<p>L'energia importada s'ha de transformar abans de fer-la servir. La refineria de Tarragona (1) fa la major part dels carburants que es cremen a Catalunya. Ascó (2) i Vandellòs (3) fan la meitat de l'electricitat.</p>
   <p>Tres punts concentren els riscos, les emissions i els residus d'una energia que es fa servir a tot arreu.</p>
   ${big([['82%','dels productes petrolífers, a la refineria'],[pct(skv('avui','Urani importat')/skv('avui','Electricitat')),'de l\'electricitat, a Ascó i Vandellòs']])}`;
 s.more=(m=>()=>`<p>Al mapa, les línies van a quatre grans zones. Les comarques del Camp i l'Ebre també en reben, però són tan a prop que no s'hi dibuixen. Els totals sumen carburants de la refineria i electricitat nuclear.</p>`+m())(s.more);
 // 4
 s=S_('consum');s.t='On es consumeix menys per persona? A Barcelona';
 s.body=()=>`<p>Un habitant del Barcelonès consumeix ${t1(cpcOf('Barcelonès'))} MWh d'energia l'any, la xifra més baixa del país. La mitjana de les comarques és ${t1(CPCM)}. Al Tarragonès, amb la refineria i la petroquímica, són ${t0(cpcOf('Tarragonès'))}.</p>
   <p>Si l'energia es repartís igual entre tots els habitants, al Barcelonès n'hi tocarien ${t0(-even('Barcelonès'))} TWh més dels que consumeix, i al Tarragonès ${t0(even('Tarragonès'))} menys. Les fàbriques d'unes comarques treballen per a tothom.</p>
   ${big([[sg(even('Barcelonès')),'TWh al Barcelonès, respecte d\'un repartiment igual'],[sg(even('Tarragonès')),'TWh al Tarragonès']])}`;
 // 5
 s=S_('flux50');s.t='La sortida: electrificar amb renovables';
 s.body=()=>`<p>El mateix diagrama, el 2050 i a la mateixa escala. Una bomba de calor o un cotxe elèctric fan la mateixa feina amb una tercera part de l'energia: el consum baixaria de ${t0(U0)} a ${t0(U5)} TWh.</p>
   <p>El vent i el sol passarien a ser les fonts principals, i les renovables previstes generarien un 12% més del que caldria en un any.</p>
   ${big([['−'+t0((1-U5/U0)*100)+'%','de consum'],['112%','del que caldria, amb les renovables previstes',1]])}`;
 s.more=()=>`<p>El model manté l'activitat i la població d'avui. Una part de la baixada ve de suposar que la refineria tanca i deixa de cremar els seus gasos (11 TWh). El 112% compta les pèrdues de la xarxa i la calor renovable.</p><p>El diagrama no inclou el petroli de la química ni el dels vaixells i avions internacionals, que encara caldria importar.</p>`;
 s.src='ICAEN 2023; PLATER i PROENCAT 2050. Elaboració pròpia.';
 // 6
 s=S_('viatjar');s.body=(f=>()=>f())(s.body);s.more=(m=>()=>m().replace("Al mapa complet, tocant","Els sis proveïdors dibuixats cedeixen el 55% del total. Al mapa complet, tocant"))(s.more);
 // 7
 s=S_('pendent');s.t='El que encara no està resolt';
 s.body=()=>`<p><b>El petroli que no es crema aquí.</b> La química de Tarragona en fa servir 35 TWh com a matèria primera, i els vaixells i avions internacionals en carreguen 26. Electrificar no ho resol: el 2050 encara caldria importar-lo o trobar-hi un substitut.</p>
   ${sbar('Petroli que encara caldria · TWh l\'any',[{l:'total',segs:[{v:35.1,c:K.ink,l:'química'},{v:25.8,c:K.mut,l:'vaixells i avions'}]}])}
   <p><b>Els dies sense vent.</b> El 112% és el balanç de tot l'any. Hi hauria hores amb energia de sobres i hores en què en faltaria: caldrà guardar-ne i intercanviar-ne amb els veïns.</p>`;
 s.more=`<p>L'especial «Quan no fa vent» mostra quatre dies reals, hora a hora.</p>`;
 // 8
 s=S_('camp');s.t='El camp i la ciutat es necessiten';s.cap='Energia que sobraria o faltaria per habitant, 2050';
 s.body=(f=>()=>{const h=f(),box=document.createElement('div');box.innerHTML=h.slice(h.indexOf('<div class="ch">'),h.lastIndexOf('</div>')+6);const rw=[...box.querySelectorAll('.ch-row')].find(x=>x.textContent.trim()==='consum');if(rw){rw.nextElementSibling.remove();rw.remove();}const ch=box.innerHTML;
  return `<p>El 2050, l'energia sortiria sobretot de comarques rurals i es faria servir on viu la gent. A la Terra Alta en sobrarien ${nf0.format(V['C2|com|unit'].bal['Terra Alta']/C['Terra Alta'].pop*1000)} MWh per habitant; al Barcelonès en faltarien 6.</p>${ch}
   <p>La relació va en els dos sentits: el camp dona energia, aliments i aigua; la ciutat, hospitals, universitats i administració. Com se'n reparteixen els beneficis i els costos encara s'ha de decidir.</p>
   <p><button class="btn" data-go="explora"><svg class="ico"><use href="#i-mapa"/></svg>Busca la teva comarca al mapa</button></p>`;})(s.body);
 // specials
 s=S_('origen');s.t='D\'on venen el petroli i el gas?';
 s=S_('vent');s.body=()=>`<p>Les renovables previstes generarien en un any el 112% del que caldria. Però hora a hora no quadra: un dia de vent hi ha energia de sobres gairebé tot el dia, i un dia sense vent en falta, fins i tot al juliol.</p>
   <p>Per cobrir aquestes hores caldrà guardar energia i continuar intercanviant electricitat amb la resta de l'Estat i amb França.</p><p class="vz-tip">Tria un dia a sobre del gràfic per comparar-los.</p>`;
 s=S_('poblacio');s.t='I si som més?';
 const pc0=U0*1e6/POP,pc5=U5*1e6/POP,xt=(8.9e6-POP)*pc5/1e6*1.089;
 s.body=()=>`<p>Cap al 2048 Catalunya tindria 8,9 milions d'habitants, gairebé un milió més que avui, i el creixement es concentraria on ja viu més gent.</p>
   <p>El nostre càlcul no ho inclou: manté la població i l'activitat d'avui, i el consum per persona baixa de ${t0(pc0)} a ${t0(pc5)} MWh només per l'electrificació. Si els nous habitants consumissin el mateix, caldrien uns ${t0(xt)} TWh més: gairebé tot el marge de 13 que deixen les renovables previstes.</p>
   ${big([['+0,9 M','d\'habitants el 2048'],['+'+t0(xt),'TWh l\'any, aproximadament']])}`;
 s.more=(m=>`<p>Aquí el consum per persona inclou també el que no és de cap comarca, com els camions de pas i l'aviació interior. Per això és més alt que la mitjana de les comarques (${t1(CPCM)} MWh).</p>`+m)(s.more);
 s=S_('tarragones');s.t='Què passa si tanca la refineria?';s.body=(f=>()=>f().replace('les comarques veïnes que cobririen','les comarques que cobririen'))(s.body);
 s=S_('calcul');s.body=(f=>()=>f().replace('Totes les xifres surten de fonts oficials i es poden reproduir.','Les dades de partida són de fonts oficials. El repartiment per comarques i el balanç del 2050 són càlcul propi, i es poden reproduir.').replace('comprovacions contra fonts oficials i del model','comprovacions: 33 superades i 1 diferència explicada').replace('Només dues decisions canvien el relat','Dues decisions canvien molt el resultat'))(s.body);

 // order: the story first, then the specials
 const order=['inici','fora','fluxavui','transforma','consum','flux50','viatjar','pendent','camp','origen','vent','poblacio','tarragones','calcul'],keep=order.map(S_);SCR.splice(0,SCR.length,...keep);
 CHAPS.splice(0,CHAPS.length,
  {id:'dep',n:'I',t:'Dependència',d:'D\'on ve l\'energia, qui la transforma i qui la consumeix.',ids:['fora','fluxavui','transforma','consum']},
  {id:'sor',n:'II',t:'La sortida',d:'Electrificar i fer-ho amb renovables.',ids:['flux50']},
  {id:'int',n:'III',t:'Interdependència',d:'Prou energia, però no on la necessitem.',ids:['viatjar','pendent']},
  {id:'ema',n:'IV',t:'Emancipació',d:'El camp i la ciutat es necessiten.',ids:['camp']},
  {id:'ori',t:'D\'on venen el petroli i el gas?',d:'Les importacions, per continents.',ids:['origen'],extra:true},
  {id:'ven',t:'Quan no fa vent',d:'Quatre dies reals, hora a hora.',ids:['vent'],extra:true},
  {id:'pob',t:'I si som més?',d:'La població del 2048 i el marge de les renovables.',ids:['poblacio'],extra:true},
  {id:'ref',t:'Què passa si tanca la refineria?',d:'El Tarragonès avui i el 2050.',ids:['tarragones'],extra:true},
  {id:'calc',t:'Com ho hem calculat?',d:'Fonts, supòsits, comprovacions i límits.',ids:['calcul'],extra:true});
 SCR.forEach(x=>{const c=CHAPS.find(y=>y.ids.includes(x.id));if(c)x.act=chapLab(c);});
 SOON.splice(0,SOON.length,'Avions i vaixells','Quant territori ocupa la transició?');NEWIDS.clear();
 const bar=(y,w,c)=>`<rect x="40" y="${y}" width="${w}" height="26" fill="${c}"/>`,sv=(b)=>`<svg viewBox="0 0 400 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="600" fill="#24201b"/>${b}</svg>`;
 ART.ori={svg:sv([[30.1,46.3],[30.3,20.9],[11.3,25.7],[16.5,2.7],[11.7,4.3]].map(([a,b],i)=>bar(70+i*72,a*7,'#cfc7b7')+bar(98+i*72,b*7,'#8a8f99')).join(''))};
 ART.ven={svg:sv('<path d="M0,360 L70,360 C120,360 130,110 200,110 C270,110 280,360 330,360 L400,360 L400,400 L0,400Z" fill="#c9b27c"/><rect y="352" width="400" height="60" fill="var(--sur3)"/><path d="M0,235 C60,265 90,190 140,190 C230,205 280,175 320,165 C360,165 380,205 400,225" fill="none" stroke="#fff" stroke-width="7"/>')};
 ART.pob={st:sst({}),bub:true};
 const old={sortida:'flux50',final:'just'}[location.hash.slice(1)];if(old)history.replaceState(null,'','#'+old);

 // scales with a reference point
 const scale=()=>{const m=S.metric,B=BINS[m],col=B.cols||STEPS.map(x=>`var(${x})`),n=col.length,pc=i=>i/n*100;
  const D={aut:{t:'Energia generada respecte de la consumida',k:['¼','½','igual','×2','×5','×10'],r:3,a:['n\'hi falta','n\'hi sobra']},
   bal:{t:'Energia que sobra o falta, TWh l\'any',k:['−5','−1','0','+1','+3','+10'],r:3,a:['n\'hi falta','n\'hi sobra']},
   pc:{t:'Energia que sobra o falta, MWh per habitant',k:['−20','−5','0','+5','+25','+100'],r:3,a:['n\'hi falta','n\'hi sobra']},
   cpc:{t:'Consum per habitant, MWh l\'any',k:['12','16','20','30','50'],r:2+(CPCM-16)/4,mark:`mitjana ${t1(CPCM)}`}}[m];
  return `<div class="lg"><span class="lg-t">${D.t}</span><div class="lg-s"><div class="lg-a">${D.mark?`<b style="left:${pc(D.r)}%">${D.mark} ▾</b>`:`<span style="right:${100-pc(D.r)}%">◀ ${D.a[0]}</span><span style="left:${pc(D.r)}%">${D.a[1]} ▶</span>`}</div>
   <div class="lg-r">${col.map(c=>`<i style="background:${c}"></i>`).join('')}</div><div class="lg-k">${D.k.map((k,i)=>`<span class="${!D.mark&&i+1===D.r?'ref':''}" style="left:${pc(i+1)}%">${k}</span>`).join('')}</div></div></div>`;};
 const line=(v,k,c,l)=>{let z=.7;try{z=svg.node().getScreenCTM().a;}catch(e){}return `<span class="lg-l"><i style="height:${Math.max(1,v*k*z).toFixed(1)}px;background:${c}"></i>${l}</span>`;};
 stLegend=(f=>function(){const el=document.getElementById('st-leg');if(S.fl==='casc'&&!S.sel){f();return;}
  if(S.only){el.innerHTML='';return;}
  if(S.plants){el.innerHTML=line(10,.8,'#4a3f33','10 TWh de carburants')+line(10,.8,'var(--elec)','10 TWh d\'electricitat nuclear');return;}
  setSteps();const flow=S.sc!=='B'&&(S.fl==='all'||S.sel);el.innerHTML=(S.sel&&!ST.x?'':scale())+(flow?line(S.sel?1:5,2.2,S.sel?'var(--elec)':'var(--futurs-ink)',S.sel?'1 TWh':'5 TWh')+(S.sel&&!PH?line(FW(10)/2.2,2.2,'var(--elec)','0,01'):''):'');})(stLegend);
 // story maps: only the boxes the text talks about
 render=(f=>function(){f.apply(this,arguments);const id=document.body.classList.contains('storymode')&&!ST.x?SCR[ST.i].id:null,hide=id==='transforma'?['fora','gas']:id==='fora'?['fora']:[];if(!hide.length)return;
  gBox.selectAll('g.bx').filter(b=>b&&hide.includes(b.k)).style('display','none');[gGate,gGateL].forEach(g=>g.selectAll('path,text,g').filter(d=>d&&(hide.includes(d.a)||hide.includes(d.b))).style('display','none'));})(render);
})();

/* ===== v7.2 (30/12/2026): columns by population (width) and consumption per person (height); imported electricity back on screen 1 ===== */
(()=>{const S_=id=>SCR.find(s=>s.id===id),even=c=>(C[c].final-CPCM*C[c].pop/1000)/1000;
 const L=COMS.map(c=>({c,p:C[c].pop,v:cpcOf(c)})).sort((a,b)=>a.v-b.v),PT=d3.sum(L,d=>d.p);
 const HINT='Toca una columna, o una comarca al mapa, per veure\'n la xifra.';
 function colChart(){const W=innerWidth<=900?370:540,H=innerWidth<=900?152:212,t=4,b=24,h=H-t-b,ym=100,y=v=>t+h*(1-v/ym),f=n=>n.toFixed(1);let x=0;
  const D=L.map(d=>{const w=d.p/PT*W,o={...d,x,w};x+=w;return o;}),B=BINS.cpc,cl=v=>{let i=0;while(i<B.edges.length&&v>=B.edges[i])i++;return B.cols[i];},ya=y(CPCM),bc=D.find(d=>d.c==='Barcelonès'),tg=D.find(d=>d.c==='Tarragonès');
  return `<div class="ch pcc"><div class="ch-t">${innerWidth<=900?'Alçada: consum. Amplada: població':'Consum per persona (alçada) i població (amplada), 2023'}</div>
   <svg viewBox="0 0 ${W} ${H}" style="width:100%;display:block;touch-action:pan-y" role="img" aria-label="Columnes per comarca: el Barcelonès, amb molta població, consumeix ${nf1.format(bc.v)} MWh per persona; el Tarragonès, ${nf0.format(tg.v)}; la mitjana és ${nf1.format(CPCM)}">
   ${D.map(d=>`<rect class="pc" data-c="${d.c}" x="${f(d.x)}" y="${f(y(d.v))}" width="${f(Math.max(.8,d.w))}" height="${f(y(0)-y(d.v))}" fill="${cl(d.v)}" stroke="var(--futurs-ink)" stroke-width=".5"/>`).join('')}
   <rect x="${f(bc.x+1)}" y="${f(ya)}" width="${f(bc.w-2)}" height="${f(y(bc.v)-ya)}" fill="none" stroke="var(--futurs-transitar)" stroke-width="1.5" stroke-dasharray="4 3"/>
   <line x1="0" x2="${W}" y1="${f(ya)}" y2="${f(ya)}" stroke="var(--futurs-ink)" stroke-width="1.2"/><line x1="0" x2="${W}" y1="${f(y(0))}" y2="${f(y(0))}" stroke="var(--futurs-ink)" stroke-width="1"/>
   <text x="${f(W*.42)}" y="${f(ya-6)}">mitjana: ${nf1.format(CPCM)} MWh</text>
   <text x="${f(bc.x+bc.w/2)}" y="${f(ya-6)}" text-anchor="middle" class="g">−${nf0.format(-even('Barcelonès'))} TWh</text>
   <text x="${f(bc.x+bc.w/2)}" y="${H-8}" text-anchor="middle"><tspan class="b">Barcelonès</tspan> ${nf1.format(bc.v)}</text>
   <text x="${f(tg.x-8)}" y="${f(y(tg.v)+11)}" text-anchor="end"><tspan class="b">Tarragonès</tspan> ${nf0.format(tg.v)} MWh per persona</text>
   <text x="${f(tg.x-8)}" y="${f(y(tg.v)+28)}" text-anchor="end" class="g">+${nf0.format(even('Tarragonès'))} TWh</text>
   <rect class="hit" x="0" y="0" width="${W}" height="${H}" fill="transparent"/></svg><p class="pcc-r">${HINT}</p></div>`;}
 const pick=e=>{const h=e.target.closest&&e.target.closest('.pcc .hit');if(!h)return;const sv=h.ownerSVGElement,r=sv.getBoundingClientRect(),q=(e.clientX-r.left)/r.width*PT;let a=0,d=L[L.length-1];for(const o of L){a+=o.p;if(q<=a){d=o;break;}}
  sv.querySelectorAll('.pc').forEach(n=>n.classList.toggle('on',n.dataset.c===d.c));sv.nextElementSibling.innerHTML=`<b>${d.c}</b>: ${nf1.format(d.v)} MWh per persona · ${nf0.format(d.p)} habitants`;if(S.hl!==d.c){S.hl=d.c;drawOutlines();}};
 document.addEventListener('pointermove',pick);document.addEventListener('pointerdown',pick);
 document.addEventListener('pointerout',e=>{if(!(e.target.closest&&e.target.closest('.pcc .hit')))return;const sv=e.target.ownerSVGElement;mark(nm(S.sel));S.hl='Barcelonès';drawOutlines();});
 const nm=c=>typeof c==='string'?c:(c&&(c.c||c.name||(c.properties&&(c.properties.name||c.properties.nom))))||null;
 const mark=c=>{const sv=document.querySelector('.pcc svg');if(!sv)return;const d=L.find(o=>o.c===c);sv.querySelectorAll('.pc').forEach(n=>n.classList.toggle('on',!!d&&n.dataset.c===c));sv.nextElementSibling.innerHTML=d?`<b>${d.c}</b>: ${nf1.format(d.v)} MWh per persona · ${nf0.format(d.p)} habitants`:HINT;};
 showTip=(f=>function(e,c){f.apply(this,arguments);try{mark(nm(c));}catch(x){}})(showTip);
 document.addEventListener('pointerout',e=>{if(e.target.closest&&e.target.closest('#map .com'))mark(nm(S.sel));});
 render=(f=>function(){f.apply(this,arguments);if(document.body.classList.contains('storymode')&&!ST.x&&SCR[ST.i]&&SCR[ST.i].id==='consum')try{mark(nm(S.sel));}catch(x){}})(render);
 const s=S_('consum');
 s.body=()=>{const hh=c=>C[c].cons.llar/C[c].pop*1000;
  return `<p>Al Barcelonès es consumeixen ${nf1.format(cpcOf('Barcelonès'))} MWh d'energia l'any per habitant, la xifra més baixa del país. La mitjana de les comarques és ${nf1.format(CPCM)}, i al Tarragonès en són ${nf0.format(cpcOf('Tarragonès'))}: ${nf1.format(cpcOf('Tarragonès')/cpcOf('Barcelonès'))} vegades més.</p>
   ${colChart()}
   <p>Aquesta xifra no és el que gasta cadascú a casa: compta també les fàbriques i el transport de la comarca. A casa, un habitant del Barcelonès en fa servir ${nf1.format(hh('Barcelonès'))} MWh i un del Tarragonès, ${nf1.format(hh('Tarragonès'))}.</p>`;};
 s.more=(m=>()=>{const SL={ind:'a la indústria',transp:'al transport',llar:'a les llars',serv:'als serveis',prim:'al sector primari'},tg=C['Tarragonès'];
  const top=L.slice().reverse().filter(d=>d.c!=='Tarragonès').slice(0,3).map(d=>{const k=Object.keys(SL).sort((a,b)=>C[d.c].cons[b]-C[d.c].cons[a])[0];return `${d.c} (${nf0.format(d.v)} MWh, el ${pct(C[d.c].cons[k]/C[d.c].final)} ${SL[k]})`;}),lst=top.slice(0,-1).join(', ')+' i '+top[top.length-1];
  return `<p>La diferència la fa la indústria. Al Tarragonès, la refineria i la petroquímica s'emporten el ${pct(tg.cons.ind/tg.final)} de l'energia, i el que fabriquen es fa servir a tot el país. Les altres comarques més altes són ${lst}: una activitat gran repartida entre poca població.</p>
   <p>Si l'energia es repartís igual entre tots els habitants, al Barcelonès n'hi tocarien ${nf0.format(-even('Barcelonès'))} TWh més dels que consumeix, i al Tarragonès ${nf0.format(even('Tarragonès'))} menys.</p>`+(typeof m==='function'?m():m||'');})(s.more);
 const q=skN=>{const l=N.sankey.avui.filter(x=>x[1]==='Electricitat'),T=d3.sum(l,x=>x[2]);return d3.sum(l.filter(x=>x[0]===skN),x=>x[2])/T;};
 const t=S_('transforma');t.more=(m=>()=>`<p>L'altra meitat de l'electricitat surt de centrals de gas repartides pel territori (${pct(q('Gas importat'))}), de renovables catalanes (${pct(q('Renovables catalanes'))}) i de la xarxa exterior, ja feta (${pct(q('Electricitat importada'))}).</p>`+m())(t.more);
})();

/* v7.3: the scale follows the selection (a clicked comarca shows line thickness, not map colours) */
render=(f=>function(){f.apply(this,arguments);if(document.body.classList.contains('storymode')&&!ST.x)try{stLegend();}catch(e){}})(render);

/* ===== v7.4 (29/12/2026): special «Què passa si tanca la refineria?» in four screens. Data: 13_refineria.py ===== */
var REFALT=false;
(()=>{const RF=/*REFINERIA*/null,S_=id=>SCR.find(s=>s.id===id),K='C2|com|unit',t1=v=>nf1.format(v),t0=v=>nf0.format(v),base=V[K],o=RF.surt;
 const PR=[{l:'Gasoil i gasolina',n:'per a cotxes, camions, maquinària i calderes',v:o['Gas-oil']+o['Gasolines'],k:'out'},
  {l:'Fuel',n:'per a vaixells i altres indústries',v:o['Fuel-oil'],k:'pend'},
  {l:'Nafta i GLP',n:'per fer plàstics i altres productes químics',v:o['Naftes']+o['GLP'],k:'mat'},
  {l:'Gasos de refineria',n:'es cremen a la refineria i a les químiques del costat',v:o['Gasos de refineria'],k:'out'},
  {l:'Querosè',n:'per als avions',v:o['Querosens'],k:'pend'},
  {l:'Asfalt i altres',n:'per a les carreteres, sobretot',v:o['Asfalt']+o['Sofre i CO2'],k:'mat'}],TOT=d3.sum(PR,d=>d.v),OUT=d3.sum(PR.filter(d=>d.k==='out'),d=>d.v);
 const KC={out:'transparent',pend:'var(--futurs-muted)',mat:'var(--futurs-ink)'};
 const head=(e,t)=>`<div class="vz-h"><span class="vz-k">${e}</span><h3>${t}</h3></div>`;
 const bars=st=>`<div class="hb">${PR.map(d=>`<div class="hb-r"><span class="hb-l"><b>${d.l}</b><i>${d.n}</i></span><span class="hb-b"><i class="${st&&d.k==='out'?'gone':''}" style="width:${d.v/PR[0].v*100}%;background:${st?KC[d.k]:'#4a3f33'}"></i><em>${t0(d.v)}</em></span></div>`).join('')}</div>`;
 const vb=(h,e,t,b,n)=>{h.innerHTML=head(e,t)+`<div class="vz-b vz-hb">${b}</div><p class="vz-n">${n}</p>`;};
 VIEWS.refa={l:'Productes',draw:h=>vb(h,'2023 · TWh l\'any','Què produeix la refineria de Tarragona',bars(0),'Sota cada producte hi ha l\'ús principal, no l\'únic. L\'ICAEN suma en una sola dada la refineria i la petroquímica associada.')};
 VIEWS.refb={l:'2050',draw:h=>vb(h,'El que produeix avui, vist des del 2050 · TWh l\'any','Què deixaria de fer falta',bars(1)+`<div class="hb-k"><span><i class="gone"></i>ja no caldria, si vehicles i calefacció són elèctrics</span><span><i style="background:${KC.pend}"></i>encara no hi ha un substitut clar</span><span><i style="background:${KC.mat}"></i>continuaria fent falta, per fer materials</span></div>`,'Hem classificat cada producte pel seu ús principal.')};
 const DF=COMS.map(c=>({c,v:-base.bal[c]/1000})).filter(d=>d.v>0).sort((a,b)=>b.v-a.v).slice(0,6),T1=-base.bal['Tarragonès']/1000,T2=-RF.bal2['Tarragonès']/1000;
 VIEWS.refc={l:'Dèficits',draw:h=>vb(h,'2050 · TWh l\'any','On faltaria més electricitat',`<div class="hb">${DF.map(d=>{const T=d.c==='Tarragonès';return `<div class="hb-r"><span class="hb-l"><b>${d.c}</b></span><span class="hb-b"><i style="width:${d.v/T2*88}%;background:${T?'var(--futurs-ink)':'var(--futurs-ghost)'}"></i>${T?`<i class="gone add" style="width:${(T2-T1)/T2*88}%"></i>`:''}<em>${T?`${t1(T1)} <u>o ${t1(T2)}</u>`:t1(d.v)}</em></span></div>`;}).join('')}</div>`,'Línia discontínua: l\'electricitat de més que caldria si les químiques haguessin de fer amb electricitat tota la calor que avui treuen dels gasos.')};
 const mk=(id,t,v,body,x)=>({id,act:'',t,cap:'',map:sst({}),view:v,views:[v],body,...x});
 const A=mk('refavui','Una refineria per a tot el país','refa',()=>`<p>Una refineria separa el petroli cru en productes que podem fer servir: gasolina, gasoil, querosè per als avions o nafta per fer plàstics. A Catalunya, aquesta feina es fa a Tarragona.</p>
   <p>D'aquí surten unes quatre cinquenes parts dels derivats del petroli que cremem. En fa servir tot el país, però les emissions i el risc d'accident queden al Camp de Tarragona.</p>
   ${big([[t0(RF.entra['Petroli i productes petroliers']),'TWh de petroli hi entren cada any, cinc vegades el que gasten totes les llars'],['82%','dels derivats del petroli que es cremen a Catalunya en surten']])}`,{src:'ICAEN, Balanç energètic de Catalunya 2023. La quota del 82% és càlcul propi.'});
 const B=mk('refqueda','La meitat del que fa ja no caldria','refb',()=>`<p>Imagina el 2050 amb cotxes i camions elèctrics i cases escalfades amb bombes de calor. Gairebé ningú compraria gasolina ni gasoil, que és el que més produeix la refineria.</p>
   <p>Per això, en els nostres càlculs, el 2050 la refineria ja ha tancat. Ho suposem nosaltres: avui no hi ha cap pla anunciat. Les fàbriques químiques del costat continuarien obertes i comprarien fora la matèria primera.</p>
   ${big([[pct(OUT/TOT),'del que produeix avui deixaria de fer falta'],[t0(RF.bunk['TOTAL']+RF.avi['TOTAL']),'TWh gasten avui els vaixells i avions internacionals, encara sense un substitut clar']])}`,{src:'ICAEN 2023; elaboració pròpia. Supòsit S28.'});
 const D=mk('refcalor','Les químiques perdrien una font de calor','refc',()=>`<p>En refinar petroli també surten gasos. Avui les fàbriques químiques de Tarragona els cremen per escalfar els seus processos: 11 TWh l'any, gairebé la meitat del que gasten totes les llars catalanes.</p>
   <p>Sense refineria no hi hauria aquests gasos. No sabem quanta d'aquesta calor caldria substituir, i per això hem calculat els dos extrems. Si no en calgués gens, al Tarragonès li faltarien ${t1(T1)} TWh l'any. Si calgués fer-la tota amb electricitat, ${t1(T2)}: més que a cap altra comarca.</p>
   ${big([[t0(base.m.mixt.s.exportat/1000)+' → '+t0(RF.s2.exportat/1000),'TWh d\'electricitat que sobrarien a tot Catalunya, en un cas i en l\'altre']])}`,{src:'Càlcul propi. En el segon cas, cada kWh de gas se substitueix per 0,75 kWh d\'electricitat, més les pèrdues de la xarxa.',
   more:`<p>La resta de capítols fan servir el primer cas, en què aquesta calor ja no cal. És el més favorable. El resultat real pot quedar entremig: una part de la calor serveix per a processos lligats a la refineria, i una altra no. Per saber-ho caldrien dades de cada fàbrica.</p>`});
 // explore: the same map with either allocation
 const alt={bal:RF.bal2,m:{...base.m,mixt:{f:RF.f2.map(([a,b,v])=>[COMS.indexOf(a),COMS.indexOf(b),v]),s:RF.s2,p:Object.fromEntries(COMS.map(c=>{const q=RF.p2[c],z=v=>v||null;return [c,[z(q[0]),z(q[1]),null,null,null,null,z(q[2]),z(q[3]),z(q[4]),null]];}))}}};
 units=(f=>function(st){const u=f(st);if(REFALT&&(st||S).sc==='C2'){const q=u['Tarragonès'];q.cons+=RF.extra;q.bal-=RF.extra;}return u;})(units);
 const set=v=>{REFALT=v;V[K]=v?alt:base;};
 const outp=()=>{const F=V[K].m.mixt.f.filter(f=>COMS[f[1]]==='Tarragonès').map(f=>[COMS[f[0]],f[2]/1000]).sort((a,b)=>b[1]-a[1]),T=d3.sum(F,f=>f[1]);return big([[t1(T),'TWh l\'any hauria de rebre el Tarragonès'],[pct(d3.sum(F.slice(0,3),f=>f[1])/T),`vindria de ${F.slice(0,3).map(f=>artde(f[0])).join(', ').replace(/, ([^,]*)$/,' i $1')}`]]);};
 const artde=c=>({"Ribera d'Ebre":"la Ribera d'Ebre",'Terra Alta':'la Terra Alta','Segrià':'el Segrià','Garrigues':'les Garrigues','Baix Ebre':'el Baix Ebre'}[c]||c);
 const E=S_('tarragones');E.t='Qui abastiria el Tarragonès?';E.cap='D\'on vindria l\'electricitat, 2050';E.more=null;
 E.body=()=>`<p>Amb la refineria tancada, el Tarragonès continuaria gastant més electricitat de la que produiria. La resta vindria sobretot de l'Ebre i de Ponent, on el vent i el sol en donarien més de la que s'hi gasta.</p>
   <p><b>Què passa amb la calor de les químiques?</b> Tria un cas i mira com canvien les línies.</p>
   <div class="ch2 ref-ch"><div class="chips"><button class="chip" data-ref="0" aria-pressed="${!REFALT}">Ja no cal</button><button class="chip" data-ref="1" aria-pressed="${REFALT}">Es fa amb electricitat</button></div></div><div class="ref-o">${outp()}</div>
   <p>En tots dos casos, comarques amb poca gent donarien electricitat a una indústria que treballa per a tot el país.</p>`;
 E.src='Càlcul propi: l\'electricitat que sobra a cada comarca es reparteix donant prioritat a les més properes.';
 document.addEventListener('click',e=>{const b=e.target.closest('[data-ref]');if(!b)return;set(b.dataset.ref==='1');S.sel='Tarragonès';render();document.querySelectorAll('[data-ref]').forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelector('.ref-o').innerHTML=outp();});
 // leaving the screen restores the central case
 stGo=(f=>function(i,p){set(false);return f(i,p);})(stGo);stX=(f=>function(){set(false);return f.apply(this,arguments);})(stX);
 SCR.splice(SCR.indexOf(E),0,A,B,D);const c=CHAPS.find(x=>x.id==='ref');c.ids=['refavui','refqueda','refcalor','tarragones'];c.d='Què fa avui, què deixaria de caldre i qui abastiria el Tarragonès.';
 c.ids.forEach(id=>S_(id).act=chapLab(c));
})();

/* v7.4: rooftop shares recomputed from PLATER's planned rooftop solar (the old 12% and 20% had no traceable source) */
(()=>{const s=SCR.find(x=>x.id==='camp'),o=/Encara que s'aprofitessin totes les teulades, el Barcelonès cobriria el 12% del que necessita, i el Vallès Occidental i el Baix Llobregat, un 20%\./;
 const m=typeof s.more==='function'?s.more():s.more;if(!o.test(m))console.error('camp.more');s.more=m.replace(o,"Amb totes les plaques en teulades que preveu el PLATER, el Barcelonès cobriria el 10% del que necessita, i el Vallès Occidental i el Baix Llobregat, un 14%.");})();

/* ===== v7.5 (29/12/2026): audit space (docs/auditoria/) and posters that show each chapter's content ===== */
var goHome=()=>{};
var openAud=function(tab,sup){const d=document,go=()=>window.AUDIT.open(tab,()=>{history.replaceState(null,'','#'+(SCR[ST.i]?SCR[ST.i].id:'inici'));if(!sup)goHome('esp');},sup);
 markSeen('calcul');if(window.AUDIT)return go();if(openAud.w)return;openAud.w=true;
 const l=d.createElement('link');l.rel='stylesheet';l.href='auditoria/auditoria.css';d.head.appendChild(l);
 const s=d.createElement('script');s.src='auditoria/auditoria.js';s.onload=()=>{openAud.w=false;go();};s.onerror=()=>{openAud.w=false;console.error('auditoria.js');};d.body.appendChild(s);};
(()=>{const TB={metode:'inici',limits:'inici',auditoria:'inici',sensibilitat:'recalcula'};XS.auditoria.act='Espai d\'auditoria';
 stX=(f=>function(id){if(TB[id]){openAud(TB[id]);return;}return f.apply(this,arguments);})(stX);
 const isC=i=>SCR[i]&&SCR[i].id==='calcul';
 stGo=(f=>function(i,p){if(isC(i)){openAud('inici');return;}return f(i,p);})(stGo);
 stEnter=(f=>function(i){if(isC(i)){f(0);openAud('inici');return;}return f.apply(this,arguments);})(stEnter);
 const c=CHAPS.find(x=>x.id==='calc');c.d='Espai d\'auditoria: dades, supòsits, càlculs i codi.';
 const h=x=>{const m=(typeof x==='string'?x:location.hash).match(/^#auditoria(?:-([a-z]+))?$/);if(m)openAud(m[1]||'inici');},h0=location.hash;window.addEventListener('hashchange',h);setTimeout(()=>h(h0),0); // h0: the start screen rewrites the hash before this runs
 // ---- posters: 400 × 400 drawings; the text has its own space below, so no font can make them collide
 const BG='#24201b',CR='#F4F0E8',SA='#E4DCC8',BR='#A4703F',GY='#8a8f99',GR='var(--sur3)',GD='var(--sur4)',SKY='#3f5a63',DK='#12100d';
 const P=(b,bg)=>({svg:`<svg viewBox="0 0 400 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="400" fill="${bg||BG}"/>${b}</svg>`});
 const map=(k,x,y,fill,st)=>`<g transform="translate(${x},${y}) scale(${k})">${COMS.map(c=>`<path d="${OG.paths[c]}" fill="${fill}" stroke="${st}" stroke-width="2.5"/>`).join('')}</g>`;
 const tur=(x,y,h,a,c)=>`<g fill="${c||CR}"><path d="M${x-h*.022},${y} L${x-h*.012},${y-h} h${h*.024} L${x+h*.022},${y}Z"/><g transform="translate(${x},${y-h}) rotate(${a||0})">${[0,120,240].map(r=>`<path transform="rotate(${r})" d="M${-h*.018},0 C${-h*.05},${-h*.2} ${-h*.012},${-h*.5} 0,${-h*.58} C${h*.012},${-h*.4} ${h*.022},${-h*.2} ${h*.018},0Z"/>`).join('')}<circle r="${h*.032}"/></g></g>`;
 const band=(d,w,c)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}"/>`;
 const win=(x,y,w,h,nx,ny,c)=>d3.range(ny).map(j=>d3.range(nx).map(i=>`<rect x="${x+i*w*1.9}" y="${y+j*h*2}" width="${w}" height="${h}" fill="${c}"/>`).join('')).join('');
 // a ship seen from the side, bow to the right: long low hull, bridge and funnel at the stern
 const ship=(cargo,y,k)=>`<g transform="translate(0,${y}) scale(${k||1})"><path d="M12,40 H338 L352,24 H390 C384,44 378,66 372,84 C368,96 358,100 346,100 H34 C22,100 16,88 14,70Z" fill="${DK}"/><path d="M15,82 H373 C369,95 358,100 346,100 H34 C23,100 17,92 15,82Z" fill="#a14b35"/>
   <rect x="30" y="4" width="58" height="36" fill="${CR}"/><rect x="34" y="-22" width="48" height="26" fill="${CR}"/><rect x="24" y="-36" width="72" height="14" fill="${CR}"/><rect x="28" y="-32" width="64" height="6" fill="${DK}"/>${win(38,-15,5,5,5,1,DK)}${win(36,11,5,5,5,2,DK)}<path d="M40,-36 L43,-66 H61 L63,-36Z" fill="#a14b35"/><path d="M42.4,-60 H61.4 L61,-66 H43Z" fill="${DK}"/><path d="M76,-36 V-70 M68,-58 H84" stroke="${CR}" stroke-width="3"/><path d="M90,16 h16 a8,8 0 0 1 -16,0Z" fill="#E8903A"/><path d="M362,24 V-14 M354,-4 H370" stroke="${CR}" stroke-width="3"/>${cargo}</g>`;
 const sea=(y,a,b)=>`<path d="M0,${y} q25,-11 50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 V400 H0Z" fill="${a}"/><path d="M-20,${y+34} q25,-11 50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 V400 H-20Z" fill="${b}"/>`;
 // I · imports pour in (width = TWh); the green circle is what is home-grown
 ART.dep=P(band('M-20,110 C90,110 110,220 200,220',141*.56,BR)+band('M420,66 C310,66 290,205 200,205',71*.56,SA)+band('M420,340 C320,340 290,240 200,240',53*.56,GY)+map(.25,68,100,CR,'#cfc7b7')+`<circle cx="197" cy="224" r="${Math.sqrt(17)*5}" fill="${GR}"/>`);
 // II · the way out: from a room full of oil barrels to an open door, wind and sun outside
 {const bar=(x,y,k)=>`<g transform="translate(${x},${y}) scale(${k})"><rect width="74" height="104" rx="7" fill="${BR}"/><ellipse cx="37" cy="5" rx="37" ry="8" fill="#c08a52"/><path d="M0,36 H74 M0,72 H74" stroke="#7d5229" stroke-width="5"/><path d="M37,42 C49,57 49,68 37,68 C25,68 25,57 37,42Z" fill="${DK}"/></g>`;
  ART.sor=P(`<rect y="318" width="400" height="82" fill="#2f2820"/><clipPath id="pdo"><rect x="186" y="42" width="152" height="276"/></clipPath><g clip-path="url(#pdo)"><rect x="186" y="42" width="152" height="276" fill="#bfe0d6"/><circle cx="296" cy="92" r="24" fill="#F2C75B"/><path d="M180,232 C220,196 270,204 345,176 V320 H180Z" fill="${GD}"/><path d="M180,270 C230,244 290,250 345,232 V320 H180Z" fill="${GR}"/>${tur(222,216,96,14)}${tur(276,206,120,46)}</g><path d="M186,42 L128,20 V346 L186,318Z" fill="#4a4034"/><path d="M186,42 L128,20 V346 L186,318Z" fill="none" stroke="#5d5142" stroke-width="3"/><circle cx="174" cy="188" r="6" fill="${SA}"/><path d="M186,318 H338 L398,400 H150Z" fill="#bfe0d6" opacity=".38"/><path d="M186,318 V42 H338 V318" fill="none" stroke="${SA}" stroke-width="6"/>${bar(-14,252,1.05)}${bar(52,286,1.05)}${bar(6,146,1.05)}`,'#191611');}
 // III · each needs the other: electricity one way, services the other way
 ART.int=P(`<clipPath id="pa1"><circle cx="96" cy="204" r="84"/></clipPath><clipPath id="pa2"><circle cx="304" cy="204" r="84"/></clipPath>
   <g clip-path="url(#pa1)"><rect x="8" y="116" width="180" height="180" fill="#bfe0d6"/><path d="M8,222 C60,184 120,204 190,190 V300 H8Z" fill="${GD}"/><path d="M8,252 C70,226 130,244 190,230 V300 H8Z" fill="${GR}"/>${tur(66,226,74,16,'#fff')}${tur(118,222,90,50,'#fff')}</g>
   <g clip-path="url(#pa2)"><rect x="214" y="116" width="180" height="180" fill="${SA}"/><g fill="${DK}"><rect x="222" y="206" width="34" height="90"/><rect x="262" y="166" width="38" height="130"/><rect x="306" y="190" width="44" height="106"/><rect x="356" y="214" width="34" height="82"/></g>${win(269,178,7,8,2,6,SA)}${win(314,232,7,7,2,4,SA)}${win(229,218,6,7,2,5,SA)}<path d="M328,198 v22 M317,209 h22" stroke="#fff" stroke-width="7"/></g>
   <g fill="none" stroke-width="15"><path d="M100,92 C130,34 262,30 296,82" stroke="${GR}"/><path d="M300,316 C270,374 138,378 104,326" stroke="${CR}"/></g><path d="M317,108 L272,92 L309,62Z" fill="${GR}"/><path d="M83,300 L128,316 L91,346Z" fill="${CR}"/>
   <path d="M207,14 L182,54 H198 L190,88 L221,42 H203Z" fill="${CR}" stroke="${BG}" stroke-width="5" paint-order="stroke"/><circle cx="201" cy="363" r="23" fill="${CR}" stroke="${BG}" stroke-width="5"/><path d="M201,350 v26 M188,363 h26" stroke="#a14b35" stroke-width="8"/>`);
 // IV · one landscape, countryside and city, under the same sky
 ART.ema=P(`<circle cx="318" cy="80" r="32" fill="${SA}"/><path d="M0,205 C90,140 170,150 240,190 C300,222 350,190 400,170 V330 H0Z" fill="${GD}"/><path d="M0,250 C120,205 230,250 400,225 V340 H0Z" fill="${GR}"/>${[0,1,2,3,4].map(i=>`<path d="M${40+i*78},${262-(i%2)*6} L${10+i*86},330" stroke="${GD}" stroke-width="5"/>`).join('')}`+tur(82,182,112,18)+tur(150,172,84,50)+tur(236,200,100,80)
  +`<path d="M0,318 H400 V400 H0Z" fill="${DK}"/><g fill="${CR}">${[[18,46],[62,74],[104,38],[148,96],[196,60],[236,110],[284,52],[324,82],[366,44]].map(([x,h])=>`<rect x="${x}" y="${400-h}" width="34" height="${h}"/>`).join('')}</g>${[[148,96],[236,110],[324,82],[62,74]].map(([x,h])=>win(x+6,410-h,7,8,2,4,DK)).join('')}`,SKY);
 // origins · an oil tanker; the five tanks are each region's share of the crude
 {const v=[30.3,30.1,16.5,11.7,11.3],c=[BR,'#d09a5f',SA,GY,'#5f7f86'];let x=108,t='';v.forEach((a,i)=>{const w=a*2.2;t+=`<rect x="${x}" y="49" width="${w-4}" height="27" fill="${c[i]}"/>`;x+=w;});
  const deck=`<path d="M108,32 H334 M108,25 H334" stroke="#a79f90" stroke-width="3"/>${d3.range(8).map(i=>`<path d="M${116+i*30},24 V40" stroke="#a79f90" stroke-width="3"/>`).join('')}<path d="M206,40 V-8 M232,40 V-8 M200,-8 H238 M206,-6 L166,14 M232,-6 L272,14" stroke="${CR}" stroke-width="4"/>`;
  ART.ori=P(`<circle cx="306" cy="96" r="30" fill="${SA}" opacity=".9"/>`+ship(deck+t,190)+sea(280,'#2c454e','#22373f'),SKY);}
 // no wind · a still turbine, the midday sun and the demand it doesn't cover
 ART.ven=P(tur(292,346,250,60,'#8d877b')+`<g transform="translate(0,14)"><path d="M0,372 C60,372 88,366 118,300 C146,236 170,212 200,212 C230,212 254,236 282,300 C312,366 340,372 400,372 V400 H0Z" fill="#E8B94A"/><path d="M0,276 C40,292 74,284 104,250 C150,226 190,250 232,246 C282,240 314,188 344,190 C372,192 386,226 400,240 V372 H340 C312,366 296,336 282,300 C254,236 230,212 200,212 C170,212 146,236 118,300 C102,336 88,366 60,372 H0Z" fill="${CR}" opacity=".13"/><path d="M0,276 C40,292 74,284 104,250 C150,226 190,250 232,246 C282,240 314,188 344,190 C372,192 386,226 400,240" fill="none" stroke="${CR}" stroke-width="7"/></g>`);
 // more people · one figure per 100.000 inhabitants: 80 today, 9 more by 2048
 {const fig=(x,y,c)=>`<g fill="${c}"><circle cx="${x}" cy="${y}" r="6.6"/><path d="M${x-9.5},${y+26} v-9 a9.5,8 0 0 1 19,0 v9Z"/></g>`;let o='';for(let i=0;i<89;i++)o+=fig(38+i%10*36,28+Math.floor(i/10)*41,i<80?SA:GR);ART.pob=P(o);}
 // refinery · half of what it makes today would no longer be needed
 {const f=d=>d.replace(/@/g,`fill="${CR}"`),h=`fill="none" stroke="${CR}" stroke-width="2.5" stroke-dasharray="7 6"`;
  ART.ref=P(f(`<rect x="22" y="150" width="26" height="216" @/><rect x="58" y="196" width="34" height="170" @/><rect x="102" y="96" width="20" height="270" @/><rect x="132" y="236" width="54" height="130" rx="6" @/><g fill="${BG}"><rect x="22" y="188" width="26" height="4"/><rect x="22" y="236" width="26" height="4"/><rect x="58" y="240" width="34" height="4"/><rect x="102" y="150" width="20" height="4"/><rect x="102" y="210" width="20" height="4"/></g><path d="M112,92 C92,66 114,54 108,22 C136,44 140,70 112,92Z" fill="#E8903A"/><path d="M48,214 H58 M92,262 H132 M122,300 H132" stroke="${CR}" stroke-width="6"/>`)
   +`<path d="M212,366 V250 a28,28 0 0 1 56,0 V366Z M282,366 V130 h24 V366Z M318,366 V196 h32 V366Z M362,366 V80 h16 V366Z" ${h}/><path d="M268,300 H282 M306,240 H318 M350,220 H362" ${h}/><rect y="366" width="400" height="5" fill="${CR}"/><rect y="371" width="400" height="29" fill="#191611"/>`);}
 // audit · the ledger itself, one line under the lens
 {const B0=V['C2|com|unit'].bal,L=COMS.slice().sort((a,b)=>B0[a]-B0[b]).slice(0,11),n=v=>nf0.format(v).replace('-','−');
  ART.calc=P(`<g font-family="var(--futurs-font-mono)" font-size="19" fill="#a79f90">${L.map((c,i)=>`<text x="26" y="${48+i*33}">${c.toLowerCase()}</text><text x="374" y="${48+i*33}" text-anchor="end">${n(B0[c])}</text><path d="M26,${58+i*33} H374" stroke="#453e35"/>`).join('')}</g><path d="M192,294 L112,374" stroke="${GR}" stroke-width="26" stroke-linecap="round"/><circle cx="256" cy="230" r="98" fill="${CR}" stroke="${GR}" stroke-width="13"/><g font-family="var(--futurs-font-mono)" text-anchor="middle" fill="${BG}"><text x="256" y="188" font-size="21" fill="#8d877b">${n(B0[L[4]])}</text><text x="256" y="245" font-size="42">${n(B0[L[5]])}</text><text x="256" y="286" font-size="21" fill="#8d877b">${n(B0[L[6]])}</text></g>`);}
 // upcoming
 {const cont=d3.range(9).map(i=>d3.range(i%4===3?1:2).map(j=>`<rect x="${112+i*25}" y="${22-j*18}" width="23" height="16" fill="${['#8d877b','#6B655A','#a79f90'][(i+j)%3]}"/>`).join('')).join('');
  ART.soon0=P(`<g transform="translate(0,-10)"><path d="M96,196 L318,96 c20,-8 34,-2 26,12 l-46,26 -34,96 -20,8 6,-84 -78,38 -10,34 -14,6 -4,-44 -34,-26 14,-6 34,10Z" fill="#a79f90"/><path d="M206,146 L120,96 l20,-8 116,34Z" fill="#a79f90"/></g><g opacity=".75">${ship(cont,256)}</g>`+sea(344,'#2f3234','#292b2d'));}
 {const Q=[[0,0,3,2,0],[3,0,2,1,0],[5,0,3,3,1],[3,1,2,2,0],[0,2,2,3,0],[2,3,3,2,1],[5,3,3,2,0],[0,5,4,3,0],[2,2,1,1,0],[4,5,4,3,0]];ART.soon1=P(Q.map(([x,y,w,h,k])=>{const X=x*50,Y=y*50;return `<rect x="${X+3}" y="${Y+3}" width="${w*50-6}" height="${h*50-6}" fill="${k?'#2f3a47':['#4b4438','#554d3f','#403a31'][(x+y)%3]}"/>`+(k?d3.range(h*2).map(j=>d3.range(w).map(i=>`<rect x="${X+8+i*48}" y="${Y+9+j*24}" width="40" height="17" fill="#7f8da0"/>`).join('')).join(''):d3.range(1,h*3).map(j=>`<path d="M${X+10},${Y+j*16.6} H${X+w*50-10}" stroke="#6b6252" stroke-width="2"/>`).join(''));}).join('')+tur(60,232,110,20,'#a79f90')+tur(330,372,150,60,'#a79f90'));}
 for(const k in ARTCACHE)delete ARTCACHE[k];
 posterArt=(f=>id=>ART[id]?ART[id].svg:f(id))(posterArt);
 SOON[0]='Avions i vaixells';
})();

/* v7.6: els supòsits citats a les fonts porten a la seva fila de l'espai d'auditoria i en mostren el text en passar-hi per sobre */
(()=>{const at=s=>String(s==null?'':s).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');
 const supTxt=id=>{const r=((typeof N!=='undefined'&&N.sup)||[]).find(x=>x&&x[0]===id);return r?`${id} · ${r[1]}${r[2]&&r[2]!=='—'?`: ${r[2]}`:''}. Clica per veure'l a l'espai d'auditoria.`:`Clica per veure el supòsit ${id} a l'espai d'auditoria.`;};
 const link=()=>{const p=document.querySelector('#st-panel .st-src');if(!p||p.dataset.sl)return;p.dataset.sl='1';p.innerHTML=p.innerHTML.replace(/\bS(\d{1,2})\b/g,(m)=>`<button type="button" class="sup-ref" data-supref="${m}" title="${at(supTxt(m))}">${m}</button>`);};
 stGo=(f=>function(i,p){const r=f(i,p);link();return r;})(stGo);
 document.addEventListener('click',e=>{const b=e.target.closest('[data-supref]');if(!b)return;e.preventDefault();openAud('suposits',b.dataset.supref);});
})();

/* ===== v7.12 (30/12/2026): chapter III shows both directions. What the metropolitan area concentrates, against its 63% of the population, and what tourism costs the city.
   Every share is computed here from the published totals: [metropolitan area, Catalunya]. Sources and checks in comprovacio/README.md.
   Students and doctoral students: 2024/25, by the seat of each university, without the online UOC. Value added: Idescat 2024 (provisional).
   High-complexity hospitals: CatSalut classification. */
const METRO5={uni:[137280,187604],doc:[5627+4914+2284+1452+518+420+80,19404-408],llits:[13611,19044],
 adm:[22820.5+6096+2199.8+4635.5+2352.2,56360],ind:[6800.5+8252.2+5370.8+9229.3+1671,54618.3],
 host:[8891.5+1301.2+545+1566.8+1040.1,20864],places:[157287+9520+9693+21764+82679,1219223]};
(()=>{const M=['Barcelonès',...METRO],S_=id=>SCR.find(s=>s.id===id),sh=f=>d3.sum(M,f)/d3.sum(COMS,f)*100,U=units(sst({sc:'C2'})),q=k=>METRO5[k][0]/METRO5[k][1]*100,f=nf0.format;
 const pop=sh(c=>C[c].pop),gen=sh(c=>U[c].gen);
 const R=[['Hospitals d\'alta complexitat','els 5 que hi ha',100,1],['Recerca','estudiants de doctorat',q('doc'),1],['Universitat','estudiants de grau',q('uni'),1],['Administració i altres serveis','també educació, sanitat i cultura',q('adm'),1],['Indústria','riquesa que genera',q('ind'),1],['Electricitat','generada el 2050',gen,0]];
 const bar=(l,n,v,c,x)=>`<div class="hb-r"><span class="hb-l"><b>${l}</b><i>${n}</i></span><span class="hb-b"><i style="width:${v*.86}%;background:${c}"></i><em>${x}</em>`;
 // v7.12: towns and their own city, outside the metropolitan area (comprovacio/04_pobles.py): [largest municipality, % of the comarca's household electricity 2023, % of its onshore wind and solar 2050]
 const PB=[['Lleida','Segrià',65.1,13.5],['Tarragona','Tarragonès',42.0,19.5],['Girona','Gironès',52.1,9.0],['Reus','Baix Camp',42.0,12.6],['Manresa','Bages',41.4,4.0]],b2=(v,c,t)=>`<span style="display:flex;align-items:center"><i style="width:${v}%;height:13px;background:${c}"></i><em>${f(v)}%${t}</em></span>`;
 VIEWS.pobles={l:'Pobles i ciutats',draw:h=>{h.innerHTML=`<div class="vz-h"><span class="vz-k">Pes de la ciutat · % de la seva comarca</span><h3>Gasten molt, generarien poc</h3></div><div class="vz-b vz-hb"><div class="hb hb-c">${PB.map(([m,k,d,g],i)=>`<div class="hb-r"><span class="hb-l"><b>${m}</b><i>${k}</i></span><span class="hb-b" style="display:block">${b2(d,'var(--futurs-ink)',i?'':' llars')}${b2(g,'var(--sur3)',i?'':' vent i sol')}</span></div>`).join('')}</div></div><p class="vz-n">Llars: electricitat del 2023. Vent i sol: generació del 2050. Les cinc ciutats amb més consum de les llars fora de l'àrea metropolitana.</p>`;}};
 VIEWS.ciutat={l:'Serveis',draw:h=>{h.innerHTML=`<div class="vz-h"><span class="vz-k">Àrea metropolitana · % de Catalunya</span><h3>Què hi ha on viu el ${f(pop)}% de la gent</h3></div><div class="vz-b vz-hb"><div class="hb hb-c">${R.map(([l,n,v,k])=>bar(l,n,v,k?'var(--futurs-ink)':'var(--sur3)',f(v)+'%')+`<s style="left:${pop*.86}%"></s></span></div>`).join('')}<div class="hb-r hb-x"><span class="hb-l"></span><span class="hb-b"><u style="left:${pop*.86}%">població: ${f(pop)}%</u></span></div></div></div><p class="vz-n">L'àrea metropolitana són aquí el Barcelonès, els dos Vallesos, el Baix Llobregat i el Maresme.</p>`;}};
 // tourism in the city of Barcelona, [2015, 2019, 2025]: Port de Barcelona; Aena; Observatori del Turisme a Barcelona (hotels only); municipal register, 1 January
 const TU={creu:[2.54,3.14,3.999],aer:[39711276,52.7e6,57483036],nits:[17656329,19852416,19996221],pob:[1604555,null,1732066]},gr=(k,a=0)=>(TU[k][2]/TU[k][a]-1)*100;
 const P=[['Creueristes','al port',gr('creu'),1],['Passatgers d\'avió','a l\'aeroport del Prat',gr('aer'),1],['Nits d\'hotel','a la ciutat',gr('nits'),1],['Veïns','persones empadronades',gr('pob'),0]];
 VIEWS.turisme={l:'Turisme',draw:h=>{h.innerHTML=`<div class="vz-h"><span class="vz-k">Barcelona · creixement del 2015 al 2025</span><h3>Molts més viatgers que veïns nous</h3></div><div class="vz-b vz-hb"><div class="hb hb-c hb-t">${P.map(([l,n,v,k])=>bar(l,n,v/P[0][2]*100,k?'var(--futurs-ink)':'var(--sur3)','+'+f(v)+'%')+'</span></div>').join('')}</div></div><p class="vz-n">Els passatgers d'avió inclouen els residents que viatgen i les connexions.</p>`;}};
 SCR.splice(SCR.indexOf(S_('pendent')),0,{id:'pobles',act:'',t:'També passa dins de cada comarca',cap:'',map:sst({}),view:'pobles',views:['pobles'],
  body:()=>`<p>No és només una qüestió de Barcelona. A tot el país, els pobles generarien energia per a la seva ciutat de referència.</p>
   <p>El mapa no ho deixa veure, perquè suma cada comarca sencera. Però si hi mirem a dins, la ciutat més gran de cada comarca concentra bona part del consum de les llars i molt poca de la generació.</p>
   ${big([['37%','de l\'electricitat de les llars la gasta la ciutat més gran de cada comarca'],['9%','de l\'energia del vent i del sol s\'hi generaria el 2050']])}`,
  more:`<p>Les dues xifres són la suma de 38 comarques, sense les cinc de l'àrea metropolitana. Només en dues la ciutat generaria una part igual o més gran que la que gasta: el Garraf (Vilanova i la Geltrú) i l'Alta Ribagorça (el Pont de Suert).</p><p>Fem servir l'electricitat de les llars perquè s'acosta al nombre d'habitants. No és tot el consum: hi falten la indústria, els serveis, el gas i els carburants. La generació és la que preveu el PLATER a cada municipi, teulades incloses, sense la hidràulica ni l'eòlica marina.</p>`,
  src:'ICAEN, consum elèctric per municipis 2023; PLATER, potència per municipi; PROENCAT 2050. Elaboració pròpia.'},
 {id:'ciutat',act:'',t:'Els pobles també depenen de les ciutats',cap:'',map:sst({}),view:'ciutat',views:['ciutat'],
  body:()=>`<p>L'electricitat aniria sobretot dels pobles a les ciutats. En sentit contrari hi van serveis i coneixement. Les ciutats mitjanes en donen molts: 30 de les 43 comarques tenen llits per a malalts aguts. Però els més especialitzats es concentren a la metròpoli.</p>
   <p>No tot segueix aquesta regla. L'administració, comptant-hi educació i sanitat, hi pesa només una mica més que la població. I el ${f(100-q('ind'))}% de la riquesa industrial es genera fora de l'àrea metropolitana.</p>
   ${big([['5 de 5','hospitals d\'alta complexitat, a l\'àrea metropolitana'],['13','comarques sense cap llit per a malalts aguts']])}`,
  more:`<p>La ciutat no ho té tot. La dependència més forta és en el que no hi ha enlloc més: la medicina més complexa i bona part de la recerca. En llits per a malalts aguts (${f(q('llits'))}%) i en administració, la diferència amb la població és petita.</p><p>Que siguin a la ciutat no és inevitable: en part és una decisió. Repartir millor els serveis i la feina també reduiria l'energia que ha de viatjar.</p><p>Els estudiants es compten per la seu de cada universitat, sense la UOC, que és en línia. Algunes tenen també campus fora de l'àrea metropolitana. La riquesa és el valor afegit brut del 2024.</p>`,
  src:'Idescat: llits hospitalaris 2025, alumnes de grau i de doctorat 2024/25, valor afegit brut per comarques 2024 (provisional); classificació d\'hospitals del CatSalut; model propi (electricitat del 2050).'},
 {id:'turisme',act:'',t:'El turisme també té un cost',cap:'',map:sst({}),view:'turisme',views:['turisme'],
  body:()=>`<p>El turisme porta ingressos i feina, però també consumeix energia, espai i habitatge. Després de l'aturada de la pandèmia, el 2025 l'aeroport i els creuers van batre rècords.</p>
   <p>El combustible dels vols internacionals no surt al nostre balanç: es compta a part.</p>
   ${big([['11 TWh','de querosè l\'any per als vols internacionals (2023)'],['8–13%','més barat podria ser el lloguer a Barcelona si es tanquessin tots els pisos turístics, segons un estudi']])}`,
  more:`<p>A l'aeroport i als hotels, la major part del creixement és d'abans de la pandèmia: des del 2019, els passatgers han pujat un ${f(gr('aer',1))}% i les nits d'hotel, un ${f(gr('nits',1))}%. Els creueristes, un ${f(gr('creu',1))}%. El rebuig, en canvi, ha crescut sobretot ara: el 2021 un 18% dels barcelonins veia el turisme perjudicial, i el 2025, un 33%.</p><p>El querosè ha crescut menys que els passatgers: 10,5 TWh el 2015, 13 el 2019 i 10,9 el 2023, l'últim any amb dades. Hi compten tots els vols internacionals que carreguen a Catalunya, no només els dels turistes.</p><p>L'únic càlcul complet que hem trobat de la petjada del turisme a Barcelona és amb dades del 2015: el 96% era d'arribar-hi i marxar-ne.</p><p>No és un problema només de Barcelona. L'àrea metropolitana té el ${f(q('host'))}% de la riquesa que generen hotels, bars i restaurants, però el ${f(q('places'))}% de les places turístiques. L'Alt Empordà, el Baix Empordà i el Tarragonès en sumen el ${f((149658+177357+150130)/1219223*100)}%.</p>`,
  src:'Port de Barcelona; Aena; Observatori del Turisme a Barcelona, 2025; padró municipal; ICAEN, balanç 2023; Institut d\'Economia de Barcelona, 2025 (lloguers); Ajuntament de Barcelona, enquesta de percepció 2025; Rico i altres, 2019; Idescat.'});
 // v7.13: floating population (Idescat, ETCA 2024) as a special, with tourism as its second screen
 const FL=COMS.map(c=>({c,n:N.etca[c]-C[c].pop,v:(N.etca[c]/C[c].pop-1)*100})).sort((a,b)=>b.v-a.v),FR=[...FL.slice(0,3),FL.find(d=>d.c==='Tarragonès'),FL.find(d=>d.c==='Barcelonès'),...FL.slice(-3)],k0=x=>f(Math.round(Math.abs(x)/1000))+'.000',mw=(c,e)=>nf1.format(C[c].final*1000/(e?N.etca[c]:C[c].pop));
 VIEWS.flotant={l:'Població flotant',draw:h=>{h.innerHTML=`<div class="vz-h"><span class="vz-k">Gent present, comparada amb el padró · 2024</span><h3>On hi ha més gent de la que hi viu</h3></div><div class="vz-b vz-hb"><div class="hb hb-c">${FR.map(d=>bar(d.c,(d.n<0?'−':'+')+(Math.abs(d.n)<1e4?f(Math.abs(d.n)):k0(d.n))+' persones',Math.abs(d.v)/FR[0].v*100,d.v<0?'#A4703F':'var(--futurs-ink)',(d.v<0?'−':'+')+f(Math.abs(d.v))+'%')+'</span></div>').join('')}</div></div><p class="vz-n">Mitjana de tot l'any. Les tres comarques que més en guanyen, el Tarragonès, el Barcelonès i les tres que més en perden.</p>`;}};
 const fl={id:'flotant',act:'',t:'La gent que hi ha no és sempre la que hi viu',cap:'',map:sst({}),view:'flotant',views:['flotant'],
  body:()=>`<p>Turistes, segones residències, gent que treballa o estudia en una altra comarca. La població que hi ha de debò canvia, i qui hi és també fa servir energia.</p>
   <p>Al Pirineu i a la costa, de mitjana hi ha més gent que empadronats. Al voltant de Barcelona passa el contrari: molta gent passa el dia fora.</p>
   ${big([['+'+k0(FL.find(d=>d.c==='Tarragonès').n),'persones al Tarragonès, de mitjana tot l\'any'],['−'+k0(FL.find(d=>d.c==='Baix Llobregat').n),'persones al Baix Llobregat']])}`,
  more:()=>`<p>Això canvia el consum per persona. Al Baix Empordà és de ${mw('Baix Empordà')} MWh si comptem els empadronats, i de ${mw('Baix Empordà',1)} si comptem la gent que hi ha. Al Barcelonès gairebé no canvia: ${mw('Barcelonès')} i ${mw('Barcelonès',1)}.</p><p>És una mitjana anual: a l'estiu o a l'hivern la diferència pot ser molt més gran. No distingeix els turistes de la gent amb segona residència, ni de qui hi va a treballar o a estudiar.</p>`,
  src:'Idescat, població estacional ETCA 2024 i padró 2024; ICAEN i CORES 2023 (consum).'};
 const tu=S_('turisme');SCR.splice(SCR.indexOf(tu),1);SCR.splice(SCR.indexOf(S_('poblacio'))+1,0,fl,tu);
 const cf={id:'flo',t:'Poblacions flotants',d:'Turistes, segones residències i gent que treballa fora.',ids:['flotant','turisme'],extra:true};CHAPS.splice(CHAPS.findIndex(x=>x.id==='pob')+1,0,cf);fl.act=tu.act=chapLab(cf);
 {const W='#F4F0E8',u=['#A4703F','#E4DCC8'],X=200,Y=196,q=6;ART.flo={svg:`<svg viewBox="0 0 400 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="400" fill="#3f5a63"/><circle cx="322" cy="74" r="28" fill="#E4DCC8"/><rect y="236" width="400" height="60" fill="#2c454e"/><rect y="286" width="400" height="114" fill="#c9b27c"/><g transform="rotate(-9 200 330)"><rect x="196" y="88" width="8" height="256" fill="${W}"/>${d3.range(q).map(i=>{const a=x=>X+150*Math.cos(Math.PI*(1-x/q)),xa=a(i),xb=a(i+1);return `<path d="M200,84 Q${(200+xa)/2+(xa-200)*.3},100 ${xa},${Y} Q${(xa+xb)/2},${Y-16} ${xb},${Y} Q${(200+xb)/2+(xb-200)*.3},100 200,84Z" fill="${u[i%2]}"/>`;}).join('')}</g><g transform="translate(262,268)"><path d="M26,0 V-20 H64 V0" fill="none" stroke="#24201b" stroke-width="8"/><rect width="90" height="72" rx="8" fill="#24201b"/><path d="M20,0 V72 M70,0 V72" stroke="${W}" stroke-width="4"/></g></svg>`};delete ARTCACHE.flo;}
 // v7.14: chapter IV is about doing it fast and making it fair (decision by Jan Ferrer, 30/12/2026); "camp" now closes chapter III
 // pace, MW: installed at the end of 2025 (ICAEN), added during 2025 (OBERCat: wind; solar farms + self-consumption), needed by 2050 (PROENCAT)
 const RT=[['Vent',12.2,1405.9,26640],['Sol',73.34+231,1985.8,33150]].map(([l,y,now,g])=>({l,y,now,g,n:(g-now)/25})),ry=d3.sum(RT,d=>d.y),rn=d3.sum(RT,d=>d.n),rmx=d3.max(RT,d=>d.n),tens=x=>f(Math.round(x/10)*10);
 const b3=(v,mx,c,t)=>`<span style="display:flex;align-items:center"><i style="width:${v/mx*60}%;min-width:2px;height:22px;background:${c}"></i><em>${t}</em></span>`;
 VIEWS.ritme={l:'Ritme',draw:h=>{h.innerHTML=`<div class="vz-h"><span class="vz-k">Potència nova cada any · MW</span><h3>El que fem i el que caldria</h3></div><div class="vz-b vz-hb"><div class="hb hb-c">${RT.map(d=>`<div class="hb-r"><span class="hb-l"><b>${d.l}</b></span><span class="hb-b" style="display:block">${b3(d.y,rmx,'var(--futurs-ink)',f(d.y)+' el 2025')}${b3(d.n,rmx,'var(--sur3)',tens(d.n)+' calen')}</span></div>`).join('')}</div></div><p class="vz-n">Mitjana anual del 2026 al 2050 per arribar a la potència que preveu el PROENCAT. El sol inclou les teulades.</p>`;}};
 // compensation exercise: 5% of the income of every wind and ground solar farm (4% host towns + 1% neighbours, as in the 2010 Catalan wind tender), sold at 50 euros/MWh
 const CP={pct:.05,eur:50},cg=c=>C[c].g50.fv_artif+C[c].g50.fv_sol+C[c].g50.eolica,ce=c=>cg(c)*1000*CP.eur*CP.pct,ch=c=>ce(c)/C[c].pop,cT=d3.sum(COMS,ce),cP=d3.sum(COMS,c=>C[c].pop),cK=cT/102480/1e6*100; // 102.480 GWh: electricity used in 2050 with grid losses, all sectors (sheet «Balanços», C2)
 const CR=COMS.slice().sort((a,b)=>ch(b)-ch(a)).slice(0,5).map(c=>[c,'',ch(c)]).concat([['Mitjana del país','',cT/cP],['Barcelonès','',ch('Barcelonès')]]);
 VIEWS.just={l:'Compensació',draw:h=>{h.innerHTML=`<div class="vz-h"><span class="vz-k">Euros per habitant i any · exercici per al 2050</span><h3>Si els parcs donessin el 5% del que ingressen</h3></div><div class="vz-b vz-hb"><div class="hb hb-c">${CR.map(([l,n,v],i)=>bar(l,n,v/CR[0][2]*100,i<5?'var(--sur3)':'var(--futurs-ink)',(v<1?'menys d\'1':f(Math.round(v)))+' €')+'</span></div>').join('')}</div></div><p class="vz-n">Càlcul propi, amb l'energia venuda a 50 € el MWh. No és cap mesura aprovada.</p>`;}};
 SCR.push({id:'ritme',act:'',t:'Cal anar set vegades més de pressa',cap:'',map:sst({}),view:'ritme',views:['ritme'],
  body:()=>`<p>El 2025 es van instal·lar ${f(ry)} MW de vent i sol. Per arribar al que cal el 2050 n'hi hauria d'haver uns ${tens(rn)} de nous cada any.</p>
   <p>On anem més tard és en el vent. I cada any que passa continuem cremant petroli i gas que venen de fora.</p>
   ${big([['×'+f(rn/ry),'el ritme que caldria, comparat amb el del 2025'],['~'+f(Math.round((2025+rn*25/ry)/50)*50).replace('.',''),'any en què hi arribaríem si no accelerem']])}`,
  more:`<p>De projectes n'hi ha: hi ha en tràmit 8.180 MW de vent i prop d'11.000 de sol. Però autoritzar un parc eòlic demana uns 1.200 dies, i un de solar, uns 900, segons l'Observatori de les Energies Renovables.</p><p>És una mitjana: no compta els molins i les plaques que caldrà renovar pel camí, ni la xarxa i l'emmagatzematge que també s'han de construir.</p>`,
  src:'ICAEN, potència instal·lada a final del 2025 i PROENCAT 2050; OBERCat, informe 2025.'},
 {id:'just',act:'',t:'Qui acull els parcs n\'ha de sortir guanyant',cap:'',map:sst({}),view:'just',views:['just'],
  body:()=>`<p>Cal fer-ho de pressa, i cal que sigui just. Els parcs canvien el paisatge d'uns quants pobles, però l'energia serveix a tothom.</p>
   <p>Ja hi ha exemples: tres parcs pagaran 250.000 € l'any a Vilalba dels Arcs, un poble de 600 habitants. Si tots els parcs ho fessin així el 2050, els pobles que els acullen rebrien molt i a cada llar li costaria poc.</p>
   ${big([[f(Math.round(ch('Terra Alta')))+' €','per habitant i any per als municipis de la Terra Alta'],[nf1.format(cK)+' cèntims','per cada kWh, si ho paguéssim entre tots']])}
   <p><button class="btn" data-go="explora"><svg class="ico"><use href="#i-mapa"/></svg>Busca la teva comarca al mapa</button></p>`,
  more:()=>`<p>Per a una llar que gasta 3.000 kWh l'any serien uns ${f(cK*30)} €. En total, uns ${f(Math.round(cT/1e7)*10)} milions d'euros l'any.</p><p>El 5% surt dels acords de la Terra Alta: un 4% dels ingressos per als municipis amb molins i un 1% per als veïns. El càlcul inclou el vent i el sol a terra, no les teulades ni l'eòlica marina. El 2025 el preu mitjà del mercat va ser de 65 €; amb més sol i vent, el que cobren els parcs acostuma a ser més baix.</p><p>Hi ha altres maneres de fer-ho. Galícia cobra un cànon als molins (22 milions el 2024) i n'ha de destinar almenys la meitat als municipis afectats. A Dinamarca, els veïns més propers cobren cada any una part de la producció.</p><p>Els diners no ho arreglen tot: també compta on es posen els parcs i com es decideix.</p>`,
  src:'Canal 21 Ebre i Aguaita, març del 2026 (Vilalba dels Arcs); FEDEA, Apuntes 2026/01 (Galícia); Consell Nòrdic de Ministres, 2025 (Dinamarca); PLATER i PROENCAT 2050; APPA i OMIE (preu del 2025). Càlcul propi.'});
 {const ca=S_('camp'),b0=ca.body;ca.body=()=>b0().replace(/\s*<p><button class="btn" data-go="explora">[\s\S]*?<\/button><\/p>/,'').replace(" Com se'n reparteixen els beneficis i els costos encara s'ha de decidir.",'');
  const mv=['camp','ritme','pendent','just'].map(S_);mv.forEach(x=>SCR.splice(SCR.indexOf(x),1));SCR.splice(SCR.indexOf(S_('ciutat'))+1,0,...mv);
  const e=CHAPS.find(x=>x.id==='ema');e.ids=['ritme','pendent','just'];e.d='Fer-ho de pressa, i que sigui just.';mv.slice(1).forEach(x=>x.act=chapLab(e));}
 const c=CHAPS.find(x=>x.id==='int');c.ids=['viatjar','pobles','ciutat','camp'];S_('camp').act=chapLab(c);c.d='Energia cap a les ciutats, serveis cap als pobles.';S_('pobles').act=S_('ciutat').act=chapLab(c);
 CHAPS.find(x=>x.id==='sor').d='Deixar el petroli: electricitat, vent i sol.';})();

/* ===== v7.15 (30/12/2026): one home page. The cover and the catalogue of chapters were two pages; now the cover carries every chapter and special, and every way out of a chapter leads there */
(()=>{const S_=id=>SCR.find(x=>x.id===id),ico=k=>`<svg class="ico"><use href="#i-${k}"/></svg>`,HOUSE='<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 11.5 12 4.5l8 7V20h-5.5v-5.5h-5V20H4Z" fill="none" stroke="currentColor" stroke-width="2"/></svg>',panel=()=>document.getElementById('st-panel');
 const logos=()=>[...document.querySelectorAll('.st-bar>.brandlogo,.st-bar>.rnlogo')].map(x=>x.outerHTML).join('');
 let keep=0;
 const row=(id,t,items,sub)=>`<section class="cat-row" id="${id}"><h3>${t}${sub?`<span>${sub}</span>`:''}</h3><div class="cat-sc">${items.map(c=>poster(c)).join('')}</div></section>`;
 S_('inici').body=()=>{setTimeout(coverPlay,0);const nu=nextUp(),main=CHAPS.filter(c=>!c.extra),old=SEEN.size>0,
   go=(i,t,k)=>`<button class="btn${k?' primary':''}" data-ep="${i}">${t}${ico('endavant')}</button>`,first=firstOf(main[0]);
  return `<div class="cv" data-y="a"><div class="cv-txt"><p class="wl-lead">Un exercici: fer el balanç energètic de cada comarca. Què consumeix, què genera dins seu, i qui ha de sostenir qui. Avui i el 2050.</p>
    <div class="hm-go">${!old?go(first,'Comença pel capítol I',1):nu?go(nu.i,'Continua: '+SCR[nu.i].t,1)+(nu.i!==first?go(first,'Torna a començar'):''):go(first,'Torna a començar',1)}</div></div>
    <div class="cv-art">${coverSvg()}<div class="cv-y"><span class="ya">avui</span><span class="yb">2050</span></div></div></div>
   <div class="hm-rows">${row('hm-rel','El relat',main,'quatre capítols, millor en ordre')}${row('hm-esp','Especials',CHAPS.filter(c=>c.extra),'per anar més a fons')}${row('hm-soon','Properament',SOON.map((t,j)=>({id:'soon'+j,t})))}
    <section class="cat-row"><h3>Pel teu compte</h3><div class="cat-links"><button class="btn" data-xs="explora">${ico('mapa')}El mapa sencer</button><button class="btn" data-xs="totes">Totes les comarques</button><button class="btn" data-xs="auditoria">Espai d'auditoria</button></div></section></div>`;};
 // where: 'esp' = the specials, 'rel' = the story, nothing = where the visitor left the page
 goHome=where=>{stGo(SCR.indexOf(S_('inici')));const p=panel(),e=where&&document.getElementById('hm-'+where);p.scrollTop=e?Math.max(0,e.getBoundingClientRect().top-p.getBoundingClientRect().top+p.scrollTop-14):keep;};
 openCat=openChaps=()=>goHome();closeCat=()=>{};
 const op=document.getElementById('st-open-index');op.innerHTML=HOUSE+'<span>Inici</span>';op.setAttribute('aria-label','Inici: tots els capítols i especials');op.onclick=()=>goHome();
 document.querySelectorAll('.st-bar>.brandlogo,.st-bar>.rnlogo').forEach(x=>{x.style.cursor='pointer';x.addEventListener('click',()=>goHome());});
 panel().addEventListener('scroll',()=>{if(document.body.classList.contains('oncover'))keep=panel().scrollTop;});
 // each step between the home page and a chapter is a step in the browser's history, so its back button works
 let pop=false,last=null;const lab=(b,h)=>{if(b)b.innerHTML=h;};
 stGo=(f=>function(i,push){const h0=location.hash;f(i,push);const s=SCR[ST.i],p=panel(),c=chapOf(ST.i);if(!s)return;const zone=s.cover?'home':c?c.id:'';
  if(push!==false&&!pop&&last!==null&&zone!==last&&location.hash!==h0){const h=location.hash;try{history.replaceState(null,'',h0||'#inici');history.pushState(null,'',h);}catch(e){}}last=zone;
  if(s.cover){p.insertAdjacentHTML('afterbegin',`<div class="cv-logos">${logos()}</div>`);return;}
  lab(p.querySelector('[data-first]'),HOUSE+'Inici');const e=p.querySelector('.st-nav [data-go="chaps"]');if(e){e.innerHTML=(c&&c.extra?'Més especials':'Mira els especials')+ico('endavant');e.onclick=()=>goHome('esp');}})(stGo);
 stX=(f=>function(){const r=f.apply(this,arguments),b=panel().querySelector('[data-back]'),s=SCR[ST.i];document.body.classList.remove('oncover');last='x';if(b){b.innerHTML=s&&!s.cover?ico('enrere')+'Torna a «'+s.t+'»':HOUSE+'Inici';if(s&&s.cover)b.onclick=()=>goHome();}return r;})(stX);
 window.addEventListener('popstate',()=>{const id=location.hash.slice(1),i=SCR.findIndex(s=>s.id===id);if(i<0||/^auditoria/.test(id))return;pop=true;try{stGo(i,false);if(SCR[i].cover)panel().scrollTop=keep;}finally{pop=false;}});
 // on the home page these keys scroll it, instead of jumping to the next screen
 document.addEventListener('keydown',e=>{if(document.body.classList.contains('oncover')&&/^(Page|Arrow)/.test(e.key))e.stopImmediatePropagation();},true);
})();
