import os,shutil,json,re
R='/home/claude/brain-and-brawn/'
for f in ('rye','sancreek','orbitron','rajdhani','sharetech','bebas','barlow','courier','pirata','cinzel','fellen'): shutil.copy(f'/home/claude/bnb/{f}.woff2',R+f'fonts/{f}.woff2')
S={
'fantasy':dict(name='Fantasy',h="'Trade Winds',serif",l="'Special Elite',monospace",b="'Special Elite',monospace",tf='lowercase',orn='d',
  title='brain &amp; brawn',tag='A Rules-Lite, Setting-Agnostic Fantasy Framework for Chaos and Consequence',blurb='Swords, sorcery and dark places.',edition='Fantasy Edition',creator='/character-creator/',
  pdf=['Brain-and-Brawn-Fantasy-Character-Sheet.pdf','Brain-and-Brawn-Fantasy-Rules.pdf','Brain-and-Brawn-Fantasy-Players-Reference.pdf','Brain-and-Brawn-Fantasy-Stewards-Reference.pdf'],
  mod=[['the sunken sanctum','Module 1 of the Tollbrook trilogy. A starter adventure, about two sessions.','Brain-and-Brawn-Fantasy-Module-1-The-Sunken-Sanctum.pdf'],['a ferryman\'s fare','Module 2 of the Tollbrook trilogy. About two sessions.','Brain-and-Brawn-Fantasy-Module-2-A-Ferrymans-Fare.pdf'],['by lamp light','Module 3 of the Tollbrook trilogy. About two sessions.','Brain-and-Brawn-Fantasy-Module-3-By-Lamp-Light.pdf']]),
'western':dict(name='Western',h="'Rye',serif",l="'Sancreek',serif",b="'Special Elite',monospace",tf='capitalize',orn='&#9733;',
  title='Brain &amp; Brawn',tag='A Rules-Lite, Setting-Agnostic Western Framework for Chaos and Consequence',blurb='Dust, revolvers and hexes on the frontier.',edition='Western Edition',creator='/character-creator/western/',
  pdf=['Brain-and-Brawn-Western-Character-Sheet.pdf','Brain-and-Brawn-Western-Rules.pdf','Brain-and-Brawn-Western-Players-Reference.pdf','Brain-and-Brawn-Western-Stewards-Reference.pdf']),
'scifi':dict(name='Sci-Fi',h="'Orbitron',sans-serif",l="'Rajdhani',sans-serif",b="'Share Tech Mono',monospace",tf='uppercase',orn='///',
  title='Brain &amp; Brawn',tag='A Rules-Lite, Setting-Agnostic Sci-Fi Framework for Chaos and Consequence',blurb='Blasters, stations and strange signals.',edition='Sci-Fi Edition',creator='/character-creator/scifi/',
  pdf=['Brain-and-Brawn-SciFi-Character-Sheet.pdf','Brain-and-Brawn-SciFi-Rules.pdf','Brain-and-Brawn-SciFi-Players-Reference.pdf','Brain-and-Brawn-SciFi-Stewards-Reference.pdf']),
'modern':dict(name='Modern',h="'Bebas Neue',sans-serif",l="'Barlow Condensed',sans-serif",b="'Courier Prime',monospace",tf='uppercase',orn='&#9632;',
  title='Brain &amp; Brawn',tag='A Rules-Lite, Setting-Agnostic Modern Framework for Chaos and Consequence',blurb='Dark streets and things that shouldn&#39;t exist.',edition='Modern Edition',creator='/character-creator/modern/',
  pdf=['Brain-and-Brawn-Modern-Character-Sheet.pdf','Brain-and-Brawn-Modern-Rules.pdf','Brain-and-Brawn-Modern-Players-Reference.pdf','Brain-and-Brawn-Modern-Stewards-Reference.pdf']),
'victorian':dict(name='Victorian',h="'Pirata One',serif",l="'Cinzel',serif",b="'IM Fell English',serif",tf='capitalize',orn='&#10022;',
  title='Brain &amp; Brawn',tag='A Rules-Lite, Setting-Agnostic Victorian Framework for Chaos and Consequence',blurb='Fog, gaslight, vampires and werewolves.',edition='Victorian Edition',creator='/character-creator/victorian/',
  pdf=['Brain-and-Brawn-Victorian-Character-Sheet.pdf','Brain-and-Brawn-Victorian-Rules.pdf','Brain-and-Brawn-Victorian-Players-Reference.pdf','Brain-and-Brawn-Victorian-Stewards-Reference.pdf'])}
