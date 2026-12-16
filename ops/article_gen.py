from urllib.parse import quote
import json,re,subprocess,math,html
ROOT='/home/claude/fm/'
H=json.loads(re.sub(r'^window\.HOME=','',open(ROOT+'home-data.js',encoding='utf8').read()).strip().rstrip(';'))
d,p=2,2
n=H['cnt'][p][d];top=H['top'][p][d]
URL='https://fix-map.github.io/q/lingya-tiaodian.html'
LINE='https://line.me/R/ti/p/@408igrzd'
APP=f'../app.html#free-find?d={d}&p={p}'
TITLE='苓雅跳電找誰？196 家登記水電怎麼挑、先做哪幾步'
DESC='苓雅區登記以水電為主業的業者有 196 家，開業滿 10 年的有 69 家。有焦味先離開打 119，沒有就拔掉剛剛在用的電器，再照年資、會不會查線路挑 2 到 3 家問。附名單與 LINE 報修。'
assert n==196
ANS='苓雅區登記以水電為主業的業者有 196 家，其中開業滿 10 年的有 69 家。聞到焦味、看到火花，先離開並打 119。沒有危險，就拔掉剛剛在用的電器，再從名單挑 2 到 3 家，問清楚「會不會查跳電原因、檢查費怎麼算、會不會先報價」。'
STEPS=[('有焦味、火花就離開','聞到燒焦味、看到火花或冒煙，不要去碰插座和電箱，帶家人離開，打 119。這一步最優先。'),
('拔掉剛剛在用的電器','想一想跳電前開了什麼：電磁爐、電暖器、吹風機、冷氣最常見。插頭是乾的、沒有發燙，就先拔掉。'),
('開關只推回去一次','手是乾的、地上沒有水、也沒有焦味，才把跳掉的開關推回去一次。馬上又跳，就讓它關著，不要一直推，也不要自己拆電箱。'),
('看鄰居有沒有電','整棟或整條街都沒電，多半是停電，打台電客服 1911 問。只有你家沒電，再找水電師傅。'),
('拍照、記下來','拍下電箱裡是哪一個開關跳掉，記下幾點跳的、當時開了什麼電器。師傅看了比較好判斷。租屋的話，房東和房客各留一份，之後才說得清。')]
PICK=[('看年資','名單上有寫開業幾年。196 家裡，開業滿 5 年的有 97 家，滿 10 年的有 69 家，滿 20 年的有 35 家。年資不等於手藝，但比較容易問到做過的案子。'),
('問會不會查線路','這 196 家都登記以水電為主業，但有的做大工程、有的做家裡的小修理。先問：「家裡跳電，會到場查原因嗎？」'),
('冷氣一開就跳，多問一句','196 家裡有 36 家同時登記冷凍空調。如果每次都是開冷氣才跳電，可以先問這種兩邊都做的店。'),
('問有沒有證照','動到電箱和線路的工作，可以請師傅說明有沒有電器承裝業登記，或室內配線的技術士證。名單看不出這一項，要直接問。')]
FAQ=[('打電話要先說什麼？','說三件事：哪一個開關跳掉、跳之前開了什麼電器、推回去會不會馬上又跳。再把電箱的照片傳過去。'),
('查跳電要多少錢？','每一間的狀況差很多，這裡沒有統一價格。請師傅先說清楚：到場檢查收不收費、檢查費能不能折抵、要換零件會不會先報價。'),
('租屋跳電，誰要處理？','先通知房東或代管，把照片和發生的時間傳過去。誰付錢要看租約和跳電的原因，先講好再請師傅來。'),
('這份名單可靠嗎？','名單來自財政部的稅籍登記，代表有登記營業，不代表品質保證。實際有沒有修跳電，請直接問師傅。')]
NEAR=[('前金區',-1,-1),('三民區',0,-1),('新興區',-1,0),('鹽埕區',-1,1),('鳳山區',1,0),('前鎮區',0,1)]
E=html.escape
SRC='資料來源：'+H['src']+'。依登記的行業別統計，實際服務請直接問師傅。'
# JSON-LD
ld={"@context":"https://schema.org","@graph":[
{"@type":"Article","headline":"苓雅跳電找誰？","description":DESC,"articleBody":ANS,"inLanguage":"zh-Hant-TW","datePublished":"2026-12-16","dateModified":"2026-12-16","mainEntityOfPage":URL,"author":{"@type":"Organization","name":"修繕師傅地圖","url":"https://fix-map.github.io/"},"publisher":{"@type":"Organization","name":"修繕師傅地圖","url":"https://fix-map.github.io/"}},
{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},
{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"首頁","item":"https://fix-map.github.io/"},{"@type":"ListItem","position":2,"name":"文章","item":"https://fix-map.github.io/q/"},{"@type":"ListItem","position":3,"name":"苓雅跳電找誰？","item":URL}]}]}
def hexp(cx,cy,r): return 'M'+'L'.join(f'{cx+r*math.cos(math.radians(60*i-30)):.1f},{cy+r*math.sin(math.radians(60*i-30)):.1f}' for i in range(6))+'Z'
R=74;W=math.sqrt(3)*R;cx0,cy0=215,190
pos={(0,-1):(W/2,-1.5*R),(-1,-1):(-W/2,-1.5*R),(-1,0):(-W,0),(-1,1):(-W/2,1.5*R),(1,0):(W,0),(0,1):(W/2,1.5*R)}
svg=''
for nm,a,b in NEAR:
    i=H['dists'].index(nm);dx,dy=pos[(a,b)];x,y=cx0+dx,cy0+dy
    svg+=f'<a href="../app.html#free-find?d={i}&amp;p={p}" aria-label="{nm} {H["cnt"][p][i]} 家"><path class="h" d="{hexp(x,y,R*.95)}"/><text x="{x:.1f}" y="{y-4:.1f}" class="hn">{nm[:-1]}</text><text x="{x:.1f}" y="{y+24:.1f}" class="hc">{H["cnt"][p][i]}</text></a>'
