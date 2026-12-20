/* 一頁式工具 os.js v1 2026-12-20
   OS.pager(el)  內容放不下就變成左右翻的頁（多欄排版），自動加 ‹ 1/3 › 列
   OS.fit(el)    清單放不下就藏掉最後幾項（不捲）
   OS.zoom(el)   工作區右上角放大鈕（全螢幕）
   按鈕：每次開頁隨機 ButtonCode 010 烈焰爆發／011 嘉年華煙火，角落小款號連到 button-code.github.io */
(function(){
const N=Math.random()<.5?10:11,CODE='0'+N;
const css=`
@property --r{syntax:'<angle>';initial-value:0deg;inherits:false}
@keyframes bx-rot{to{--r:360deg}}
.bx{position:relative;isolation:isolate;display:inline-flex;height:40px;min-width:40px;white-space:nowrap;border-radius:12px;font:700 13px "Noto Sans TC",Inter,sans-serif;border:0;padding:0;cursor:pointer;color:var(--d);background:none;--a:#c9962c;--b:#17283d;--d:#fff3c9;--e:#f2cc6b;flex:none}
.bx:focus-visible{outline:2px solid #5fe1ff;outline-offset:6px}
.bx[disabled]{opacity:.35;cursor:default;animation:none!important}
.bx[disabled]::before,.bx[disabled]::after{display:none}
.bx>span{position:relative;display:flex;width:100%;height:100%;align-items:center;justify-content:center;gap:6px;overflow:hidden;border-radius:12px;padding:0 10px;background:linear-gradient(90deg,var(--b),color-mix(in srgb,var(--b) 72%,white),var(--b))}
.bx svg{width:20px;height:20px;flex:none}
.bx.sm{height:32px;min-width:32px;border-radius:10px}.bx.sm>span{border-radius:10px;padding:0 6px}.bx.sm svg{width:17px;height:17px}
.bx10{animation:bx-punch 2s ease-in-out infinite}
.bx10::before,.bx10::after{content:"";position:absolute;inset:-3px;z-index:-1;border-radius:14px;background:conic-gradient(from var(--r),var(--a),var(--e),var(--a),var(--d),var(--a),var(--e),var(--a));animation:bx-rot 1.4s linear infinite}
.bx10::after{inset:-8px;filter:blur(12px);animation:bx-rot 1.2s linear infinite,bx-flare .9s ease-in-out infinite alternate}
.bx10>span{animation:bx-wave 1.3s ease-out infinite}
@keyframes bx-punch{0%,62%,100%{transform:none}68%{transform:scale(1.08) rotate(-4deg)}74%{transform:scale(1.08) rotate(4deg)}80%{transform:scale(1.04) rotate(-2deg)}}
@keyframes bx-flare{to{opacity:.45;transform:scale(1.1,1.18)}}
@keyframes bx-wave{from{box-shadow:0 0 0 0 var(--e)}to{box-shadow:0 0 0 14px transparent}}
.bx11{animation:bx-party 1.6s ease-in-out infinite}
.bx11::before{content:"";position:absolute;inset:-4px;z-index:-1;border-radius:15px;background:repeating-conic-gradient(from var(--r),#fff 0 10deg,var(--a) 10deg 20deg);animation:bx-rot 4s linear infinite}
.bx11::after{content:"";position:absolute;inset:-16px;z-index:-2;border-radius:50%;background:radial-gradient(circle,var(--a) 2.5px,transparent 3.5px) 0 0/19px 17px,radial-gradient(circle,var(--b) 2.5px,transparent 3.5px) 7px 9px/23px 21px;animation:bx-boom 1.6s ease-out infinite}
@keyframes bx-party{0%,100%{transform:none}20%{transform:translateY(-4px) rotate(-6deg) scale(1.06)}40%{transform:scale(1.08,.9)}60%{transform:translateY(-2px) rotate(6deg) scale(1.04)}80%{transform:scale(.97,1.03)}}
@keyframes bx-boom{from{transform:scale(.4);opacity:1}to{transform:scale(1.3);opacity:0}}
.bxw{position:relative;display:inline-flex}
.bxw[hidden]{display:none!important}
.bcode{position:absolute;right:-6px;bottom:-7px;z-index:3;padding:0 4px;border-radius:5px;background:#000c;color:#e8c46a;font:700 9.5px/1.5 Inter,sans-serif;text-decoration:none;opacity:.85}
.bcode:hover{opacity:1}
.os-pg{display:block!important;overflow-x:auto!important;overflow-y:hidden!important;column-fill:auto;scrollbar-width:none;overscroll-behavior-x:contain}
.os-pg::-webkit-scrollbar{display:none}
.os-pg>*{break-inside:avoid}
.os-nav{display:flex;align-items:center;justify-content:center;gap:10px;padding:4px 0 9px;flex:none}
.os-nav[hidden]{display:none}
.os-dots{display:flex;gap:6px;align-items:center}
.os-dots button{width:9px;height:9px;border-radius:50%;border:0;padding:0;background:rgba(255,255,255,.28);cursor:pointer}
.os-dots button.on{background:#e8c46a;width:22px;border-radius:6px}
.os-dots span{font:700 12px Inter,sans-serif;color:inherit;opacity:.8;margin-left:4px}
.os-sl{display:flex!important;overflow-x:auto!important;overflow-y:hidden!important;scroll-snap-type:x mandatory;scrollbar-width:none;overscroll-behavior-x:contain}
.os-sl::-webkit-scrollbar{display:none}
.os-sl>*{flex:0 0 100%!important;width:100%;scroll-snap-align:start;min-height:0;height:100%}
.os-pibox{display:flex!important;flex-direction:column!important;overflow:hidden!important}.os-pi{flex:1;min-height:0}
.os-zbox{position:relative}
.os-zb{position:absolute;top:8px;right:10px;z-index:30}
.os-full{position:fixed!important;inset:0!important;z-index:9000!important;width:auto!important;height:auto!important;max-height:none!important;margin:0!important;border-radius:0!important;background:var(--os-bg,#0b0f14)!important;padding:max(12px,env(safe-area-inset-top)) 12px 12px!important}
@media (prefers-reduced-motion:reduce){.bx,.bx *,.bx::before,.bx::after{animation:none!important}}
`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
const IC={FS:'M13 11l7-7M14 4h6v6M11 13l-7 7M4 14v6h6',SH:'M20 4l-7 7M13 5v6h6M4 20l7-7M5 13h6v6',NX:'M4 12h16M14 6l6 6-6 6',PV:'M20 12H4M10 6l-6 6 6 6'};
function btn(kind,label,opt={}){
  const w=document.createElement('span');w.className='bxw';
  const b=document.createElement('button');b.type='button';b.className='bx bx'+N+(opt.sm?' sm':'');b.setAttribute('aria-label',label);
  b.innerHTML=`<span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${IC[kind]}"/></svg>${opt.text?`<span>${opt.text}</span>`:''}</span>`;
  w.appendChild(b);
  if(opt.badge!==false){const a=document.createElement('a');a.className='bcode';a.href='https://button-code.github.io/';a.target='_blank';a.rel='noopener';a.title='ButtonCode '+kind+CODE;a.textContent=CODE;a.addEventListener('click',e=>e.stopPropagation());w.appendChild(a)}
  w.btn=b;return w;
}
function pager(el,o={}){
  if(el._os)return el._os.update;
  const gap=o.gap??20;
  el.classList.add('os-pg');el.style.columnGap=gap+'px';
  const nav=document.createElement('div');nav.className='os-nav';nav.hidden=true;
  const pv=btn('PV','上一頁',{sm:1,badge:false}),nx=btn('NX','下一頁',{sm:1}),dots=document.createElement('div');dots.className='os-dots';
  nav.append(pv,dots,nx);(o.navParent||el.parentNode).insertBefore(nav,o.navParent?null:el.nextSibling);
  let n=1,i=0,cw=0,busy=0;
  const go=k=>{i=Math.max(0,Math.min(n-1,k));el.scrollTo({left:i*(cw+gap),behavior:'smooth'});mark()};
  const mark=()=>{[...dots.querySelectorAll('button')].forEach((d,j)=>d.classList.toggle('on',j===i));const s=dots.querySelector('span');if(s)s.textContent=(i+1)+'/'+n;pv.btn.disabled=i===0;nx.btn.disabled=i===n-1};
  function update(){
    if(busy)return;if(!el.offsetParent&&getComputedStyle(el).position!='fixed'){nav.hidden=true;return}busy=1;
    const cs=getComputedStyle(el);cw=el.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
    el.style.columnWidth=Math.max(120,Math.floor(cw))+'px';
    requestAnimationFrame(()=>{
      const sw=el.scrollWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
      n=Math.max(1,Math.round((sw+gap)/(cw+gap)));
      if(n>1&&el.scrollWidth<=el.clientWidth+2)n=1;
      nav.hidden=n<2;
      dots.innerHTML=n>1&&n<=8?Array.from({length:n},(_,j)=>`<button type="button" aria-label="第 ${j+1} 頁"></button>`).join(''):'';
      if(n>8)dots.innerHTML='<span></span>';else if(n>1)dots.insertAdjacentHTML('beforeend','<span></span>');
      dots.querySelectorAll('button').forEach((d,j)=>d.onclick=()=>go(j));
      if(i>n-1)i=n-1;el.scrollLeft=i*(cw+gap);mark();busy=0;
    });
  }
  pv.btn.onclick=()=>go(i-1);nx.btn.onclick=()=>go(i+1);
  let t;el.addEventListener('scroll',()=>{clearTimeout(t);t=setTimeout(()=>{const k=Math.round(el.scrollLeft/(cw+gap));if(k!==i){i=k;mark()}if(Math.abs(el.scrollLeft-i*(cw+gap))>2)go(i)},120)},{passive:true});
  el.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){go(i+1)}if(e.key==='ArrowLeft'){go(i-1)}});
  const ro=new ResizeObserver(()=>update());ro.observe(el);
  const mo=new MutationObserver(()=>{i=0;update()});mo.observe(el,{childList:true,subtree:true,characterData:true});
  const show=c=>{const pl=parseFloat(getComputedStyle(el).paddingLeft);go(Math.floor((c.getBoundingClientRect().left-el.getBoundingClientRect().left+el.scrollLeft-pl+2)/(cw+gap)))};
  el._os={update,go,nav,show};update();return update;
}
function pagerIn(box,o={}){
  if(box._pi)return;box._pi=1;const inner=document.createElement('div');inner.className='os-pi';
  while(box.firstChild)inner.appendChild(box.firstChild);box.appendChild(inner);box.classList.add('os-pibox');
  return pager(inner,{gap:o.gap??18,navParent:box});
}
function fit(el){
  const run=()=>{if(el._fitBusy)return;el._fitBusy=1;const kids=[...el.children];kids.forEach(k=>k.style.removeProperty('display'));
    for(let j=kids.length-1;j>0&&el.scrollHeight>el.clientHeight+1;j--)kids[j].style.display='none';
    requestAnimationFrame(()=>el._fitBusy=0)};
  new ResizeObserver(run).observe(el);new MutationObserver(m=>{if(!el._fitBusy)run()}).observe(el,{childList:true});run();
}
function zoom(el,o={}){
  el.classList.add('os-zbox');
  const fs=btn('FS','放大',{sm:1}),sh=btn('SH','縮小',{sm:1,text:'縮小'});
  fs.classList.add('os-zb');sh.classList.add('os-zb');sh.hidden=true;el.append(fs,sh);
  const set=on=>{el.classList.toggle('os-full',on);fs.hidden=on;sh.hidden=!on;document.documentElement.classList.toggle('os-zoomed',on);
    if(on){try{document.documentElement.requestFullscreen?.().catch(()=>{})}catch(e){}}else if(document.fullscreenElement){try{document.exitFullscreen().catch(()=>{})}catch(e){}}
    dispatchEvent(new Event('resize'));o.onChange&&o.onChange(on)};
  fs.btn.onclick=()=>set(true);sh.btn.onclick=()=>set(false);
  addEventListener('keydown',e=>{if(e.key==='Escape'&&el.classList.contains('os-full'))set(false)});
  document.addEventListener('fullscreenchange',()=>{if(!document.fullscreenElement&&el.classList.contains('os-full'))set(false)});
}
function slides(el,o={}){
  if(el._os)return;el.classList.add('os-sl');
  const nav=document.createElement('div');nav.className='os-nav';
  const pv=btn('PV','上一頁',{sm:1,badge:false}),nx=btn('NX','下一頁',{sm:1}),dots=document.createElement('div');dots.className='os-dots';
  const kids=[...el.children],labels=o.labels||[];
  dots.innerHTML=kids.map((_,j)=>`<button type="button" aria-label="${labels[j]||('第 '+(j+1)+' 頁')}"></button>`).join('')+'<span></span>';
  nav.append(pv,dots,nx);(o.navParent||el.parentNode).insertBefore(nav,o.navParent?null:el.nextSibling);
  let i=0;const n=kids.length;
  const mark=()=>{dots.querySelectorAll('button').forEach((d,j)=>d.classList.toggle('on',j===i));dots.querySelector('span').textContent=labels[i]||((i+1)+'/'+n);pv.btn.disabled=i===0;nx.btn.disabled=i===n-1};
  const go=k=>{i=Math.max(0,Math.min(n-1,k));el.scrollTo({left:i*el.clientWidth,behavior:'smooth'});mark()};
  dots.querySelectorAll('button').forEach((d,j)=>d.onclick=()=>go(j));pv.btn.onclick=()=>go(i-1);nx.btn.onclick=()=>go(i+1);
  el.addEventListener('scroll',()=>{const k=Math.round(el.scrollLeft/el.clientWidth);if(k!==i){i=k;mark()}},{passive:true});
  new ResizeObserver(()=>{el.scrollLeft=i*el.clientWidth}).observe(el);
  el._os={go,nav,show:c=>go(kids.findIndex(k=>k.contains(c)))};mark();
}
window.OS={slides,pager,pagerIn,fit,zoom,btn,code:CODE};
})();