FF="""@font-face{font-family:'Trade Winds';src:url(fonts/tradewinds.woff2) format('woff2')}
@font-face{font-family:'IM Fell English SC';src:url(fonts/fell.woff2) format('woff2')}
@font-face{font-family:'Special Elite';src:url(fonts/elite.woff2) format('woff2')}
@font-face{font-family:'Rye';src:url(fonts/rye.woff2) format('woff2')}
@font-face{font-family:'Sancreek';src:url(fonts/sancreek.woff2) format('woff2')}
@font-face{font-family:'Orbitron';src:url(fonts/orbitron.woff2) format('woff2')}
@font-face{font-family:'Rajdhani';src:url(fonts/rajdhani.woff2) format('woff2')}
@font-face{font-family:'Share Tech Mono';src:url(fonts/sharetech.woff2) format('woff2')}
@font-face{font-family:'Bebas Neue';src:url(fonts/bebas.woff2) format('woff2')}
@font-face{font-family:'Barlow Condensed';src:url(fonts/barlow.woff2) format('woff2')}
@font-face{font-family:'Courier Prime';src:url(fonts/courier.woff2) format('woff2')}
@font-face{font-family:'Pirata One';src:url(fonts/pirata.woff2) format('woff2')}
@font-face{font-family:'Cinzel';src:url(fonts/cinzel.woff2) format('woff2')}
@font-face{font-family:'IM Fell English';src:url(fonts/fellen.woff2) format('woff2')}
"""
CSS=FF+"""*{box-sizing:border-box}html{background:#000}
:root{--h:'Trade Winds',serif;--l:'Special Elite',monospace;--b:'Special Elite',monospace;--tf:lowercase}
body{margin:0;background:#000;color:#fff;font:400 17px/1.5 var(--b);-webkit-text-size-adjust:100%}
main{max-width:560px;margin:0 auto;padding:44px 22px 40px}
h1{font:400 clamp(44px,13vw,78px)/.98 var(--h);text-transform:var(--tf);text-align:center;margin:0 0 14px}
.sub{font:400 clamp(14px,4vw,18px) var(--l);letter-spacing:.1em;text-transform:uppercase;text-align:center;margin:0}
.tag{text-align:center;margin:8px 0 6px;color:#ddd;text-wrap:balance}.tag strong{font-weight:700;color:#fff}
.rules{text-align:center;margin:18px 0 36px;color:#fff;font:400 clamp(12px,3.9vw,22px)/1.3 var(--l);letter-spacing:.1em;text-transform:uppercase;white-space:nowrap}.rules strong{color:#fff;font-weight:700}
.dv{display:flex;align-items:center;gap:10px;margin:0 0 24px}.dv::before,.dv::after{content:"";flex:1;border-top:1px solid #fff}
.dv i{font-style:normal;font-size:13px;line-height:1;white-space:nowrap}.dv i.d{width:8px;height:8px;background:#fff;transform:rotate(45deg);font-size:0}
.pick{font:400 14px var(--l);letter-spacing:.14em;text-transform:uppercase;text-align:center;margin:0 0 10px;color:#bbb}
.tabs{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin:0 0 26px}
.tabs button{appearance:none;background:#000;color:#fff;border:2px solid #fff;padding:12px 4px 10px;cursor:pointer;font-size:clamp(15px,4.6vw,20px);line-height:1.1}
.tabs button{grid-column:span 2}.tabs button:nth-child(n+4){grid-column:span 3}.tabs button[aria-pressed=true]{background:#fff;color:#000}
.tabs button:focus-visible{outline:2px dashed #fff;outline-offset:3px}
ul{list-style:none;margin:0;padding:0}li{margin:0 0 14px}
a.c{display:block;color:#fff;text-decoration:none;border:2px solid #fff;padding:15px 18px 13px}
.c .t{display:block;font:400 clamp(22px,6.4vw,30px)/1.1 var(--h);text-transform:var(--tf)}
.c .d2{display:block;margin-top:5px;font:400 clamp(11px,3.2vw,14px)/1.35 var(--b);color:#cfcfcf}
a.c:hover,a.c:focus-visible{background:#fff;color:#000;outline:none}a.c:hover .d2,a.c:focus-visible .d2{color:#333}
li.hd{font:400 14px var(--l);letter-spacing:.14em;text-transform:uppercase;text-align:center;color:#bbb;margin:26px 0 12px}li.hd:first-child{margin-top:0}
.beta a{color:inherit;text-decoration:none}.beta:hover{border-color:#fff;color:#fff}.beta{display:table;margin:0 auto 14px;border:1px solid #777;color:#aaa;font:400 11px/1 'Special Elite',monospace;letter-spacing:.12em;text-transform:lowercase;padding:4px 11px 4px;border-radius:999px}
.note{margin:26px 0 0;text-align:center;color:#aaa;font:400 14px/1.45 var(--b)}
"""
data=json.dumps({k:v for k,v in S.items()},ensure_ascii=False)
JS="""var D=%s;
var CARDS=[['character creator','Build, track and print a character.'],['character sheet','Black and white. Print at 100%%.'],['rules','The full rulebook.'],['players reference','Everything a player needs at the table.'],['stewards reference','Quick tables for the Steward.']];
function $(i){return document.getElementById(i)}
function get(){var h=(location.hash||'').slice(1);if(D[h])return h;try{var s=localStorage.getItem('bnb-setting');if(D[s])return s}catch(e){}return 'fantasy'}
function apply(k,save){var s=D[k],r=document.documentElement.style;
 r.setProperty('--h',s.h);r.setProperty('--l',s.l);r.setProperty('--b',s.b);r.setProperty('--tf',s.tf);
 $('title').innerHTML=s.title;$('tag').textContent=s.tag;
 var o=$('orn');o.className=s.orn==='d'?'d':'';o.innerHTML=s.orn==='d'?'':s.orn;
 var hs=s.pdf.map(function(f){return '/pdfs/'+f}),hrefs=[s.creator].concat(hs.map(function(x){return x.slice(1)}));
 var L=document.querySelectorAll('a.c');for(var i=0;i<L.length;i++){L[i].setAttribute('href',i==0?s.creator:'/pdfs/'+s.pdf[i-1]);L[i].querySelector('.d2').style.fontFamily=s.b}
 var M=document.querySelectorAll('li.mod');for(var m=0;m<M.length;m++)M[m].remove();
 (s.mod||[]).forEach(function(c){var li=document.createElement('li');li.className='mod';li.innerHTML='<a class="c" href="/pdfs/'+c[2]+'"><span class="t">'+c[0]+'</span><span class="d2">'+c[1]+'</span></a>';li.querySelector('.d2').style.fontFamily=s.b;$('cards').appendChild(li)});
 var B=document.querySelectorAll('.tabs button');for(var j=0;j<B.length;j++){B[j].setAttribute('aria-pressed',B[j].dataset.k===k?'true':'false')}
 document.title='Brain & Brawn: '+s.name+' Edition';
 if(save){try{localStorage.setItem('bnb-setting',k)}catch(e){}if(history.replaceState)history.replaceState(null,'','/'+k+'/')}}
var T=$('tabs');Object.keys(D).forEach(function(k){var b=document.createElement('button');b.type='button';b.dataset.k=k;b.textContent=D[k].name;b.style.fontFamily=D[k].h;b.style.textTransform=D[k].tf;b.onclick=function(){apply(k,true)};T.appendChild(b)});
var CL=$('cards');var HD={0:'create a character',2:'play the game'};CARDS.forEach(function(c,n){if(HD[n]){var h=document.createElement('li');h.className='hd';h.textContent=HD[n];CL.appendChild(h)}var li=document.createElement('li');li.innerHTML='<a class="c" href="#"><span class="t">'+c[0]+'</span><span class="d2">'+c[1]+'</span></a>';CL.appendChild(li)});
window.addEventListener('hashchange',function(){apply(get(),false)});
apply(get(),false);
if(D[(location.hash||'').slice(1)]&&history.replaceState)history.replaceState(null,'','/'+get()+'/');""" % data
HEAD="""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Brain &amp; Brawn</title>
<meta name="theme-color" content="#000000">
<meta name="description" content="A rules-lite, setting-agnostic framework for chaos and consequence. No classes, no levels, one die. Fantasy, Western, Sci-Fi, Modern and Victorian editions.">
<meta property="og:title" content="Brain &amp; Brawn">
<meta property="og:description" content="A rules-lite, setting-agnostic framework for chaos and consequence. No classes, no levels, one die.">
<meta property="og:image" content="https://brainandbrawnrpg.com/icons/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
"""
body="""<main>
<p class="beta" title="Work in progress"><a href="/roadmap/">beta</a></p>
<h1 id="title">brain &amp; brawn</h1>
<p class="tag" id="tag"></p>
<p class="rules">No classes. No levels. <strong>One die.</strong></p>
<div class="dv"><i id="orn" class="d"></i></div>
<p class="pick">Choose your setting</p>
<div class="tabs" id="tabs"></div>
<ul id="cards"></ul>
<p class="note">The rules are the same in every setting.<br>Only the flavor changes.</p>
<p class="note">Making your own modules? <a href="/creators/" style="color:#fff">Get the creator kit.</a></p>
</main>"""
RCSS0="h1,h2,ul.in .t,.tag{font-family:'Special Elite',monospace!important;text-transform:none}h1{font-weight:400;letter-spacing:.02em}h2{text-transform:uppercase;letter-spacing:.14em;font-size:13px}ul.in .t{font-size:clamp(18px,5vw,22px);line-height:1.2;letter-spacing:.01em}ul.in .d2{margin-top:4px}.hl{border:1.5px dashed #888;background:rgba(255,255,255,.06);border-radius:6px;padding:2px 12px 4px;margin:22px -2px 6px}.hl h2{margin-top:18px}.hl ul.in li:last-child{margin-bottom:10px}.back{font-family:'Trade Winds',serif!important;text-transform:lowercase!important;letter-spacing:.02em!important;font-size:16px!important}"
html=HEAD+'<style>'+CSS+'</style>\n</head>\n<body>\n'+body+'\n<noscript><p class="note"><a style="color:#fff" href="character-creator/">Character creator</a> · <a style="color:#fff" href="pdfs/Brain-and-Brawn-Fantasy-Rules.pdf">Rules</a></p></noscript>\n<script>'+JS+'</script>\n</body>\n</html>\n'
open(R+'index.html','w').write(html)
# old edition pages become redirects
for k in S:
    os.makedirs(R+k,exist_ok=True)
    nm=S[k]['edition'] if 'edition' in S[k] else k
    ed=nm.replace(' Edition','')
    tg=S[k]['tag']; U=f'https://brainandbrawnrpg.com/{k}/'; IM=f'https://brainandbrawnrpg.com/icons/og-{k}.png'
    ds=f"{tg}. {S[k]['blurb']} No classes, no levels, one die."
    open(R+f'{k}/index.html','w').write(f'<!doctype html><meta charset="utf-8"><title>Brain &amp; Brawn: {ed}</title><meta name="description" content="{ds}"><link rel="canonical" href="{U}"><meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:title" content="Brain &amp; Brawn: {ed} Edition"><meta property="og:description" content="{ds}"><meta property="og:image" content="{IM}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{IM}"><meta http-equiv="refresh" content="0;url=/#{k}"><script>location.replace("/#{k}")</script><a href="/#{k}">Brain &amp; Brawn: {ed}</a>')
