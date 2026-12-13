import re,sys,markdown
L=open('/home/claude/bnb/docs/build.py').read().split('\n')
g={}
exec('\n'.join(L[0:83]).replace('import conv,base64,sys','import base64'),g)            # b64, FACE, CSS
exec(L[135],g)                         # STYLE
exec('\n'.join(L[242:251]),g)          # CVCSS
FACE,CSS,STYLE,CVCSS=g['FACE'],g['CSS'],g['STYLE'],g['CVCSS']
def _dg(h):
    def fix(m):
        inner=re.sub(r'>([^<]*)<',lambda t:'>'+re.sub(r'(\d+)',r'<span class="dg">\1</span>',t.group(1))+'<',m.group(2)) if '<' in m.group(2) else re.sub(r'(?<![&#\w])(\d+)',r'<span class="dg">\1</span>',m.group(2))
        return m.group(1)+inner+m.group(3)
    return re.sub(r'(<(?:b|strong|th)[^>]*>)(.*?)(</(?:b|strong|th)>)',fix,h,flags=re.S)
md=lambda s:markdown.markdown(s,extensions=['tables'])
src=open('sunken-place.md').read()
ART={'Map of the delve':'map','Tollbrook':'tollbrook','Market street':'market-street','The rim':'the-rim','The Flooded Hall':'flooded-hall','The Chained Chamber':'chained-chamber','The Sunken Chapel':'sunken-chapel','The Drowned Crossing':'drowned-crossing','The Shrine':'shrine','Coin, seal, and bells':'coin-seal-bells'}
def ARTIMG(label,prompt):
    if label in ART: return f'<div class="artimg{" xs" if label=="The Shrine" else (" sm" if label in("The Chained Chamber","The Sunken Chapel") else (" xxs" if label=="Coin, seal, and bells" else ""))}"><img src="art/{ART[label]}.png"></div>'
    return f'<div class="ph artslot"><span class="lb">Art: {label}</span><span class="pr"><b>GPT prompt:</b> {prompt} {STYLE}</span></div>'
def npc(t):
    lines=t.strip().split('\n'); head=lines[0]
    mm=re.match(r'\*\*(.*?)\.\*\*\s*(.*)',head)
    name,desc=mm.group(1),mm.group(2)
    if name.startswith('Reeve '): name,title='Maren Ashby','the Reeve'
    else: name,title=name.split(', ',1)
    title=title[0].upper()+title[1:]
    rows=''
    for l in lines[1:]:
        l=l.strip()
        if not l.startswith('- '): continue
        k,v=l[2:].split(': ',1)
        v=v[0].upper()+v[1:]; v=re.sub(r'\*(.+?)\*',r'<i>\1</i>',v)
        rows+=f'<div class="r"><b>{k}</b> {v}</div>'
    return f'<div class="npc"><div class="nh"><span class="nn">{name}</span><span class="nt">{title}</span></div><div class="nd">{md(desc)[3:-4]}</div>{rows}</div>'
pat=re.compile(r':::(read|steward|npc)(?: ([^\n]*))?\n(.*?)\n:::|\[\[ART\|(.*?)\|(.*?)\]\]',re.S)
def render(src):
    out=[];pos=0;npcs=[]
    def flush():
        if npcs: out.append('<div class="npcs">'+''.join(npcs)+'</div>'); npcs.clear()
    def plain(t):
        t=t.strip()
        if t: flush(); out.append(md(t))
    for m in pat.finditer(src):
        pre=src[pos:m.start()]
        if not(m.group(1)=='npc' and not pre.strip()): plain(pre)
        pos=m.end()
        if m.group(1)=='npc': npcs.append(npc(m.group(3))); continue
        flush()
        if m.group(1)=='read': out.append('<div class="read"><div class="lab">Read aloud</div>'+md(m.group(3))+'</div>')
        elif m.group(1)=='steward': out.append('<div class="stew"><div class="lab">'+('Steward Notes: '+m.group(2) if m.group(2) else 'For the Steward')+'</div>'+md(m.group(3))+'</div>')
        else: out.append(ARTIMG(m.group(4),m.group(5)))
        #<span class="lb">Art: {m.group(4)}</span><span class="pr"><b>GPT prompt:</b> {m.group(5)} {STYLE}</span></div>')
    plain(src[pos:]); flush()
    return '\n'.join(out)
two=re.compile(r'@@two\n(.*?)\n@@\|\n(.*?)\n@@end\n',re.S)
def withtwo(src):
    parts=[];p0=0
    for m in two.finditer(src):
        parts.append(render(src[p0:m.start()])); parts.append('<div class="two"><div>'+render(m.group(1))+'</div><div>'+render(m.group(2))+'</div></div>'); p0=m.end()
    parts.append(render(src[p0:]))
    return '\n'.join(parts)
area=re.compile(r'@@area\n(.*?)\n@@endarea\n',re.S)
parts=[];p0=0
for m in area.finditer(src):
    parts.append(withtwo(src[p0:m.start()])); parts.append('<div class="area">'+withtwo(m.group(1))+'</div>'); p0=m.end()
