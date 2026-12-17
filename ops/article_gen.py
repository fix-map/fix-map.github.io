from urllib.parse import quote
import json,re,subprocess,math,html
ROOT='/home/claude/fm/'
H=json.loads(re.sub(r'^window\.HOME=','',open(ROOT+'home-data.js',encoding='utf8').read()).strip().rstrip(';'))
d,p=3,3
DATE='2026-12-17'
SLUG='qianzhen-reshuiqi'
SHORT='前鎮'          # 圖中央的區名
H1='前鎮<em>熱水器</em>壞了找誰修？'
HEAD='前鎮熱水器壞了找誰修？'
n=H['cnt'][p][d];top=H['top'][p][d]
URL=f'https://fix-map.github.io/q/{SLUG}.html'
LINE='https://line.me/R/ti/p/@408igrzd'
APP=f'../app.html#free-find?d={d}&p={p}'
TITLE='前鎮熱水器壞了找誰修？297 家怎麼挑、先做哪幾步'
DESC='前鎮區登記以水電或房屋設備安裝為主業的業者有 297 家，開業滿 10 年的有 142 家。會頭暈、想吐就先停用、開窗、到室外打 119。瓦斯熱水器要找有合格證照的人裝。附名單與 LINE 報修。'
assert n==297
ANS='前鎮區登記以水電或房屋設備安裝為主業的業者有 297 家，其中開業滿 10 年的有 142 家。洗澡洗到頭暈、想吐，先停用、開窗、到室外打 119。沒有危險，再從名單挑 2 到 3 家，先問「修不修熱水器、有沒有合格證照、到場檢查怎麼收費」。'
STEPS=[('頭暈、想吐就先出去','可能是一氧化碳中毒，它沒有顏色也沒有味道。馬上停用熱水器，打開門窗，帶家人到室外，打 119。這一步最優先。'),
('聞到瓦斯味，別碰開關','不要開燈、關燈，也不要點火。打開門窗、離開，到室外再打給瓦斯公司或 119。'),
('看是一個地方，還是全家','只有一個水龍頭不熱，和整間都沒有熱水，原因常常不一樣。兩邊都開看看，記下來告訴師傅。'),
('看熱水器裝在哪裡','瓦斯熱水器如果裝在室內，或陽台加了窗戶、堆滿東西，空氣不流通就有危險。先不要用，請有合格證照的人來看。'),
('拍照，不要自己拆','拍下整台熱水器、品牌和型號的貼紙、面板上的數字，記下幾點開始不熱。外殼和瓦斯管都不要自己拆。租屋的話，也傳一份給房東。')]
PICK=[('先問「修不修熱水器」','297 家裡，登記水電的有 175 家，登記房屋設備安裝的有 128 家，有些兩種都登記。設備安裝也包含做廚具、捲門的店，所以第一句就問：「你們有修熱水器嗎？」'),
('瓦斯的，一定問證照','法規規定，瓦斯熱水器要由領有合格證照的人安裝，店家也要向消防局登記。可以請師傅出示「特定瓦斯器具裝修技術士」證。名單看不出這一項，要直接問。'),
('先說是瓦斯還是用電','瓦斯熱水器、電熱水器、太陽能，會修的人不一定一樣。打電話先講是哪一種、什麼品牌、用了幾年，師傅才知道能不能接。'),
('看年資','名單上有寫開業幾年。297 家裡，開業滿 5 年的有 194 家，滿 10 年的有 142 家，滿 20 年的有 62 家。年資不等於手藝，但比較容易問到做過的案子。')]
FAQ=[('打電話要先說什麼？','說四件事：瓦斯還是用電、品牌型號、裝在哪裡（室外、陽台、室內）、是完全不熱還是忽冷忽熱。再把照片傳過去。'),
('修熱水器要多少錢？','每一台的狀況差很多，這裡沒有統一價格。請師傅先說清楚：到場檢查收不收費、檢查費能不能折抵、換零件或換新機會不會先報價。'),
('為什麼冬天要特別小心？','天冷大家會關窗。高雄市消防局提醒過，屋外用的熱水器裝在室內或不通風的陽台，容易一氧化碳中毒。洗澡時，熱水器旁邊要保持通風。'),
('租屋熱水器壞了誰處理？','先通知房東或代管，把照片和發生的時間傳過去。誰付錢要看租約和壞掉的原因，先講好再請師傅來。'),
('這份名單可靠嗎？','名單來自財政部的稅籍登記，代表有登記營業，不代表品質保證，也不代表有瓦斯證照。實際有沒有修熱水器，請直接問師傅。')]
NEAR=[('苓雅區',0,-1),('旗津區',-1,0),('鳳山區',1,0),('小港區',0,1)]
E=html.escape
SRC='資料來源：'+H['src']+'。依登記的行業別統計，實際服務請直接問師傅。'
# JSON-LD
ld={"@context":"https://schema.org","@graph":[
{"@type":"Article","headline":HEAD,"description":DESC,"articleBody":ANS,"inLanguage":"zh-Hant-TW","datePublished":DATE,"dateModified":DATE,"mainEntityOfPage":URL,"author":{"@type":"Organization","name":"修繕師傅地圖","url":"https://fix-map.github.io/"},"publisher":{"@type":"Organization","name":"修繕師傅地圖","url":"https://fix-map.github.io/"}},
{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},
{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"首頁","item":"https://fix-map.github.io/"},{"@type":"ListItem","position":2,"name":"文章","item":"https://fix-map.github.io/q/"},{"@type":"ListItem","position":3,"name":HEAD,"item":URL}]}]}
def hexp(cx,cy,r): return 'M'+'L'.join(f'{cx+r*math.cos(math.radians(60*i-30)):.1f},{cy+r*math.sin(math.radians(60*i-30)):.1f}' for i in range(6))+'Z'
R=74;W=math.sqrt(3)*R;cx0,cy0=215,190
pos={(0,-1):(W/2,-1.5*R),(-1,-1):(-W/2,-1.5*R),(-1,0):(-W,0),(-1,1):(-W/2,1.5*R),(1,0):(W,0),(0,1):(W/2,1.5*R)}
svg=''
for nm,a,b in NEAR:
    i=H['dists'].index(nm);dx,dy=pos[(a,b)];x,y=cx0+dx,cy0+dy
    svg+=f'<a href="../app.html#free-find?d={i}&amp;p={p}" aria-label="{nm} {H["cnt"][p][i]} 家"><path class="h" d="{hexp(x,y,R*.95)}"/><text x="{x:.1f}" y="{y-4:.1f}" class="hn">{nm[:-1]}</text><text x="{x:.1f}" y="{y+24:.1f}" class="hc">{H["cnt"][p][i]}</text></a>'