# creators with setting switcher
SW_CSS="<style>.bar2{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:18px}.bar2 .back{margin-bottom:0}.sw{display:flex;gap:14px;font:400 13px inherit;letter-spacing:.1em;text-transform:uppercase}.sw a{color:#999;text-decoration:none}.sw a:hover{color:#fff;text-decoration:underline}.sw a[aria-current]{color:#fff;border-bottom:1px solid #fff}</style>\n"
def switcher(cur):
    a=''.join(f'<a href="{S[k]["creator"]}" onclick="try{{localStorage.setItem(\'bnb-setting\',\'{k}\')}}catch(e){{}}"{" aria-current=\"page\"" if k==cur else ""}>{S[k]["name"]}</a>' for k in S)
    return f'<div class="bar2">%s<nav class="sw" aria-label="Setting">{a}</nav></div>'
def creator(src,cur,dst):
    t=open(src).read()
    t=re.sub(r'<a class="back" href="[^"]*">([^<]*)</a>',lambda m:f'<a class="back" href="/#{cur}">{m.group(1)}</a>',t,1)
    if cur=='fantasy' and 'Fantasy Edition' not in t:
        t=t.replace('<h1 class="title">character creator</h1>','<h1 class="title">character creator</h1><p style="text-align:center;margin:-6px 0 14px;font:400 13px \'IM Fell English SC\',serif;letter-spacing:.12em;text-transform:uppercase;color:#bbb">Fantasy Edition</p>',1)
        t=t.replace('<title>Brain &amp; Brawn: Character Creator','<title>Brain &amp; Brawn: Fantasy Edition Character Creator',1)
    pass
    os.makedirs(os.path.dirname(dst),exist_ok=True);open(dst,'w').write(t)
