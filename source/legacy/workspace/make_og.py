import json,re,os
from playwright.sync_api import sync_playwright
R='/home/claude/brain-and-brawn/'
S={'fantasy':('docs','Fantasy','Trade Winds','IM Fell English SC','brain &amp; brawn',''),
'western':('docs-western','Western','Rye','Sancreek','Brain &amp; Brawn','capitalize'),
'scifi':('docs-scifi','Sci-Fi','Orbitron','Rajdhani','Brain &amp; Brawn','uppercase'),
'modern':('docs-modern','Modern','Bebas Neue','Barlow Condensed','Brain &amp; Brawn','uppercase'),
'victorian':('docs-victorian','Victorian','Pirata One','Cinzel','Brain &amp; Brawn','capitalize')}
FF=''.join(f"@font-face{{font-family:'{n}';src:url({R}fonts/{f}.woff2) format('woff2')}}" for n,f in (('Trade Winds','tradewinds'),('IM Fell English SC','fell'),('Rye','rye'),('Sancreek','sancreek'),('Orbitron','orbitron'),('Rajdhani','rajdhani'),('Bebas Neue','bebas'),('Barlow Condensed','barlow'),('Pirata One','pirata'),('Cinzel','cinzel')))
def page(inner): return f"<html><head><meta charset=utf-8><style>{FF}*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;background:#000;color:#fff;overflow:hidden}}</style></head><body>{inner}</body></html>"
pages={}
pages['og-image']=page("<div style=\"height:630px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 90px\"><div style=\"font:400 112px 'Trade Winds';letter-spacing:.02em\">brain &amp; brawn</div><div style=\"font:400 34px 'IM Fell English SC';letter-spacing:.12em;text-transform:uppercase;margin-top:34px;line-height:1.5\">A Rules-Lite, Setting-Agnostic<br>Framework for Chaos and Consequence</div><div style=\"font:400 26px 'IM Fell English SC';margin-top:34px;color:#bbb\">No classes. No levels. One die.</div></div>")
for k,(d,name,hf,lf,title,tf) in S.items():
    ts=f"text-transform:{tf};" if tf else ''
    pages['og-'+k]=page(f"<div style=\"display:flex;height:630px;align-items:center;padding:0 56px;gap:56px\"><div style=\"flex:none;width:518px;height:518px;border:4px solid #fff\"><img src=\"file:///home/claude/bnb/{d}/art/cover.png\" style=\"width:100%;height:100%;object-fit:cover;display:block\"></div><div style=\"flex:1\"><div style=\"font:400 80px/1.05 '{hf}';{ts}\">{title}</div><div style=\"font:400 36px '{lf}';letter-spacing:.2em;text-transform:uppercase;margin:26px 0 22px;color:#fff\">{name} Edition</div><div style=\"border-top:2px solid #fff;width:80px;margin-bottom:22px\"></div><div style=\"font:400 27px/1.4 '{lf}';letter-spacing:.06em;text-transform:uppercase;color:#ddd\">A Rules-Lite, Setting-Agnostic {name} Framework for Chaos and Consequence</div></div></div>")
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); pg=b.new_page(viewport={'width':1200,'height':630})
    for n,h in pages.items():
        open(f'/tmp/{n}.html','w').write(h); pg.goto(f'file:///tmp/{n}.html'); pg.wait_for_timeout(500)
        pg.screenshot(path=R+f'icons/{n}.png')
    b.close()
print('ok')