parts.append(withtwo(src[p0:]))
out=parts
body=_dg('\n'.join(out))
EXTRA="""
.npc .nh{background:#000;color:#fff;font:400 9.6pt/1.1 'IM Fell English SC',serif;letter-spacing:.06em;text-transform:uppercase;padding:3.5pt 7pt 2.5pt}
.npc .nh{white-space:nowrap}.npc .nh .nn{font-weight:700;font-size:9.6pt;margin-right:5pt}.npc .nh .nt{font:italic 400 7.6pt 'Special Elite',monospace;text-transform:none;letter-spacing:0;color:#ddd}
.npc .nd{padding:5pt 8pt 5pt;font-style:italic;background:#e6e6e6;border-bottom:.8pt solid #999;margin:0 0 5pt}
.npc .r{padding:2pt 8pt;margin:0 0 6pt;line-height:1.35}.npc .r:nth-of-type(even){background:#f2f2f2}
.npc .r b{font-size:8.2pt;letter-spacing:.08em;text-transform:uppercase;margin-right:3pt}
.npc{padding-bottom:5pt!important;margin-bottom:12pt!important}

.read{border:1.6pt solid #000;border-left:7pt solid #000;padding:5pt 9pt 5pt;margin:7pt 0 9pt;break-inside:avoid;background:#e6e6e6}
.read p{font-style:italic;margin:0}
.stew{break-inside:avoid;background:#fff;border:1.6pt solid #000;padding:4pt 9pt 5pt;margin:7pt 0 9pt}
.stew ul{break-inside:auto;margin:0;padding-left:14pt}.stew li{margin-bottom:3pt;break-inside:avoid}.stew p{margin:0 0 4pt}
.lab{font:400 10pt 'IM Fell English SC',serif;letter-spacing:.1em;text-transform:uppercase;margin:0 0 3pt;padding-bottom:1.5pt;border-bottom:1pt solid #000}
.npcs{column-count:2;column-gap:.22in;margin:4pt 0 8pt}
.npc{padding:0!important;break-inside:avoid;border:1pt solid #000;padding:3pt 7pt 3pt;margin:0 0 6pt;font-size:8.6pt;line-height:1.25;background:#fff}
.npc .r:last-child{margin-bottom:0!important;padding-bottom:4pt}.npc p{margin:0 0 2pt}.npc ul{margin:0;padding-left:12pt;break-inside:avoid}.npc li{margin-bottom:0}
.artslot{height:1.55in;margin:6pt 0 9pt;break-inside:avoid}
.dg{font-family:"Special Elite",monospace!important;font-weight:400;letter-spacing:0;text-transform:none}
h2{break-after:avoid}h2+.read,h2+p{break-before:avoid}
p:has(>strong:only-child),p:has(+table),p:has(+ul),p:has(+.npcs),h3{break-after:avoid}
.artslot{height:1.35in}.artimg{margin:6pt 0 9pt;break-inside:avoid}.artimg img{display:block;width:100%;height:auto}.artimg.sm img{width:96%;margin:0 auto}.artimg.xs img{width:72%;margin:0 auto}.artimg.xxs img{width:100%;margin:0 auto}
.area{break-inside:avoid}.two{display:grid;grid-template-columns:1fr 1fr;gap:.22in;align-items:start;break-inside:avoid;margin:4pt 0 8pt}.two>div{min-width:0}.two .stew{margin:0}.two h3{margin-top:0}.two table{font-size:7.8pt;margin:3pt 0 6pt}.two th,.two td{padding:2pt 3pt}.two p{margin:0 0 4pt}.two ul{margin:0 0 5pt}.two>div>*:first-child{margin-top:0}
"""
open('body.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}p,li{{text-wrap:pretty}}{EXTRA}</style>{body}')
cover='<div class="cv"><div style="display:flex;justify-content:space-between;align-items:baseline;margin:0 0 8pt;font:400 14pt \'Special Elite\',monospace;letter-spacing:.02em;white-space:nowrap;color:#fff"><span style="flex:1;text-align:left">Brain &amp; Brawn</span><span style="flex:1;text-align:center">Fantasy &middot; Module <span class="dg">1</span></span><span style="flex:1;text-align:right">New Players</span></div><div class="cvt"><span>the sunken sanctum</span></div><div class="ph art cva"><img src="art/cover-square.png"></div><div class="cvu" style="margin:0;color:#fff;font-size:14pt;letter-spacing:.02em;white-space:nowrap">A starter adventure for 3&ndash;5 players, played over about two sessions</div><div class="cvu" style="margin-top:26pt;font-size:11.5pt;color:#ccc">Revised {UPD}</div><div class="cvf dg" style="margin-top:34pt">&copy;2026 itschefff.ltd</div></div>'
FITJS="<script>document.fonts.ready.then(function(){var t=document.querySelector('.cvt'),s=t.querySelector('span'),f=56,max=t.clientWidth-2*54*1.3333;while(s.getBoundingClientRect().width>max&&f>24){f-=1;t.style.fontSize=f+'pt'}})</script>"
import datetime,zoneinfo
_d=datetime.datetime.now(zoneinfo.ZoneInfo('America/Los_Angeles'))
_m=_d.strftime('%B'); UPD=(_m if len(_m)<=4 else _d.strftime('%b')+'.')+' '+str(_d.day)+_d.strftime(', %Y')
cover=cover.replace('{UPD}',UPD)
open('cover.html','w').write(f'<!doctype html><meta charset=utf-8><style>{FACE}{CVCSS}.cva.art img{{object-fit:contain!important;background:#fff}}.cvu{{text-align:center;font:400 9.5pt "Special Elite",monospace;color:#bbb;margin-top:20pt}}.dg{{font-family:"Special Elite",monospace!important;letter-spacing:0}}.cvt{{padding-left:54pt!important;padding-right:54pt!important}}</style>{cover}'+FITJS)