svg+=f'<path class="h me" d="{hexp(cx0,cy0,R*.95)}"/><text x="{cx0}" y="{cy0-22}" class="hn d">苓雅</text><text x="{cx0}" y="{cy0+18}" class="hc big">{n}</text><text x="{cx0}" y="{cy0+42}" class="hu">家</text>'
def picker(kind,items,num=True):
    b=''.join(f'<button class="{"on" if i==0 else ""}" data-i="{i}" aria-label="{E(t)}"><i>{i+1}</i><span>{E(t)}</span></button>' for i,(t,_) in enumerate(items))
    c=''.join(f'<article class="{"on" if i==0 else ""}"><h3>{E(t)}</h3><p>{E(x)}</p></article>' for i,(t,x) in enumerate(items))
    return f'<div class="pk"><nav class="pl" aria-label="{kind}">{b}</nav><div class="pr">{c}</div></div>'
names=''.join(f'<li><b>{E(t[1])}</b>{'<small>Google 好評</small>' if t[4] else ''}<span>{E(t[2])}</span><em>{t[3]} 年</em><a href="https://www.google.com/search?q={quote(t[1]+' 苓雅區 電話')}" target="_blank" rel="noopener" aria-label="查 {E(t[1])} 的電話">查電話</a></li>' for t in top)
ST=['答案','前 5 家','怎麼挑','先自己做','常問']
IC=['<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>','<path d="M4 6h16M4 12h16M4 18h10"/>','<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>','<path d="M12 3v9M7.5 6.5a8 8 0 1 0 9 0"/>','<path d="M4 5h16v11H9l-5 4z"/>']
nav=''.join(f'<a href="#p{i+1}" data-s="{i}" class="{"on" if i==0 else ""}"><svg viewBox="0 0 24 24">{IC[i]}</svg><span>{s}</span></a>' for i,s in enumerate(ST))
CSS='''
:root{--bg:#0d1716;--ink:#eef6f4;--mut:#a9beba;--line:rgba(159,181,177,.22);--water:#5fe1ff;--copper:#e59d6b;--fs:clamp(16px,.55vw + 1.15vh,22px)}
*{box-sizing:border-box;margin:0;padding:0}html,body{height:100%}
body{font-family:"Noto Sans TC","Noto Sans CJK TC",system-ui,sans-serif;background:var(--bg);color:var(--ink);overflow:hidden;-webkit-font-smoothing:antialiased}
body::before{content:"";position:fixed;inset:0;pointer-events:none;background:linear-gradient(rgba(95,225,255,.045) 1px,transparent 1px) 0 0/32px 32px,linear-gradient(90deg,rgba(95,225,255,.045) 1px,transparent 1px) 0 0/32px 32px,radial-gradient(900px 600px at 80% 45%,rgba(95,225,255,.13),transparent 62%),radial-gradient(700px 500px at 0 105%,rgba(217,138,85,.12),transparent 60%)}
a{color:inherit}.wrap{position:relative;height:100dvh;max-width:1500px;margin:auto;display:flex;flex-direction:column;gap:clamp(8px,1.6vh,18px);padding:16px 32px 14px}
.top{display:flex;align-items:center;gap:10px;font-size:14px}.top a{text-decoration:none;border:1px solid var(--line);border-radius:99px;padding:7px 14px;color:var(--mut);white-space:nowrap}.top b{font-weight:900;font-size:16px;white-space:nowrap}.top .sp{flex:1}.top a:hover{color:var(--water);border-color:var(--water)}
.road{position:relative;display:grid;grid-template-columns:repeat(5,1fr);gap:8px}.road::before{content:"";position:absolute;left:10%;right:10%;top:22px;height:4px;border-radius:4px;background:linear-gradient(90deg,var(--water) var(--f,0%),rgba(159,181,177,.22) var(--f,0%))}
.road a{position:relative;display:flex;flex-direction:column;align-items:center;gap:4px;text-decoration:none;color:var(--mut);font-weight:900;font-size:15px}.road svg{width:44px;height:44px;padding:10px;border-radius:14px;background:#142423;border:1px solid var(--line);fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.road a.done svg{border-color:var(--water);color:var(--water)}.road a.on{color:var(--water)}.road a.on svg{background:var(--water);color:#06201f;box-shadow:0 0 26px rgba(95,225,255,.55)}
h1{font-size:clamp(28px,3.4vw,54px);line-height:1.15;font-weight:900}h1 em{font-style:normal;color:var(--water)}
.stage{flex:1;min-height:0;position:relative}.s{display:none;height:100%;min-height:0}.s.on{display:flex;gap:28px}.s h2{font-size:clamp(20px,1.9vw,30px);font-weight:900}
.ans{flex:1.15;display:flex;flex-direction:column;justify-content:center;gap:clamp(12px,2.4vh,26px)}.ans p.a{font-size:clamp(18px,1vw + 1vh,28px);line-height:1.7}
.map{flex:.85;min-width:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}.map svg{width:100%;min-height:0;flex:0 1 auto;max-height:88%}.map p{font-size:14px;color:var(--mut)}
.h{fill:#17383d;stroke:rgba(95,225,255,.35);stroke-width:1.5}.map a:hover .h,.map a:focus-visible .h{stroke:#fff;stroke-width:3}.me{fill:var(--water);stroke:#fff;stroke-width:3;filter:drop-shadow(0 0 18px rgba(95,225,255,.7))}
.map text{text-anchor:middle;fill:#eaf7f5;font-weight:900}.hn{font-size:21px}.hc{font-family:Inter,sans-serif;font-size:19px;opacity:.85}.map text.d,.map text.big,.map text.hu{fill:#06201f;opacity:1}.map text.big{font-size:40px}.hu{font-size:17px}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:10px 22px;border-radius:14px;font:inherit;font-weight:900;font-size:17px;text-decoration:none;border:0;cursor:pointer}.w{background:var(--water);color:#06201f}.g{background:#06C755;color:#04210f}.o{background:none;color:var(--ink);border:1px solid var(--line)}.btn:hover{filter:brightness(1.08)}
.col{flex:1;min-width:0;display:flex;flex-direction:column;gap:clamp(8px,1.6vh,16px)}
.names{list-style:none;flex:1;min-height:0;display:grid;grid-template-rows:repeat(5,minmax(0,1fr));gap:clamp(6px,1vh,10px)}.names li{display:flex;align-items:center;gap:16px;padding:0 22px;border-radius:14px;background:rgba(255,255,255,.045);border:1px solid var(--line);font-size:var(--fs)}.names b{flex:1;min-width:0;font-weight:900}.names span{color:var(--mut)}.names em{font-style:normal;color:var(--copper);font-weight:900;min-width:4em;text-align:right}
.names small{font-size:13px;font-weight:900;color:#06201f;background:#3ddc84;border-radius:6px;padding:1px 7px;white-space:nowrap}.names a{color:var(--water);font-weight:900;text-decoration:none;font-size:15px;white-space:nowrap;min-height:44px;display:flex;align-items:center}.note{font-size:14px;line-height:1.6;color:var(--mut)}
.pk{flex:1;min-height:0;display:grid;grid-template-columns:minmax(240px,.55fr) 1fr;gap:18px}.pl{display:flex;flex-direction:column;gap:8px}.pl button{flex:1;max-height:84px;min-height:44px;display:flex;align-items:center;gap:14px;font:inherit;font-weight:900;font-size:var(--fs);color:var(--ink);text-align:left;background:rgba(255,255,255,.04);border:1px solid var(--line);border-radius:14px;padding:6px 16px;cursor:pointer}.pl i{flex:none;width:32px;height:32px;border-radius:10px;display:grid;place-items:center;background:#1c3335;font:900 16px Inter,sans-serif;color:var(--water)}.pl .on{background:rgba(95,225,255,.16);border-color:var(--water)}.pl .on i{background:var(--water);color:#06201f}
.pr{min-height:0;border:1px solid var(--line);border-radius:20px;background:rgba(16,30,29,.82);padding:clamp(18px,3.4vh,44px) clamp(18px,2.6vw,48px);overflow:auto}.pr article{display:none;height:100%;flex-direction:column;justify-content:center;gap:clamp(10px,2.4vh,24px)}.pr .on{display:flex}.pr h3{font-size:clamp(24px,2.4vw,40px);font-weight:900;color:var(--water)}.pr p{font-size:clamp(18px,.9vw + 1vh,27px);line-height:1.75}
.foot{display:flex;align-items:center;gap:14px;font-size:14px;color:var(--mut)}.foot .sp{flex:1}.foot button{font:inherit;font-weight:900;min-height:44px;padding:0 18px;border-radius:12px;border:1px solid var(--line);background:none;color:var(--ink);cursor:pointer}.foot button:disabled{opacity:.35;cursor:default}
:focus-visible{outline:3px solid var(--water);outline-offset:2px}
@media (max-width:900px){.wrap{padding:10px 14px calc(8px + env(safe-area-inset-bottom));gap:9px}.top{gap:6px}.top a{padding:8px 11px;font-size:13px}.top b{font-size:15px}
.road{gap:2px}.road::before{top:19px}.road a{font-size:13px}.road svg{width:40px;height:40px;padding:9px}h1{font-size:25px}.s h2{font-size:18px}
.s.on{flex-direction:column;gap:10px}.ans{flex:none;gap:12px}.ans p.a{font-size:17px;line-height:1.65}.btns{gap:8px}.btn{flex:1;min-width:0;white-space:nowrap;padding:8px;font-size:16px}.btns .o{display:none}.map{flex:1;min-height:0;width:100%}.map svg{height:100%;max-height:none}.map p{display:none}
.names li{padding:0 12px;gap:10px;font-size:15px}.names li{flex-wrap:wrap;align-content:center;gap:0 10px;padding:2px 12px}.names li{position:relative;padding-right:78px}.names b{flex:1 1 100%}.names a{position:absolute;right:0;top:0;bottom:0;padding:0 14px}.names small,.names span,.names em{order:2}.names em{min-width:0}.note{font-size:13px}
.pk{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr);gap:10px}.pl{flex-direction:row}.pl button{min-height:46px;justify-content:center;padding:4px}.pl span{display:none}.pl i{width:34px;height:34px}.pr p{font-size:18px}.foot span{display:none}.foot button{flex:1}}
@media (max-width:900px) and (max-height:700px){.ans p.a{font-size:16px;line-height:1.55}.map{display:none}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
'''
HEADC='''<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/noto-sans-tc@5/500.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/noto-sans-tc@5/900.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/inter@5/900.css">'''
VC=re.search(r"<script>\(function\(\)\{try\{var S='fixmap'.*?</script>",open(ROOT+'index.html',encoding='utf8').read()).group(0)
JS='''<script>
(function(){var S=[].slice.call(document.querySelectorAll('.s')),N=[].slice.call(document.querySelectorAll('.road a')),c=0,P=document.getElementById('prev'),X=document.getElementById('next');
function go(i,push){c=Math.max(0,Math.min(S.length-1,i));S.forEach(function(e,k){e.classList.toggle('on',k===c)});N.forEach(function(e,k){e.classList.toggle('on',k===c);e.classList.toggle('done',k<c);if(k===c)e.setAttribute('aria-current','step');else e.removeAttribute('aria-current')});
document.querySelector('.road').style.setProperty('--f',(c/(S.length-1)*100)+'%');P.disabled=c===0;X.disabled=c===S.length-1;if(push)history.replaceState(null,'','#p'+(c+1))}
document.addEventListener('click',function(e){var a=e.target.closest('a[href^="#p"]');if(a){e.preventDefault();go(+a.getAttribute('href').slice(2)-1,1);return}
var b=e.target.closest('.pl button');if(b){var k=b.closest('.pk'),i=+b.dataset.i;[].forEach.call(k.querySelectorAll('.pl button'),function(x,j){x.classList.toggle('on',j===i)});[].forEach.call(k.querySelectorAll('article'),function(x,j){x.classList.toggle('on',j===i)})}});
P.onclick=function(){go(c-1,1)};X.onclick=function(){go(c+1,1)};
addEventListener('keydown',function(e){if(e.key==='ArrowRight')go(c+1,1);if(e.key==='ArrowLeft')go(c-1,1)});
function h(){var m=location.hash.match(/^#p([1-5])$/);go(m?+m[1]-1:0)}addEventListener('hashchange',h);h()})();
</script>'''
page=f'''<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}">
<meta name="theme-color" content="#0d1716">
{HEADC}
<script type="application/ld+json">
{json.dumps(ld,ensure_ascii=False)}
</script>
<style>{CSS}</style>
</head>
<body>
<main class="wrap">
<div class="top"><a href="../">← 首頁</a><b>修繕師傅地圖</b><span class="sp"></span><a href="./">更多文章</a></div>
<nav class="road" aria-label="這篇的五站">{nav}</nav>
<h1>苓雅<em>跳電</em>找誰？</h1>
<div class="stage">
<section class="s on" id="s1"><div class="ans"><p class="a">{E(ANS)}</p><div class="btns"><a class="btn w" href="{APP.replace('&','&amp;')}">看全部 {n} 家</a><a class="btn g" href="{LINE}" target="_blank" rel="noopener">LINE 報修</a><a class="btn o" href="#p4">剛跳電？先做這幾步</a></div><p class="note">{E(SRC)}</p></div>
<div class="map"><svg viewBox="0 0 430 380" role="img" aria-label="苓雅與隔壁區登記做水電的家數">{svg}</svg><p>點隔壁區，看那一區的名單</p></div></section>
<section class="s" id="s2"><div class="col"><h2>名單最前面的 5 家</h2><ul class="names">{names}</ul><p class="note">排序：先放 Google 好評的店，再照登記年資（以 2026 年計，滿 30 年的不分先後）。不是推薦，也不是保證。{E(SRC)}</p><div class="btns"><a class="btn w" href="{APP.replace('&','&amp;')}">看全部 {n} 家</a><a class="btn g" href="{LINE}" target="_blank" rel="noopener">師傅認領</a></div></div></section>
<section class="s" id="s3"><div class="col"><h2>196 家怎麼挑？看這 4 點</h2>{picker('挑師傅的四個重點',PICK)}</div></section>
<section class="s" id="s4"><div class="col"><h2>師傅來之前，先做這 5 步</h2>{picker('先自己做的五步',STEPS)}</div></section>
<section class="s" id="s5"><div class="col"><h2>大家常問</h2>{picker('常見問題',FAQ)}</div></section>
</div>
<div class="foot"><button id="prev" type="button">← 上一站</button><button id="next" type="button">下一站 →</button><span class="sp"></span><span>更新日期 2026-12-16</span></div>
</main>
{JS}
{VC}
</body>
</html>
'''
open(ROOT+'q/lingya-tiaodian.html','w',encoding='utf8').write(page)
# 目錄
idx=f'''<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>高雄修繕常見問題｜哪一區、什麼壞了、找誰修</title>
<meta name="description" content="高雄各區漏水、水管不通、跳電、熱水器、冷氣壞了找誰修？每篇直接給答案：這一區有幾家登記業者、怎麼挑、先做哪幾步。">
<link rel="canonical" href="https://fix-map.github.io/q/">
<meta property="og:type" content="website">
<meta property="og:title" content="高雄修繕常見問題">
<meta property="og:description" content="哪一區、什麼壞了、找誰修，每篇直接給答案。">
<meta property="og:url" content="https://fix-map.github.io/q/">
<meta name="theme-color" content="#0d1716">
{HEADC}
<style>{CSS}
.arts{{flex:1;min-height:0;overflow:auto;list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));grid-auto-rows:min-content;gap:14px}}.arts a{{display:flex;flex-direction:column;gap:8px;text-decoration:none;border:1px solid var(--line);border-radius:18px;background:rgba(16,30,29,.82);padding:22px}}.arts a:hover{{border-color:var(--water)}}.arts b{{font-size:22px;font-weight:900}}.arts span{{font-size:16px;line-height:1.6;color:var(--mut)}}.arts small{{font-size:14px;color:var(--copper);font-weight:900}}</style>
</head>
<body>
<main class="wrap">
<div class="top"><a href="../">← 首頁</a><b>修繕師傅地圖</b><span class="sp"></span></div>
<h1>家裡壞了，<em>找誰修</em>？</h1>
<ul class="arts">
<li><a href="lingya-tiaodian.html"><small>苓雅區・跳電插座</small><b>苓雅跳電找誰？</b><span>登記以水電為主業的有 196 家。有焦味先離開，再看怎麼挑。</span></a></li>
<li><a href="fengshan-loushui.html"><small>鳳山區・漏水抓漏</small><b>鳳山漏水找誰？</b><span>登記做這類工作的有 465 家。怎麼挑、先做哪幾步，一頁看完。</span></a></li>
</ul>
<div class="btns"><a class="btn w" href="../">打開高雄 38 區地圖</a><a class="btn g" href="{LINE}" target="_blank" rel="noopener">LINE 報修</a></div>
</main>
{VC}
</body>
</html>
'''
open(ROOT+'q/index.html','w',encoding='utf8').write(idx)
