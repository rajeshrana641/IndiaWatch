/* Built by tools/build_pages.py from tools/houses_data.py. Edit those, not assets/houses.js. */
(function(){
const D=__DATA__,root=document.getElementById('hs-viz');if(!root||root.dataset.on)return;root.dataset.on=1;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const css=`#hs-viz{--a:#95483f;--m:#5c5348;--l:#ddd5c9;--c:#fff;--k:#1c1917;font:16px/1.5 'Source Sans 3',system-ui,sans-serif;color:var(--k)}[data-theme="dark"] #hs-viz{--a:#d98a7f;--m:#b5ada6;--l:#4a4440;--c:#26211e;--k:#e7e5e4}
#hs-viz .hb{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 14px}#hs-viz .hb button{min-height:44px;padding:8px 18px;border:2px solid var(--a);border-radius:10px;background:none;color:var(--a);font:700 16px 'Source Sans 3',system-ui,sans-serif;cursor:pointer}#hs-viz .hb button[aria-pressed=true]{background:#95483f;border-color:#95483f;color:#fff}#hs-viz button:focus-visible{outline:3px solid #2a6fb0;outline-offset:2px}
#hs-viz h3{font:700 20px/1.3 Lora,Georgia,serif;margin:0 0 2px}#hs-viz .ho{color:var(--m);margin:0 0 10px}
#hs-viz .hr{border-top:1px solid var(--l);padding:10px 0}#hs-viz .ht{display:flex;justify-content:space-between;gap:12px;font-size:17px}#hs-viz .ht b:last-child{white-space:nowrap;font-variant-numeric:tabular-nums}#hs-viz .hd{color:var(--m);font-size:15px;margin:0 0 4px}
#hs-viz .hi{display:flex;flex-wrap:wrap;gap:3px;color:var(--a)}#hs-viz .hi svg{width:18px;height:18px;flex:none}#hs-viz .big .hi svg{width:34px;height:34px}@media(max-width:600px){#hs-viz .hb{gap:6px}#hs-viz .hb button{padding:8px 11px;font-size:15px}#hs-viz .hi svg{width:15px;height:15px}#hs-viz .big .hi svg{width:30px;height:30px}}
#hs-viz .go .hi svg{animation:hsin .45s both cubic-bezier(.2,1.4,.4,1)}@keyframes hsin{from{opacity:0;transform:translateY(-26px) scale(.3)}to{opacity:1;transform:none}}
#hs-viz .hn{margin:12px 0 4px;max-width:72ch}#hs-viz .hs{font-size:15px;margin:0}#hs-viz a{color:var(--a)}@media(prefers-reduced-motion:reduce){#hs-viz .hi svg{animation:none!important}}`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
const I={w:'<circle cx="12" cy="17" r="2.6"/><path d="M6.500 11.500a8 8 0 0 1 11 0M3 7.500a13 13 0 0 1 18 0" fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round"/>',
p:'<path d="M21.500 15.500v-2l-8-5V4a1.500 1.500 0 0 0-3 0v4.500l-8 5v2l8-2.500V18l-2 1.500V21l3.500-1 3.500 1v-1.500L13.500 18v-5z"/>',
c:'<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4" stroke="currentColor" stroke-width="2"/>'};
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const fm=(l,v)=>l.per===1?v+(v===1?' airport':' airports'):'₹'+v.toLocaleString('en-IN')+' crore';
const box=document.createElement('div'),bar=document.createElement('div');bar.className='hb';bar.setAttribute('role','group');bar.setAttribute('aria-label','Choose a list');root.textContent='';root.append(bar,box);box.setAttribute('aria-live','polite');
let seen=false,cur=0;
function show(i){cur=i;const l=D[i];[...bar.children].forEach((b,n)=>b.setAttribute('aria-pressed',n===i));let n=0;const tot=l.rows.reduce((s,r)=>s+Math.ceil(r[1]/l.per),0),gap=Math.min(90,2200/tot);
 box.className=(l.per===1?'big ':'')+(seen&&!calm?'go':'');
 box.innerHTML=`<h3>${esc(l.h)}</h3><p class="ho">${esc(l.one)}</p>`+l.rows.map(r=>{const q=r[1]/l.per,f=Math.floor(q),p=q-f;let s='';const ic=(w)=>`<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" style="animation-delay:${Math.round(n++*gap)}ms${w<1?`;clip-path:inset(0 ${Math.round((1-Math.max(w,.15))*100)}% 0 0)`:''}">${I[l.icon]}</svg>`;for(let k=0;k<f;k++)s+=ic(1);if(p>=.15||!f)s+=ic(Math.max(p,.4));
 return `<div class="hr"><div class="ht"><b>${esc(r[0])}</b><b>${fm(l,r[1])}</b></div><p class="hd">${esc(r[2])}</p><div class="hi" aria-hidden="true">${s}</div></div>`}).join('')+`<p class="hn">${esc(l.note)}</p><p class="hs">Sources: ${l.src.map(s=>`<a href="${s[1]}" target="_blank" rel="noopener">${esc(s[0])}</a>`).join(' · ')}</p>`}
D.forEach((l,i)=>{const b=document.createElement('button');b.type='button';b.textContent=l.b;b.onclick=()=>{seen=true;show(i)};bar.appendChild(b)});
show(0);
if(!calm&&'IntersectionObserver'in window){const io=new IntersectionObserver(e=>{if(e[0].isIntersecting){io.disconnect();seen=true;show(cur)}},{threshold:.1});io.observe(root)}
})();
