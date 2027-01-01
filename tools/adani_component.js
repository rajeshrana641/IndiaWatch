/* Built by tools/build_pages.py from tools/adani_data.py. Edit those, not assets/adani.js. */
(function(){
const D=__DATA__,M=__MAP__;
const root=document.getElementById('adani-viz'); if(!root||root.dataset.on) return; root.dataset.on=1;
const Y0=2014,Y1=2026,NS='http://www.w3.org/2000/svg';
const css=`#adani-viz{--av-ink:#1c1917;--av-mut:#5c5348;--av-line:#ddd5c9;--av-card:#fff;--av-land:#ebe6dd;--av-saf:#f7d3a4;--av-cen:#cfc8bd;--av-c:#95483f;--av-bjp:#c2620c;--av-oth:#2a6fb0;--av-all:#b3aca2;font-family:'Source Sans 3',system-ui,sans-serif;color:var(--av-ink);font-size:16px;line-height:1.5}
[data-theme="dark"] #adani-viz{--av-ink:#e7e5e4;--av-mut:#b5ada6;--av-line:#4a4440;--av-card:#26211e;--av-land:#3a3430;--av-saf:#7a4a1c;--av-cen:#55504b;--av-c:#d98a7f;--av-bjp:#d9771f;--av-oth:#4a90d0;--av-all:#77716b}
#adani-viz *{box-sizing:border-box}#adani-viz .av-top{display:flex;flex-wrap:wrap;gap:6px 28px;align-items:flex-end;margin:0 0 8px}
#adani-viz .av-yr{font:700 56px/1 Lora,Georgia,serif;font-variant-numeric:tabular-nums;color:var(--av-c);min-width:134px}
#adani-viz .av-n b{display:block;font:700 26px/1.15 Lora,Georgia,serif;font-variant-numeric:tabular-nums}#adani-viz .av-n span{font-size:14px;color:var(--av-mut)}
#adani-viz .av-ctl{display:flex;gap:12px;align-items:center;position:sticky;top:0;z-index:3;background:var(--av-card);border:1px solid var(--av-line);border-radius:10px;padding:8px 12px;margin:8px 0}
#adani-viz .av-play{flex:none;min-width:96px;min-height:44px;border:0;border-radius:8px;background:var(--av-c);color:#fff;font:700 15px 'Source Sans 3',system-ui,sans-serif;cursor:pointer}[data-theme="dark"] #adani-viz .av-play{color:#1c1917}
#adani-viz .av-play:focus-visible,#adani-viz input:focus-visible,#adani-viz .st:focus-visible,#adani-viz .av-row:focus-visible{outline:3px solid var(--av-oth);outline-offset:2px}
#adani-viz .av-sl{flex:1;min-width:0}#adani-viz input[type=range]{width:100%;height:32px;margin:0;accent-color:var(--av-c);display:block}#adani-viz .av-tk{display:flex;justify-content:space-between;font-size:13px;color:var(--av-mut)}
#adani-viz .av-grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:24px;align-items:start}@media(max-width:760px){#adani-viz .av-grid{grid-template-columns:minmax(0,1fr);gap:16px}#adani-viz .av-yr{font-size:46px;min-width:110px}#adani-viz .av-n b{font-size:21px}#adani-viz .av-top{gap:6px 18px}}
#adani-viz svg{display:block;width:100%;height:auto;overflow:visible}#adani-viz .st{stroke:var(--av-card);stroke-width:1.2;cursor:pointer;transition:fill .5s}#adani-viz .st.sel{stroke:var(--av-ink);stroke-width:2.4}
#adani-viz .bub{fill:var(--av-c);fill-opacity:.86;stroke:var(--av-card);stroke-width:2;pointer-events:none}#adani-viz .bt{font:700 17px 'Source Sans 3',system-ui,sans-serif;fill:var(--av-card);text-anchor:middle;pointer-events:none}#adani-viz .bl{font:600 15px 'Source Sans 3',system-ui,sans-serif;fill:var(--av-ink);text-anchor:middle;paint-order:stroke;stroke:var(--av-card);stroke-width:3.5px;pointer-events:none}
#adani-viz .av-lg{display:flex;flex-wrap:wrap;gap:4px 16px;font-size:14px;color:var(--av-mut);margin:6px 0 0}#adani-viz .av-lg i{display:inline-block;width:13px;height:13px;border-radius:3px;margin-right:6px;vertical-align:-1px}
#adani-viz h3{font:700 19px/1.3 Lora,Georgia,serif;margin:0 0 8px;color:var(--av-ink)}#adani-viz .av-rows{position:relative}
#adani-viz .av-row{position:absolute;left:0;right:0;height:32px;display:grid;grid-template-columns:128px 1fr 92px;white-space:nowrap;gap:8px;align-items:center;font-size:15px;background:none;border:0;padding:0;text-align:left;color:inherit;font-family:inherit;cursor:pointer;transition:transform .45s,opacity .4s}
#adani-viz .av-bar{height:16px;background:var(--av-c);border-radius:0 4px 4px 0;min-width:2px}#adani-viz .av-row span:last-child{text-align:right;font-variant-numeric:tabular-nums}
#adani-viz .av-stk{display:flex;gap:2px;height:26px;margin:4px 0 6px}#adani-viz .av-stk div{min-width:0;border-radius:3px}
#adani-viz .av-box{border-top:1px solid var(--av-line);padding:16px 0 4px;margin-top:16px}#adani-viz .av-det ul{margin:0;padding:0;list-style:none}#adani-viz .av-det li{padding:8px 0;border-bottom:1px solid var(--av-line)}#adani-viz .av-det small{display:block;color:var(--av-mut);font-size:14px}#adani-viz a{color:var(--av-c)}
#adani-viz .ax{font:15px 'Source Sans 3',system-ui,sans-serif;fill:var(--av-mut)}#adani-viz .wl{fill:none;stroke:var(--av-c);stroke-width:2.5;stroke-linejoin:round}#adani-viz .wg{stroke:var(--av-line);stroke-width:1}
@media(min-width:761px){#pane-adani #adani-viz .av-ctl{top:52px}}
@media(prefers-reduced-motion:reduce){#adani-viz *{transition:none!important}}`;
const small=root.clientWidth<600;
const st=document.createElement('style');st.textContent=css+(small?'#adani-viz .bt{font-size:23px}#adani-viz .bl{font-size:20px;stroke-width:4.5px}':'');document.head.appendChild(st);
const cr=v=>{v=Math.round(v);return v>=1e5?'₹'+(v/1e5).toFixed(2)+' lakh crore':'₹'+v.toLocaleString('en-IN')+' crore'};
const sh=v=>v>=1e5?(v/1e5).toFixed(2)+' L cr':v>=1000?Math.round(v).toLocaleString('en-IN')+' cr':Math.round(v)+' cr';
const nm=id=>id==='in'?'All India':M[id].n;
const ids=[...new Set(D.a.map(a=>a[1]))];
const cum={};ids.forEach(i=>{cum[i]=[];for(let y=Y0,s=0;y<=Y1;y++){D.a.forEach(a=>{if(a[1]===i&&a[0]===y)s+=a[3]});cum[i].push(s)}});
const grp={};['bjp','other','in'].forEach(g=>{grp[g]=[];for(let y=Y0,s=0;y<=Y1;y++){D.a.forEach(a=>{if(a[5]===g&&a[0]===y)s+=a[3]});grp[g].push(s)}});
const at=(arr,t)=>{const x=t-Y0,i=Math.min(Math.floor(x),Y1-Y0-1),f=x-i;return arr[i]+(arr[i+1]-arr[i])*f};
root.innerHTML=`<div class="av-top"><div class="av-yr" id="av-y" aria-live="off"></div><div class="av-n"><b id="av-t"></b><span>published value of projects counted so far</span></div><div class="av-n"><b id="av-c"></b><span>projects</span></div><div class="av-n"><b id="av-w"></b><span>Forbes wealth estimate that year. Recent ones include family</span></div></div>
<div class="av-ctl"><button type="button" class="av-play" id="av-p">▶ Play</button><div class="av-sl"><input id="av-s" type="range" min="${Y0}" max="${Y1}" step="1" value="${Y0}" aria-label="Year"><div class="av-tk" aria-hidden="true"><span>2014</span><span>2017</span><span>2020</span><span>2023</span><span>2026</span></div></div></div>
<div class="av-grid"><div><svg id="av-m" viewBox="0 0 630 696" role="group" aria-label="Map of India. Circle size shows the value of awards in each state."></svg><div class="av-lg"><span><i style="background:var(--av-saf)"></i>BJP or its alliance governs</span><span><i style="background:var(--av-land)"></i>Other parties govern</span><span><i style="background:var(--av-cen)"></i>Central rule</span><span><i style="background:var(--av-c);border-radius:50%"></i>Bigger circle, bigger value</span></div><p style="font-size:14px;color:var(--av-mut);margin:4px 0 0">25k means ₹25,000 crore. Tap a state to see its awards.</p></div>
<div><h3>State by state</h3><div class="av-rows" id="av-r"></div><div class="av-box"><h3>Who governed the state when it was awarded</h3><div class="av-stk" id="av-k" role="img"></div><div class="av-lg" id="av-kl"></div></div></div></div>
<div class="av-box av-det" id="av-d" aria-live="polite"></div>
<div class="av-box"><h3>Gautam Adani’s wealth, US$ billion</h3><svg id="av-l" viewBox="0 0 ${small?430:900} 300" role="img" aria-label="Wealth by year: ${Object.entries(D.w).map(e=>e[0]+' $'+e[1]+' billion').join(', ')}"></svg></div>`;
const $=i=>document.getElementById(i),E=(t,a,p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e};
const m=$('av-m'),land={},bub={};
for(const i in M){const e=E('path',{d:M[i].d,class:'st',tabindex:cum[i]?0:-1,role:'button','aria-label':M[i].n},m);E('title',{},e).textContent=M[i].n;e.onclick=()=>pick(i);e.onkeydown=v=>{if(v.key==='Enter'||v.key===' '){v.preventDefault();pick(i)}};land[i]=e}
const off={mp:[-4,2],gj:[-4,-4],mh:[-8,-4],br:[4,2],as:[10,6],up:[0,2],ut:[2,0],ap:[4,4],tg:[2,-4],kl:[-2,0],rj:[0,0]};
[...ids].sort((a,b)=>cum[b][12]-cum[a][12]).forEach(i=>{let c=i==='in'?[478,520]:M[i].c;const o=off[i]||[0,0];const g=E('g',{transform:`translate(${c[0]+o[0]} ${c[1]+o[1]})`},m);bub[i]={c:E('circle',{class:'bub',r:0},g),t:E('text',{class:'bt',y:small?8:6},g),l:E('text',{class:'bl'},g)};if(i==='in')bub[i].l.textContent='Several states';else bub[i].l.textContent=nm(i)});
const rows={};ids.forEach(i=>{const r=document.createElement('button');r.type='button';r.className='av-row';r.innerHTML=`<span>${nm(i)}</span><div class="av-bar"></div><span></span>`;r.onclick=()=>pick(i);$('av-r').appendChild(r);rows[i]=r});
$('av-r').style.height=ids.length*32+'px';
const mx=Math.max(...ids.map(i=>cum[i][12]));
const l=$('av-l'),R=small?395:850,X=y=>50+(y-Y0)*((R-50)/(Y1-Y0)),Yv=v=>255-v*1.45;
[0,50,100,150].forEach(v=>{E('line',{class:'wg',x1:50,x2:R,y1:Yv(v),y2:Yv(v)},l);E('text',{class:'ax',x:42,y:Yv(v)+5,'text-anchor':'end'},l).textContent=v});
for(let y=Y0;y<=Y1;y+=small?4:2)E('text',{class:'ax',x:X(y),y:284,'text-anchor':'middle'},l).textContent=y;
const wl=E('path',{class:'wl'},l),wd=E('circle',{r:7,fill:'var(--av-c)',stroke:'var(--av-card)','stroke-width':2},l),wt=E('text',{class:'bl','font-size':18},l);wt.style.fontSize='20px';
const W=[];for(let y=Y0;y<=Y1;y++)W.push(D.w[y]);
let t=Y0,sel=null,yr=0,run=0,last=0;
function draw(){const y=Math.ceil(t-1e-6),whole=Math.abs(t-Math.round(t))<1e-6;
 $('av-y').textContent=y;let tot=0;ids.forEach(i=>tot+=at(cum[i],t));$('av-t').textContent=cr(tot);$('av-c').textContent=D.a.filter(a=>a[0]<=y).length;$('av-w').textContent='$'+W[y-Y0]+' bn';
 ids.forEach(i=>{const v=at(cum[i],t),r=v>0?Math.max(4,Math.sqrt(v)*.19):0,b=bub[i];b.c.setAttribute('r',r);b.t.textContent=r>(small?25:21)?(v>=1e5?(v/1e5).toFixed(1)+'L':Math.round(v/1000)+'k'):'';b.l.setAttribute('y',r+(small?19:15));b.l.style.display=r>(small?17:13)?'':'none'});
 const o=[...ids].sort((a,b)=>at(cum[b],t)-at(cum[a],t)||cum[b][12]-cum[a][12]);o.forEach((i,n)=>{const v=at(cum[i],t),r=rows[i];r.style.transform=`translateY(${n*32}px)`;r.style.opacity=v>0?1:.0;r.style.pointerEvents=v>0?'':'none';r.tabIndex=v>0?0:-1;r.children[1].style.width=v/mx*100+'%';r.children[2].textContent=v>0?'₹'+sh(v):''});
 let p='';const n=t-Y0;for(let k=0;k<=Math.floor(n+1e-6);k++)p+=(k?'L':'M')+X(Y0+k)+' '+Yv(W[k]);const wv=at(W,t);if(n%1>1e-6)p+='L'+X(t)+' '+Yv(wv);wl.setAttribute('d',p);wd.setAttribute('cx',X(t));wd.setAttribute('cy',Yv(wv));wt.setAttribute('x',Math.min(X(t),R-28));wt.setAttribute('y',Yv(wv)-15);wt.textContent='$'+(whole?W[y-Y0]:wv.toFixed(0))+' bn';
 const G=['bjp','other','in'].map(g=>at(grp[g],t)),S=G[0]+G[1]+G[2];$('av-k').innerHTML=G.map((v,k)=>v>0?`<div style="flex:${v};background:var(--av-${['bjp','oth','all'][k]})"></div>`:'').join('');
 if(y!==yr){yr=y;for(const i in M){const s=(D.b[i]||[]).includes(y),c=(D.c[i]||[]).includes(y);land[i].style.fill=c?'var(--av-cen)':s?'var(--av-saf)':'var(--av-land)'}$('av-s').value=y;$('av-s').setAttribute('aria-valuetext',y+', '+cr(tot));detail()}
 $('av-kl').innerHTML=['BJP or its alliance','Other parties','Spread over several states'].map((n,k)=>`<span><i style="background:var(--av-${['bjp','oth','all'][k]})"></i>${n}: ${S?Math.round(G[k]/S*100):0}%</span>`).join('');$('av-k').setAttribute('aria-label',$('av-kl').textContent)}
function detail(){const L=D.a.filter(a=>sel?a[1]===sel&&a[0]<=yr:a[0]===yr);const h=sel?`${nm(sel)}, up to ${yr}`:`Awarded in ${yr}`;
 $('av-d').innerHTML=`<h3>${h}</h3>`+(sel?`<p style="margin:0 0 6px"><button type="button" id="av-x" style="background:none;border:0;padding:8px 0;color:var(--av-c);font:inherit;text-decoration:underline;cursor:pointer">Show all states for ${yr}</button></p>`:'')+(L.length?'<ul>'+L.map(a=>`<li><b>${a[2]}</b>, ${sel?a[0]:nm(a[1])}: ${cr(a[3])}<small>${a[4]==='Competitive bid'?'Won by competitive bid':'Awarded by '+(a[4]==='Centre'?'a central agency':'a state agency')}. ${a[6]} Source: ${a[7].map(s=>`<a href="${s[1]}" target="_blank" rel="noopener">${s[0]}</a>`).join(' · ')}</small></li>`).join('')+'</ul>':`<p style="margin:0">${sel?'No award with a published value that we could count here.':'We found no award with a published value for this year.'}</p>`);
 const x=$('av-x');if(x)x.onclick=()=>pick(null)}
function pick(i){if(sel)land[sel]&&land[sel].classList.remove('sel');sel=i===sel?null:i;if(sel&&land[sel])land[sel].classList.add('sel');detail()}
function stop(){run=0;$('av-p').textContent=t>=Y1?'↻ Replay':'▶ Play'}
function tick(n){if(!run)return;const d=Math.min(60,n-last);last=n;t=Math.min(Y1,t+d/1100);if(t>=Y1){t=Y1;draw();stop();return}draw();requestAnimationFrame(tick)}
function play(){if(t>=Y1)t=Y0;run=1;$('av-p').textContent='❚❚ Pause';last=performance.now();requestAnimationFrame(tick)}
$('av-p').onclick=()=>run?(t=Math.round(t),draw(),stop()):play();
$('av-s').oninput=e=>{t=+e.target.value;draw();stop()};
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;if(calm)t=Y1;draw();stop();
if(!calm&&'IntersectionObserver'in window){const io=new IntersectionObserver(e=>{if(e[0].isIntersecting){io.disconnect();if(!run&&t===Y0)play()}},{threshold:.35});io.observe(m)}
})();