svg+=f'<path class="h me" d="{hexp(cx0,cy0,R*.95)}"/><text x="{cx0}" y="{cy0-22}" class="hn d">{SHORT}</text><text x="{cx0}" y="{cy0+18}" class="hc big">{n}</text><text x="{cx0}" y="{cy0+42}" class="hu">家</text>'
def picker(kind,items,num=True):
    b=''.join(f'<button class="{"on" if i==0 else ""}" data-i="{i}" aria-label="{E(t)}"><i>{i+1}</i><span>{E(t)}</span></button>' for i,(t,_) in enumerate(items))
    c=''.join(f'<article class="{"on" if i==0 else ""}"><h3>{E(t)}</h3><p>{E(x)}</p></article>' for i,(t,x) in enumerate(items))
    return f'<div class="pk"><nav class="pl" aria-label="{kind}">{b}</nav><div class="pr">{c}</div></div>'
names=''.join(f'<li><b>{E(t[1])}</b>{'<small>Google 好評</small>' if t[4] else ''}<span>{E(t[2])}</span><em>{t[3]} 年</em><a href="https://www.google.com/search?q={quote(t[1]+' '+H['dists'][d]+' 電話')}" target="_blank" rel="noopener" aria-label="查 {E(t[1])} 的電話">查電話</a></li>' for t in top)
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
.stage{flex:1;min-height:0;position:relative}.s{display:none;height:100%;min-height:0}.s.on{display:flex;gap:28px}.s h2{font-size:clamp(20px,1.9vw,30px);font-weight:900}.s h2 small{font-size:15px;color:var(--copper);margin-left:14px}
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
.road{gap:2px}.road::before{top:19px}.road a{font-size:13px}.road svg{width:40px;height:40px;padding:9px}h1{font-size:25px}.s h2{font-size:18px}.s h2 small{display:block;margin:2px 0 0;font-size:14px}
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
<h1>{H1}</h1>
<div class="stage">
<section class="s on" id="s1"><div class="ans"><p class="a">{E(ANS)}</p><div class="btns"><a class="btn w" href="{APP.replace('&','&amp;')}">看全部 {n} 家</a><a class="btn g" href="{LINE}" target="_blank" rel="noopener">LINE 報修</a><a class="btn o" href="#p4">剛壞掉？先做這幾步</a></div><p class="note">{E(SRC)}</p></div>
<div class="map"><svg viewBox="0 0 430 380" role="img" aria-label="{SHORT}與隔壁區登記的家數">{svg}</svg><p>點隔壁區，看那一區的名單</p></div></section>
<section class="s" id="s2"><div class="col"><h2>名單最前面的 5 家<small>有登記不代表會修熱水器，先問一句再約</small></h2><ul class="names">{names}</ul><p class="note">排序：先放 Google 好評的店，再照登記年資（以 2026 年計，滿 30 年的不分先後）。不是推薦，也不是保證。{E(SRC)}</p><div class="btns"><a class="btn w" href="{APP.replace('&','&amp;')}">看全部 {n} 家</a><a class="btn g" href="{LINE}" target="_blank" rel="noopener">師傅認領</a></div></div></section>
<section class="s" id="s3"><div class="col"><h2>{n} 家怎麼挑？看這 4 點</h2>{picker('挑師傅的四個重點',PICK)}</div></section>
<section class="s" id="s4"><div class="col"><h2>師傅來之前，先做這 5 步</h2>{picker('先自己做的五步',STEPS)}</div></section>
<section class="s" id="s5"><div class="col"><h2>大家常問</h2>{picker('常見問題',FAQ)}</div></section>
</div>
<div class="foot"><button id="prev" type="button">← 上一站</button><button id="next" type="button">下一站 →</button><span class="sp"></span><span>更新日期 {DATE}</span></div>
</main>
{JS}
{VC}
</body>
</html>
'''
open(ROOT+f'q/{SLUG}.html','w',encoding='utf8').write(page)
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
<li><a href="qianzhen-reshuiqi.html"><small>前鎮區・熱水器</small><b>前鎮熱水器壞了找誰修？</b><span>登記以水電或設備安裝為主業的有 297 家。頭暈先出去，瓦斯的一定問證照。</span></a></li>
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
