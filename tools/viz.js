/* Built by tools/build_pages.py from tools/viz_data.py. Edit those, not assets/viz.js. */
(function(){
const D=__DATA__,NS='http://www.w3.org/2000/svg',calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const css=`.iwv{--k:#1c1917;--m:#5c5348;--l:#ddd5c9;--c:#fff;--a:#95483f;--o:#c2620c;--b:#2a6fb0;--g:#8d867d;--paper:#fdf6ee;--gold:#d9a21b;--gold2:#8a6200;--dk:#3b3532;font:16px/1.5 'Source Sans 3',system-ui,sans-serif;color:var(--k)}
[data-theme="dark"] .iwv{--k:#e7e5e4;--m:#b5ada6;--l:#4a4440;--c:#26211e;--a:#d98a7f;--o:#e08a35;--b:#5a9fdc;--g:#8a827b;--paper:#2f2824;--gold:#d9a21b;--gold2:#5e4300;--dk:#a89f97}
.iwv *{box-sizing:border-box}.iwv .top{display:flex;flex-wrap:wrap;gap:6px 28px;align-items:flex-end;margin:0 0 8px}.iwv .yr{font:700 50px/1 Lora,Georgia,serif;color:var(--a);font-variant-numeric:tabular-nums;min-width:128px}.iwv .yr.w{min-width:196px}
.iwv .n b{display:block;font:700 25px/1.15 Lora,Georgia,serif;font-variant-numeric:tabular-nums}.iwv .n span{font-size:14px;color:var(--m)}
.iwv .ctl{display:flex;gap:12px;align-items:center;position:sticky;top:0;z-index:3;background:var(--c);border:1px solid var(--l);border-radius:10px;padding:8px 12px;margin:8px 0 12px}@media(min-width:761px){.pane .iwv .ctl{top:52px}}
.iwv .play{flex:none;min-width:96px;min-height:44px;border:0;border-radius:8px;background:var(--a);color:#fff;font:700 15px 'Source Sans 3',system-ui,sans-serif;cursor:pointer}[data-theme="dark"] .iwv .play{color:#1c1917}.iwv input{flex:1;min-width:0;height:32px;margin:0;accent-color:var(--a)}
.iwv button:focus-visible,.iwv input:focus-visible,.iwv [tabindex]:focus-visible{outline:3px solid var(--b);outline-offset:2px}
.iwv svg,.iwv canvas{display:block;width:100%;height:auto}.iwv .lg{display:flex;flex-wrap:wrap;gap:4px 18px;font-size:14px;color:var(--m);margin:8px 0 0}.iwv .lg i{display:inline-block;width:13px;height:13px;border-radius:50%;margin-right:6px;vertical-align:-1px}
.iwv .card{border:1px solid var(--l);border-radius:10px;padding:12px 16px;margin:12px 0 0;min-height:112px}.iwv .card h3{font:700 19px/1.3 Lora,Georgia,serif;margin:0 0 4px;color:var(--k)}.iwv .card p{margin:0 0 4px;max-width:none}.iwv .n b,.iwv .yr{word-spacing:-.12em}.iwv a{color:var(--a)}
.iwv .sheet{background:var(--paper);border:1px solid var(--l);border-radius:10px;padding:10px;position:relative;overflow:hidden}.iwv .stamp{position:absolute;left:50%;top:44%;border:5px solid var(--a);color:var(--a);background:var(--paper);border-radius:10px;padding:8px 18px;text-align:center;pointer-events:none;opacity:0;max-width:92%;width:max-content}.iwv .stamp b{display:block;font:800 30px/1.1 'Source Sans 3',system-ui,sans-serif;letter-spacing:3px}.iwv .stamp span{font-weight:700;font-size:16px;line-height:1.25;display:block}
.iwv .tx{font:600 15px 'Source Sans 3',system-ui,sans-serif;fill:var(--k)}.iwv .tm{font:15px 'Source Sans 3',system-ui,sans-serif;fill:var(--m)}.iwv .bn{cursor:pointer}
@media(max-width:600px){.iwv .yr{font-size:40px;min-width:92px}.iwv .yr.w{min-width:150px}.iwv .n b{font-size:21px}.iwv .top{gap:6px 18px}.iwv .stamp b{font-size:23px}.iwv .stamp{padding:6px 12px}}`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
const E=(t,a,p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e};
const cr=v=>{v=Math.round(v);return v>=1e5?'₹'+(v/1e5).toFixed(v>=1e7?1:2)+' lakh crore':'₹'+v.toLocaleString('en-IN')+' crore'};
const lk=v=>v>=100?(v/100).toFixed(2)+' crore':(v%1?v.toFixed(2):v)+' lakh';
const lerp=(a,b,f)=>a+(b-a)*f,cl=(x,a,b)=>Math.max(a,Math.min(b,x)),ease=f=>f*f*(3-2*f);
/* one engine: t runs 0..n, draw(t) paints that moment, so play and drag always agree */
function rig(root,n,label,ms,draw,settle){
  const c=document.createElement('div');c.className='ctl';c.innerHTML=`<button type="button" class="play">▶ Play</button><input type="range" min="0" max="${n}" step="1" value="0" aria-label="Move through time">`;
  root.querySelector('.top').after(c);const b=c.firstChild,s=c.lastChild;let t=0,on=false,last=0,touched=false,rest=0;
  const paint=()=>{draw(t);s.value=Math.floor(t+1e-6);s.setAttribute('aria-valuetext',label(t))};
  const set=v=>{on=v;b.textContent=v?'❚❚ Pause':(t>=n?'↻ Replay':'▶ Play');if(v){last=0;requestAnimationFrame(tick)}};
  function tick(now){if(!on){if(settle&&rest-->0&&root.offsetParent){draw(t);requestAnimationFrame(tick)}return}if(!root.offsetParent){set(false);return}
    if(last)t=Math.min(n,t+Math.min(60,now-last)/ms(t));last=now;paint();if(t>=n){rest=70;set(false);if(settle)requestAnimationFrame(tick)}else requestAnimationFrame(tick)}
  b.onclick=()=>{touched=true;if(!on&&t>=n)t=0;set(!on)};
  s.oninput=()=>{touched=true;on=false;t=+s.value;rest=70;paint();set(false);if(settle)requestAnimationFrame(tick)};
  root.go=v=>{touched=true;on=false;t=v;rest=70;paint();set(false);if(settle)requestAnimationFrame(tick)};
  if(calm)t=n;paint();set(false);
  if(!calm)new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){o.disconnect();if(!touched)set(true)}},{threshold:.15}).observe(root.querySelector('.stage'));
  new MutationObserver(()=>draw(t)).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
}
const V={
/* 1. exam leaks: an OMR answer sheet that gets filled in */
exams(root){
  const X=D.exams,N=X.length,U=.5,small=root.clientWidth<600,cum=[0];X.forEach(e=>cum.push(cum[cum.length-1]+e[3]));
  const total=Math.round(cum[N]/U),own=[];for(let i=0;i<total;i++){const m=(i+.5)*U;let j=0;while(j<N-1&&cum[j+1]<m)j++;own.push(j)}
  const first=X.map((e,j)=>own.indexOf(j)),cnt=X.map((e,j)=>own.filter(o=>o===j).length);
  root.innerHTML=`<div class="top"><div class="yr"></div><div class="n"><b></b><span>candidates hit so far</span></div><div class="n"><b></b><span>exams cancelled</span></div></div><div class="stage"><div class="sheet"><svg role="img"></svg><div class="stamp"><b>CANCELLED</b><span></span></div></div></div><div class="lg"><span><i style="background:var(--a)"></i>This exam</span><span><i style="background:var(--dk)"></i>Earlier exams</span><span>One bubble is 50,000 candidates. Tap any filled bubble.</span></div><div class="card" aria-live="polite"></div>`;
  const cols=small?3:6,rows=Math.ceil(total/4/cols),cw=small?142:150,rh=small?25:27,W=cols*cw,H=rows*rh+6,svg=root.querySelector('svg'),R=small?9:9.5;svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.setAttribute('aria-label',`Answer sheet with ${total} filled bubbles, each standing for 50,000 candidates`);
  const bub=[];for(let i=0;i<total;i++){const q=Math.floor(i/4),x=(Math.floor(q/rows))*cw,y=(q%rows)*rh+rh/2+3;if(i%4===0){const l=E('text',{class:'tm',x:x+27,y:y+5,'text-anchor':'end',style:'font-size:14px'},svg);l.textContent=q+1}
    const cx=x+44+(i%4)*(R*2+5);const g=E('circle',{cx,cy:y,r:R,fill:'none',stroke:'var(--g)','stroke-width':1.3},svg),f=E('circle',{cx,cy:y,r:0,class:'bn'},svg);f.onclick=()=>{root.go(own[i]+1)};bub.push(f)}
  const [bT,bN]=root.querySelectorAll('.n b'),yr=root.querySelector('.yr'),stamp=root.querySelector('.stamp'),sp=stamp.lastChild,card=root.querySelector('.card');let shown=-1;
  rig(root,N,t=>{const j=cl(Math.ceil(t-1e-6)-1,0,N-1);return X[j][0]+', '+X[j][1]+', '+X[j][2]},t=>1500+Math.min(2600,X[Math.min(N-1,Math.floor(t))][3]*90),t=>{
    const j=cl(Math.ceil(t-1e-6)-1,0,N-1),f=t<=0?0:t-j,fill=cl(f/.6,0,1),sc=cl((f-.6)/.1,0,1);
    yr.textContent=X[j][0];bT.textContent=lk(+(t>=N?cum[N]:cum[j]+X[j][3]*fill).toFixed(2));bN.textContent=t<=0?0:j+(sc>=1||f>=1?1:0);
    for(let i=0;i<total;i++){const o=own[i];let r=0;if(t>0){if(o<j)r=1;else if(o===j)r=cl(fill*(cnt[j]+2)-(i-first[j]),0,1)}bub[i].setAttribute('r',(R*r).toFixed(1));bub[i].setAttribute('fill',o===j?'var(--a)':'var(--dk)')}
    const done=t>=N;stamp.style.opacity=t<=0?0:done?0:sc;stamp.style.transform=`translate(-50%,-50%) rotate(-8deg) scale(${2.2-1.2*ease(sc)})`;
    if(shown!==j){shown=j;const e=X[j];sp.textContent=e[1]+', '+e[2]+': '+lk(e[3]);card.innerHTML=`<h3>${e[0]}: ${e[1]}, ${e[2]}</h3><p><b>${lk(e[3])} candidates.</b> ${e[4]}</p><p style="font-size:14px">${e[5].map(s=>`<a href="${s[1]}" target="_blank" rel="noopener">${s[0]}</a>`).join(' · ')}</p>`}
  });
},
/* 2. state debt: balloons. size = rupees owed, height = share of the state's economy */
debt(root){
  const S=D.states,T=D.debt,small=root.clientWidth<600,W=small?430:940,H=small?760:600,N=12;let sel=null;
  root.innerHTML=`<div class="top"><div class="yr"></div><div class="n"><b></b><span>owed by all states and UTs</span></div><div class="n"><b></b><span>of the country’s yearly output by state</span></div></div><div class="stage"><svg viewBox="0 0 ${W} ${H}" role="group" aria-label="Balloons for 28 states. Bigger means more debt in rupees, higher means more debt compared with the state’s economy."></svg></div><div class="lg"><span><i style="background:var(--o)"></i>Heavier load than 2014</span><span><i style="background:var(--b)"></i>Lighter</span><span><i style="background:var(--g)"></i>About the same (within 1 point)</span></div><div class="card" aria-live="polite"></div>`;
  root.querySelectorAll('.n span')[1].textContent='of the states’ combined economy';
  const svg=root.querySelector('svg'),L=small?38:52,Y=p=>H-48-(p-10)/52*(H-84),at=(a,t)=>{const i=Math.min(N-1,Math.floor(t)),f=t-i;const p=a[i],q=a[i+1];return p==null?(q==null?null:q):lerp(p,q,f)};
  for(let p=10;p<=60;p+=10){E('line',{x1:L,x2:W,y1:Y(p),y2:Y(p),stroke:'var(--l)'},svg);const l=E('text',{class:'tm',x:L-6,y:Y(p)+5,'text-anchor':'end'},svg);l.textContent=p+'%'}
  const mr=small?36:52,Rr=d=>Math.max(small?7:8,mr*Math.sqrt(d/1042858));
  const o=[...S].sort((a,b)=>b.d[12]-a.d[12]);o.forEach((s,i)=>{const rr=Rr(s.d[12]);s.h=L+rr+2+((i*.61803+.12)%1)*(W-L-2*rr-4);s.x=s.h;const g=E('g',{class:'bn',tabindex:0,role:'button','aria-label':s.n},svg);s.g=g;s.s=E('path',{fill:'none',stroke:'var(--m)','stroke-width':1.2},g);s.b=E('path',{stroke:'var(--c)','stroke-width':1.5},g);s.i=E('ellipse',{fill:'#fff','fill-opacity':.28},g);s.t=E('text',{class:'tx','text-anchor':'middle'},g);s.t.textContent=s.k;const pk=()=>{sel=s;info(lastT)};g.onclick=pk;g.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();pk()}}});
  const [bT,bP]=root.querySelectorAll('.n b'),yr=root.querySelector('.yr'),card=root.querySelector('.card');let lastT=0,key='';
  const info=t=>{const y=Math.round(t),k=y+(sel?sel.k:'');if(k===key)return;key=k;const pl=y===12?' (budget plan)':y===11?' (revised estimate)':'';
    if(sel){const b=sel.k==='TG'?2:0;card.innerHTML=`<h3>${sel.n}</h3><p>March ${2014+y}${pl}: owes <b>${sel.d[y]?cr(sel.d[y]):'no figure'}</b>${sel.p[y]!=null?`, or ₹${sel.p[y]} for every ₹100 its economy makes in a year`:''}.</p><p>March ${2014+b} to March 2026: ${cr(sel.d[b])} to ${cr(sel.d[12])}, and ${sel.p[b]}% to ${sel.p[12]}% of the economy.</p>`}
    else{const r=S.filter(s=>s.p[y]!=null).sort((a,b)=>b.p[y]-a.p[y]);card.innerHTML=`<h3>Heaviest load in March ${2014+y}${pl}</h3><p>${r.slice(0,5).map(s=>`${s.n} ${s.p[y]}%`).join(', ')}.</p><p>Lightest: ${r.slice(-3).reverse().map(s=>`${s.n} ${s.p[y]}%`).join(', ')}. Tap a balloon for its numbers.</p>`}};
  let ph=0;
  rig(root,N,t=>'March '+(2014+Math.round(t)),()=>1500,t=>{lastT=t;ph+=.04;yr.textContent=2014+Math.round(t);bT.textContent=cr(at(T,t));bP.textContent=at(D.debtp,t).toFixed(1)+'%';
    const v=S.filter(s=>{const p=at(s.p,t);s.on=p!=null&&(s.k!=='TG'||t>=1.5);s.g.style.display=s.on?'':'none';if(!s.on)return false;s.y=Y(p);s.r=Rr(at(s.d,t));const b=s.k==='TG'?s.p[2]:s.p[0];s.f=p-b>1?'var(--o)':p-b<-1?'var(--b)':'var(--g)';return true});
    for(let k=0;k<(t===0?160:40);k++){v.forEach(s=>s.x+=(s.h-s.x)*.008);for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++){const a=v[i],b=v[j],dy=a.y-b.y,m=a.r+b.r+3+(a.r<14||b.r<14?10:0);if(Math.abs(dy)>=m)continue;const nd=Math.sqrt(m*m-dy*dy);let dx=a.x-b.x;if(Math.abs(dx)<nd){const g=(nd-Math.abs(dx))*.5*(dx<0?-1:1),w=b.r*b.r/(a.r*a.r+b.r*b.r);a.x+=g*w*1.2;b.x-=g*(1-w)*1.2}}v.forEach(s=>s.x=cl(s.x,L+s.r+2,W-s.r-2))}
    v.forEach(s=>{const x=s.x,y=s.y,r=s.r,w=Math.sin(ph+s.h)*4,e=Math.min(H-4,y+r+18+r*.7);s.s.setAttribute('d',`M${x} ${y+r}q${w} ${(e-y-r)/2} 0 ${e-y-r}`);s.b.setAttribute('d',`M${x-r} ${y}a${r} ${r} 0 1 1 ${2*r} 0a${r} ${r} 0 0 1 ${-r*.88} ${r*.99}l${r*.09+2} 4h${-r*.42-4}l${r*.09+2} -4a${r} ${r} 0 0 1 ${-r*.88} ${-r*.99}z`);s.b.setAttribute('fill',s.f);s.b.setAttribute('stroke',sel===s?'var(--k)':'var(--c)');
      s.i.setAttribute('cx',x-r*.36);s.i.setAttribute('cy',y-r*.42);s.i.setAttribute('rx',r*.2);s.i.setAttribute('ry',r*.28);const inn=r>14;s.t.setAttribute('x',inn?x:x+r+3);s.t.setAttribute('text-anchor',inn?'middle':x>W-40?'end':'start');if(!inn&&x>W-40)s.t.setAttribute('x',x-r-3);s.t.setAttribute('y',y+5);s.t.style.fill=inn?'#fff':'var(--k)';s.t.style.fontSize=(inn?cl(r*.75,14,24):small?16:14)+'px';if(inn&&document.documentElement.dataset.theme==='dark')s.t.style.fill='#1c1917'});
    info(t)},true);
},
/* 3. party money: coins fall into two jars */
money(root){
  const Y=Object.keys(D.money),M=Object.values(D.money),N=Y.length,U=50,small=root.clientWidth<600;
  root.innerHTML=`<div class="top"><div class="yr w"></div><div class="n"><b></b><span>BJP income so far</span></div><div class="n"><b></b><span>Congress income so far</span></div></div><div class="stage"><canvas role="img" aria-label="Two jars filling with coins. By 2024-25 the BJP jar holds ₹25,776 crore and the Congress jar ₹6,302 crore."></canvas></div><div class="lg"><span><i style="background:var(--gold)"></i>Coin: ₹50 crore of declared income</span><span><i style="background:var(--dk)"></i>₹50 crore from electoral bonds, where the public was not told who paid</span></div><div class="card" aria-live="polite"></div>`;
  const cv=root.querySelector('canvas'),x=cv.getContext('2d'),W=small?430:940,H=small?500:600,dpr=Math.max(2,window.devicePixelRatio||1);cv.width=W*dpr*(small?1:1);cv.height=H*dpr;
  const jw=small?184:330,jr=[W/4-jw/2+(small?0:30),W*3/4-jw/2-(small?0:30)],per=small?15:20,cw=jw/per,rad=cw/2-.5,ch=cw*(small?.86:.84),base=H-46;
  const coins=[0,1].map(p=>{const a=[];let ci=0,cb=0,qi=0,qb=0;M.forEach((m,y)=>{ci+=m[p*2]-m[p*2+1];cb+=m[p*2+1];const ni=Math.round(ci/U)-qi,nb=Math.round(cb/U)-qb;qi+=ni;qb+=nb;const n=ni+nb;let u=0;for(let k=0;k<n;k++){const bd=Math.floor((k+1)*nb/n)>u;if(bd)u++;a.push({t:y+.08+.8*(k+1)/n,b:bd,j:((k*7919+y*31+p*13)%17-8)/8})}});return a});
  const [b1,b2]=root.querySelectorAll('.n b'),yr=root.querySelector('.yr'),card=root.querySelector('.card');let shown=-1;
  const cumv=(i,t)=>{let s=0;M.forEach((m,y)=>s+=m[i]*cl((t-y)/.88,0,1));return s};
  rig(root,N,t=>Y[cl(Math.ceil(t-1e-6)-1,0,N-1)],()=>2300,t=>{
    const c=getComputedStyle(root),v=n=>c.getPropertyValue(n).trim(),j=cl(Math.ceil(t-1e-6)-1,0,N-1);yr.textContent=Y[j];b1.textContent=cr(cumv(0,t));b2.textContent=cr(cumv(2,t));
    x.setTransform(dpr,0,0,dpr,0,0);x.clearRect(0,0,W,H);
    [0,1].forEach(p=>{const L=jr[p],top=50;
      coins[p].forEach((q,i)=>{const row=Math.floor(i/per),k=i%per,sy=base-8-rad-row*ch,sx=L+cw*.5+k*cw*(per-1.5)/(per-1)+(row%2?cw*.5:0),fl=.22;if(t<q.t-fl)return;const f=cl((t-q.t+fl)/fl,0,1),y=lerp(-20,sy,f*f),xx=lerp(L+jw/2+q.j*jw*.12,sx,f);
        x.beginPath();x.arc(xx,y,rad,0,7);x.fillStyle=q.b?v('--dk'):v('--gold');x.fill();x.lineWidth=1;x.strokeStyle=q.b?v('--c'):v('--gold2');x.stroke();if(!small||rad>6){x.fillStyle=q.b?v('--c'):v('--gold2');x.font=`700 ${rad*1.35}px sans-serif`;x.textAlign='center';x.textBaseline='middle';x.fillText(q.b?'?':'₹',xx,y+.5)}});
      x.lineWidth=3;x.strokeStyle=v('--m');x.beginPath();const a=L-7,b=L+jw+7,r=22;x.moveTo(a-6,top);x.lineTo(a,top+10);x.lineTo(a,base-r);x.quadraticCurveTo(a,base,a+r,base);x.lineTo(b-r,base);x.quadraticCurveTo(b,base,b,base-r);x.lineTo(b,top+10);x.lineTo(b+6,top);x.stroke();
      x.textBaseline='alphabetic';x.textAlign='center';x.fillStyle=v('--k');x.font="700 20px Lora,Georgia,serif";x.fillText(p?'Congress':'BJP',L+jw/2,H-14)});
    if(shown!==j){shown=j;const m=M[j];card.innerHTML=`<h3>${Y[j]}</h3><p><b>BJP ${cr(m[0])}</b>${m[1]?`, of which ${cr(m[1])} came from electoral bonds`:''}.</p><p><b>Congress ${cr(m[2])}</b>${m[3]?`, of which ${cr(m[3])} came from electoral bonds`:''}.</p>`}
  });
},
/* 4. income tax: 100 filers walk between two sides; payers carry the bill */
tax(root){
  const X=D.tax,N=X.length-1,small=root.clientWidth<600,W=small?430:940,H=small?690:500;
  root.innerHTML=`<div class="top"><div class="yr w"></div><div class="n"><b></b><span>filers owe tax</span></div><div class="n"><b></b><span>average bill per payer</span></div><div class="n"><b></b><span>income tax collected</span></div></div><div class="stage"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Of every 100 people filing returns, 55 owed tax in 2019-20 and about 33 in 2024-25, while the average bill per payer rose from ₹1.4 lakh to ₹4.4 lakh."></svg></div><div class="lg"><span><i style="background:var(--g)"></i>Files a return, owes nothing</span><span><i style="background:var(--a)"></i>Owes tax</span><span><i style="background:var(--gold)"></i>The bill each payer carries</span></div>`;
  const svg=root.querySelector('svg'),C=10,rw=small?39:52,cw=small?41:42;
  const zN=small?[10,34]:[14,44],zP=small?[10,34+8*39+44]:[W-14-C*cw,44];
  const box=(z,r)=>E('rect',{x:z[0]-8,y:z[1]-6,width:C*cw+16,height:r*rw+12,rx:12,fill:'var(--paper)',stroke:'var(--l)'},svg);box(zN,8);box(zP,small?6:8);
  const lab=(z)=>E('text',{class:'tx',x:z[0],y:z[1]-14,style:'font-size:17px'},svg),lN=lab(zN),lP=lab(zP);
  const pp=[];for(let i=0;i<100;i++){const g=E('g',{},svg),k=E('g',{},g);const h=E('circle',{cy:-13,r:5.4},k),b=E('path',{d:'M-7 12v-10a7 7 0 0 1 14 0v10z'},k),s=E('g',{},g),sc=E('path',{d:'M-3 -9h6l-1.500 3a8 8 0 1 1 -3 0z',fill:'var(--gold)',stroke:'var(--gold2)','stroke-width':1},s);pp.push({g,k,s,f:[h,b]})}
  const slot=(i,pay)=>{const n=pay?i:99-i,z=pay?zP:zN;return[z[0]+cw/2+(n%C)*cw,z[1]+rw/2+Math.floor(n/C)*rw+2]};
  const [b1,b2,b3]=root.querySelectorAll('.n b'),yr=root.querySelector('.yr');
  rig(root,N,t=>X[Math.round(t)][0],()=>2600,t=>{const a=Math.min(N-1,Math.floor(t)),f=t-a,A=X[a],B=X[a+1],y=X[Math.round(t)];yr.textContent=y[0];const bill=lerp(A[2],B[2],f),kk=Math.sqrt(bill/4.4)*1.2;let np=0;
    for(let i=0;i<100;i++){const p0=i<A[1],p1=i<B[1];let q=p0?1:0,mv=0;if(p0!==p1){const lo=Math.min(A[1],B[1]),d=Math.abs(A[1]-B[1]),w=((p0?(A[1]-1-i):(i-lo))/d)*.55;const e=cl((f-w)/.42,0,1);mv=e>0&&e<1;q=p0?1-ease(e):ease(e)}if(q>.5)np++;
      const s0=slot(i,false),s1=slot(i,true),X0=lerp(s0[0],s1[0],q),Y0=lerp(s0[1],s1[1],q)-(mv?Math.abs(Math.sin(f*40+i))*5:0),o=pp[i],pay=q>.5;o.g.setAttribute('transform',`translate(${X0.toFixed(1)} ${Y0.toFixed(1)})`);o.f.forEach(e=>e.setAttribute('fill',pay?'var(--a)':'var(--g)'));o.s.setAttribute('transform',`translate(${small?11:12} 4) scale(${pay?kk.toFixed(2):0})`)}
    b1.textContent=np+' of 100';b2.textContent='₹'+bill.toFixed(1)+' lakh';b3.textContent='₹'+lerp(A[3],B[3],f).toFixed(2)+' lakh crore';lN.textContent=`Owe nothing: ${100-np}`;lP.textContent=`Owe tax: ${np}`});
},
/* 5. protests: people walk up with a banner, meet the barricade and end up on the detained side */
protest(root){
  const X=D.protest,N=X.length,U=10,small=root.clientWidth<600,W=small?430:940,H=small?818:496,num=v=>v.toLocaleString('en-IN');
  root.innerHTML=`<div class="top"><div class="yr w"></div><div class="n"><b></b><span>held so far, lowest counts</span></div><div class="n"><b></b><span>highest counts</span></div></div><div class="stage"><canvas role="img" aria-label="People walking to a barricade and being held. Across six protests since October 2026, between ${num(X.reduce((a,x)=>a+x[3],0))} and ${num(X.reduce((a,x)=>a+x[4],0))} people were detained or arrested."></canvas></div><div class="lg"><span><i style="background:var(--a)"></i>Held at this protest</span><span><i style="background:var(--dk)"></i>Held earlier</span><span><i style="border:1.5px solid var(--g)"></i>Only in the highest count</span><span>One figure is 10 people.</span></div><div class="card" aria-live="polite"></div>`;
  const cv=root.querySelector('canvas'),x=cv.getContext('2d'),dpr=Math.max(2,window.devicePixelRatio||1);cv.width=W*dpr;cv.height=H*dpr;
  const pen=small?[14,268,402]:[392,40,534],cw=small?13.4:14.05,rh=small?20:20.5,C=Math.floor(pen[2]/cw),st=small?[14,70,402,130]:[16,86,300,330];
  const rnd=i=>{const s=Math.sin(i*127.1+11.7)*43758.5453;return s-Math.floor(s)};
  const F=[];X.forEach((e,j)=>{const lo=Math.max(1,Math.round(e[3]/U)),hi=Math.max(lo,Math.round(e[4]/U));for(let k=0;k<hi;k++)F.push({j,k,n:hi,low:k<lo})});
  F.forEach((f,i)=>{f.sx=pen[0]+cw/2+(i%C)*cw;f.sy=pen[1]+12+Math.floor(i/C)*rh;f.cx=st[0]+10+rnd(i)*(st[2]-20);f.cy=st[1]+16+rnd(i+999)*(st[3]-30);f.o=rnd(i+555)});
  const [b1,b2]=root.querySelectorAll('.n b'),yr=root.querySelector('.yr'),card=root.querySelector('.card');let shown=-1;
  rig(root,N,t=>{const e=X[cl(Math.ceil(t-1e-6)-1,0,N-1)];return e[0]+', '+e[1]},t=>X[Math.min(N-1,Math.floor(t))][4]>2000?7000:3400,t=>{
    const c=getComputedStyle(root),v=n=>c.getPropertyValue(n).trim(),j=cl(Math.ceil(t-1e-6)-1,0,N-1),f=t<=0?0:t-j,A=v('--a'),DK=v('--dk'),G=v('--g');let lo=0,hi=0;
    x.setTransform(dpr,0,0,dpr,0,0);x.clearRect(0,0,W,H);x.lineCap='round';
    x.fillStyle=v('--paper');x.strokeStyle=v('--l');x.lineWidth=1;x.beginPath();x.rect(pen[0]-8,pen[1]-8,pen[2]+14,Math.ceil(F.length/C)*rh+18);x.fill();x.stroke();
    x.font="600 16px 'Source Sans 3',system-ui,sans-serif";x.fillStyle=v('--m');x.textAlign='left';x.fillText('Held by police',pen[0]-6,pen[1]-17);
    /* barricade */
    const seg=small?6:7;for(let i=0;i<seg;i++){const bx=small?14+i*68:326,by=small?214:52+i*58;x.save();x.beginPath();x.rect(bx,by,small?60:28,small?15:50);x.clip();x.fillStyle='#f2c230';x.fillRect(bx,by,70,60);x.strokeStyle='#1c1917';x.lineWidth=6;for(let k=-3;k<9;k++){x.beginPath();x.moveTo(bx+k*15-20,by+60);x.lineTo(bx+k*15+42,by-4);x.stroke()}x.restore();}
    const fig=(X0,Y0,col,line)=>{if(line){x.strokeStyle=col;x.lineWidth=1.1;x.beginPath();x.arc(X0,Y0-6.4,2.5,0,7);x.stroke();x.beginPath();x.rect(X0-3,Y0-2.4,6,8.6);x.stroke()}else{x.fillStyle=col;x.beginPath();x.arc(X0,Y0-6.4,2.9,0,7);x.fill();x.beginPath();x.moveTo(X0-3.6,Y0+6.5);x.lineTo(X0-3.6,Y0-.5);x.quadraticCurveTo(X0-3.6,Y0-3,X0,Y0-3);x.quadraticCurveTo(X0+3.6,Y0-3,X0+3.6,Y0-.5);x.lineTo(X0+3.6,Y0+6.5);x.fill()}};
    F.forEach(p=>{if(p.j>j||t<=0)return;const now=p.j===j;if(!now){if(p.low)lo+=0;fig(p.sx,p.sy,p.low?DK:G,!p.low);return}
      const a=cl((f-p.o*.12)/.18,0,1),go=.38+.4*(p.k/p.n),b=cl((f-go)/.14,0,1);if(a<=0)return;let X0,Y0;
      if(b<=0){X0=small?p.cx:lerp(-20,p.cx,ease(a));Y0=(small?lerp(-10,p.cy,ease(a)):p.cy)-(a<1?Math.abs(Math.sin(f*70+p.k))*2:Math.abs(Math.sin(f*26+p.o*9))*1.6)}else{const q=ease(b);X0=lerp(p.cx,p.sx,q);Y0=lerp(p.cy,p.sy,q)}
      fig(X0,Y0,p.low?A:(b>=1?G:A),!p.low&&b>=1);
      if(b<=0&&p.k%6===0){x.strokeStyle=v('--m');x.lineWidth=1.2;x.beginPath();x.moveTo(X0+4,Y0+1);x.lineTo(X0+4,Y0-14);x.stroke();x.fillStyle=v('--c');x.fillRect(X0-3,Y0-23,14,9);x.strokeRect(X0-3,Y0-23,14,9)}});
    /* banner */
    if(t>0){const o=cl(f/.12,0,1)*(1-cl((f-.86)/.12,0,1)*.65),bw=small?402:300,bx=small?14:16,by=small?14:34;x.globalAlpha=o;x.fillStyle=A;x.beginPath();x.moveTo(bx,by);for(let i=0;i<=20;i++)x.lineTo(bx+bw*i/20,by+Math.sin(i*.7+f*18)*2.4);for(let i=20;i>=0;i--)x.lineTo(bx+bw*i/20,by+36+Math.sin(i*.7+f*18)*2.4);x.closePath();x.fill();x.fillStyle=document.documentElement.dataset.theme==='dark'?'#1c1917':'#fff';x.font="800 19px 'Source Sans 3',system-ui,sans-serif";x.textAlign='center';x.fillText(X[j][2],bx+bw/2,by+25);x.globalAlpha=1}
    const fr=t<=0?0:cl((f-.45)/.45,0,1);for(let i=0;i<j;i++){lo+=X[i][3];hi+=X[i][4]}lo+=X[j][3]*fr;hi+=X[j][4]*fr;
    yr.textContent=X[j][0];b1.textContent=num(Math.round(lo));b2.textContent=num(Math.round(hi));
    if(shown!==j){shown=j;const e=X[j];card.innerHTML=`<h3>${e[0]}: ${e[1]}</h3><p><b>${e[3]===e[4]?num(e[3]):num(e[3])+' to '+num(e[4])} held.</b> ${e[5]}</p><p style="font-size:14px">${e[6].map(s=>`<a href="${s[1]}" target="_blank" rel="noopener">${s[0]}</a>`).join(' · ')}</p>`}
  });
}};
window.iwViz=function(scope){(scope||document).querySelectorAll('.iwv[data-viz]:not([data-on])').forEach(r=>{if(!r.offsetParent)return;r.dataset.on=1;V[r.dataset.viz](r)})};
window.iwViz();
})();