creator('/home/claude/bnb/app/index.html','fantasy',R+'character-creator/index.html')
creator('/home/claude/bnb/app/index-western.html','western',R+'character-creator/western/index.html')
creator('/home/claude/bnb/app/index-scifi.html','scifi',R+'character-creator/scifi/index.html')
creator('/home/claude/bnb/app/index-modern.html','modern',R+'character-creator/modern/index.html')
creator('/home/claude/bnb/app/index-victorian.html','victorian',R+'character-creator/victorian/index.html')

# ---- creators page ----
import zipfile,glob
KIT='/home/claude/bnb/kit/'
os.makedirs(R+'creators/kit',exist_ok=True)
for f in ('Module-Template.md','Style-Guide.md','Module-Cover-Standard.md','Art-Brief-Template.md','README.md'):
    shutil.copy(KIT+f,R+'creators/kit/'+f)
shutil.copy('/tmp/og-creators.png',R+'icons/og-creators.png') if os.path.exists('/tmp/og-creators.png') else None
ZIP='Brain-and-Brawn-Creator-Kit.zip'
with zipfile.ZipFile(R+'pdfs/'+ZIP,'w',zipfile.ZIP_DEFLATED) as z:
    for root,_,fs in os.walk(KIT):
        for fn in fs:
            if fn.endswith('.pdf') or '__pycache__' in root: continue
            p=os.path.join(root,fn); z.write(p,'Brain-and-Brawn-Creator-Kit/'+os.path.relpath(p,KIT))
zsz=os.path.getsize(R+'pdfs/'+ZIP)//1024
UC='https://brainandbrawnrpg.com/creators/'; IMC='https://brainandbrawnrpg.com/icons/og-creators.png'
dsc='Everything you need to make your own Brain & Brawn modules: a template, ready-made pieces, a style guide and a PDF maker.'
CCSS="""h2{font:400 14px var(--l);letter-spacing:.14em;text-transform:uppercase;text-align:center;margin:30px 0 12px;color:#bbb}
a.big{display:block;text-align:center;color:#000;background:#fff;text-decoration:none;border:2px solid #fff;padding:16px 18px 14px;margin:0 0 8px}
a.big .t{display:block;font:400 clamp(24px,7vw,34px)/1.1 var(--h);text-transform:var(--tf)}
a.big .d2{display:block;margin-top:5px;font:400 clamp(11px,3.2vw,14px)/1.35 var(--b);color:#333}
a.big:hover,a.big:focus-visible{background:#000;color:#fff;outline:none}a.big:hover .d2,a.big:focus-visible .d2{color:#ccc}
ul.in{list-style:none;padding-left:0;margin:0}ul.in li{margin:0 0 14px}ul.in li::marker{color:#fff}ul.in .t{display:block;font:400 clamp(20px,5.6vw,26px)/1.1 var(--h);text-transform:var(--tf)}ul.in .d2{display:block;margin-top:3px;font:400 clamp(12px,3.4vw,15px)/1.4 var(--b);color:#cfcfcf}
p.body{color:#ddd;margin:0 0 14px;font-size:15px;line-height:1.5}p.body a{color:#fff}
.back{display:inline-block;color:#bbb;text-decoration:none;font:400 13px var(--l);letter-spacing:.12em;text-transform:uppercase;margin-bottom:18px}.back:hover{color:#fff}"""
def card(t,d,href=None):
    inner=f'<span class="t">{t}</span><span class="d2">{d}</span>'
    return f'<li>{inner}</li>'
cards=''.join([
 card('Module template.','A full sample module with every piece in place. Copy it and swap in your own text.','/creators/kit/Module-Template.md'),
 card('Piece library.','Nineteen ready-made pieces: read-aloud box, Steward box, NPC card, area page, ranges, ways through, boons, loose ends and more.'),
 card('Style guide.','The voice, numbers, structure, fonts and art rules the official modules follow.','/creators/kit/Style-Guide.md'),
 card('Cover standard.','The three-slot header, the title banner, the tagline and the player tiers.','/creators/kit/Module-Cover-Standard.md'),
 card('Art brief template.','A fill-in prompt for the black-and-white ink art, so everything matches.','/creators/kit/Art-Brief-Template.md'),
 card('PDF renderer.','Totally optional. Turns your Markdown into a print-ready PDF with the official fonts, boxes, cover and page numbers.'),
])
chtml=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Brain &amp; Brawn: Creator Kit</title><meta name="theme-color" content="#000000">
<meta name="description" content="{dsc}"><link rel="canonical" href="{UC}">
<meta property="og:type" content="website"><meta property="og:url" content="{UC}"><meta property="og:title" content="Brain &amp; Brawn: Creator Kit"><meta property="og:description" content="{dsc}"><meta property="og:image" content="{IMC}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="Brain &amp; Brawn: Creator Kit"><meta name="twitter:description" content="{dsc}"><meta name="twitter:image" content="{IMC}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png"><link rel="apple-touch-icon" href="/icons/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest">
<style>{CSS.replace('url(fonts/','url(/fonts/')}{CCSS}{RCSS0}</style></head><body><main>
<p class="beta" title="Work in progress"><a href="/roadmap/">beta</a></p>
<a class="back" href="/">&larr; Brain &amp; Brawn</a>
<h1>Creator Kit.</h1>
<p class="tag">Make your own modules and supplements that match the official ones.</p>
<div class="dv"><i class="d"></i></div>
<a class="big" href="/pdfs/{ZIP}" download><span class="t">download the kit</span><span class="d2">Zip, about {zsz} KB. Templates, pieces, style guide and renderer.</span></a>
<a class="big" style="background:#000;color:#fff" href="/pdfs/Brain-and-Brawn-Creator-Kit-Sample-Module.pdf"><span class="t">see a sample</span><span class="d2" style="color:#ccc">The PDF the template makes, untouched.</span></a>
<h2>What's inside</h2>
<ul class="in">{cards}</ul>
<h2>Use it your way</h2>
<p class="body">You don't have to use any of it. The pieces and style guide work as a pattern in Word, Docs, Affinity, InDesign, whatever you already use. Or write in Markdown and let the renderer spit out a PDF in the official look.</p>
<p class="body">Just say up front that your work is unofficial, and credit Brain &amp; Brawn (BrainAndBrawnRPG.com) as the game. Don't copy the official modules or art.</p>
<p class="note">Questions, or something missing?<br><a href="mailto:joseph@itschefff.com" style="color:#fff">Tell me and I'll add it.</a></p>
</main></body></html>"""
os.makedirs(R+'creators',exist_ok=True)
open(R+'creators/index.html','w').write(chtml)
print('creators page built')

# ---- roadmap page (DRAFT: only written into the repo when PUBLISH_ROADMAP=1) ----
PUB=os.environ.get('PUBLISH_ROADMAP')=='1'
RO=R if PUB else '/home/claude/bnb/draft/'
UR='https://brainandbrawnrpg.com/roadmap/'
RCSS="""h1,h2,ul.in .t,.back,.tag{font-family:'Special Elite',monospace!important;text-transform:none}h1{font-weight:400;letter-spacing:.02em}h2{text-transform:uppercase;letter-spacing:.14em;font-size:13px}ul.in .t{font-size:clamp(18px,5vw,22px);line-height:1.2;letter-spacing:.01em}ul.in .d2{margin-top:4px}.back{text-transform:uppercase;letter-spacing:.12em;font-size:12px}"""
rdsc='What we&rsquo;ve got so far and where it&rsquo;s going.'
def rg(title,items):
    lis=''.join(f'<li><span class="t">{t}</span><span class="d2">{d}</span></li>' for t,d in items)
    return f'<h2>{title}</h2><ul class="in">{lis}</ul>'
RM=''.join([
 rg('done',[
  ('Five settings.','Fantasy, Western, Sci-Fi, Modern and Victorian, all running on the same one-die rules.'),
  ('Rules and references.','A rules booklet, a Players Reference and a Stewards Reference for every setting.'),
  ('Character creators and sheets.','A character creator and a printable sheet for every setting.'),
  ('The Tollbrook trilogy.','Three linked Fantasy adventures: The Sunken Sanctum, A Ferryman&rsquo;s Fare and By Lamp Light. 3-5 players, about two sessions each.'),
  ('Creator kit.','Templates, pieces and a style guide if you want to make your own modules.'),
  ('BrainAndBrawnRPG.com.','The game gets its own home!'),
 ]),
 '<div class="hl">'+rg('in progress',[
  ('Polishing the Tollbrook trilogy.','Reading all three through and playtesting them before we call them finished.'),
 ])+'</div>',
 rg('up next',[
  ('Starter modules for the other settings.','A first adventure for Western, Sci-Fi, Modern and Victorian.'),
  ('Expand References.','Flesh out the Players and Stewards references to give more tools for play.'),
  ('Pirate setting.','Golden Age piracy with a hint of the supernatural. Skip the folklore if you&rsquo;re scared.'),
  ('WWII setting.','War stories set in the 1940s.'),
 ]),
 rg('someday',[
  ('More modules.','More in-depth, setting-specific adventures once the starter modules are done.'),
  ('Marketplace.','Either a store that sells directly or links out to third party content.'),
 ]),
])
rhtml=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Brain &amp; Brawn: Roadmap</title><meta name="theme-color" content="#000000">{'' if PUB else '<meta name="robots" content="noindex">'}
<meta name="description" content="{rdsc}"><link rel="canonical" href="{UR}">
<meta property="og:type" content="website"><meta property="og:url" content="{UR}"><meta property="og:title" content="Brain &amp; Brawn: Roadmap"><meta property="og:description" content="{rdsc}"><meta property="og:image" content="https://brainandbrawnrpg.com/icons/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png"><link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">
<style>{CSS.replace('url(fonts/','url(/fonts/')}{CCSS}{RCSS0}</style></head><body><main>
<p class="beta" title="Work in progress"><a href="/roadmap/">beta</a></p>
<a class="back" href="/">&larr; Brain &amp; Brawn</a>
<h1>Roadmap.</h1>
<p class="tag">What we&rsquo;ve got so far and where it&rsquo;s going. Hopefully&hellip;</p>
<div class="dv"><i class="d"></i></div>
{RM}
<p class="note">Got an idea?<br><a href="mailto:joseph@itschefff.com" style="color:#fff">Tell me</a> and I&rsquo;ll think about it.</p>
</main></body></html>"""
os.makedirs(RO+'roadmap',exist_ok=True)
open(RO+'roadmap/index.html','w').write(rhtml)
print('roadmap draft built' if not PUB else 'roadmap PUBLISHED')

print('site built')
