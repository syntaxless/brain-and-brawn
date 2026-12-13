import re,sys,json
from playwright.sync_api import sync_playwright
sk=sys.argv[1]; d={'modern':('wm','Modern',('Bebas Neue','Barlow Condensed','Courier Prime',[('Bebas Neue','bebas'),('Barlow Condensed','barlow'),('Courier Prime','courier')])),
'victorian':('wv','Victorian',('Pirata One','Cinzel','IM Fell English',[('Pirata One','pirata'),('Cinzel','cinzel'),('IM Fell English','fellen')]))}[sk]
dr,Ed,(H,L,B,files)=d
t=open('combined/Main.dc.html').read()
j=json.load(open(f'skins/{sk}/skin.json'))
parts=re.split(r'(<svg[^>]*>).*?(</svg>)',t,flags=re.S)
# parts: pre, open1, close1, mid, open2, close2, post
sv=[open(f'{dr}/p-{n}-composite.svg').read() for n in ('sheet','ref')]
inner=[re.search(r'<svg[^>]*>(.*)</svg>',s,re.S).group(1) for s in sv]
out=parts[0]+parts[1]+inner[0]+parts[2]+parts[3]+parts[4]+inner[1]+parts[5]+parts[6]
for a,b in j['sheet_replace']:
    if a not in out: print('MISSING',a)
    out=out.replace(a,b)
out=out.replace('Special Elite',B).replace('IM Fell English SC',L).replace('Trade Winds',H)
if sk=='modern': out=out.replace("font:400 12.5px/1.22 'Courier Prime'","font:400 10.6px/1.2 'Courier Prime'")
out=re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis[^>]*>','',out)
open(f'combined/Main.{sk}.html','w').write(out)
s=out
css=re.search(r'<style>(.*?)</style>',s,re.S).group(1)
body=re.search(r'<x-dc>.*?</helmet>(.*?)</x-dc>',s,re.S).group(1)
ff=''.join(f"@font-face{{font-family:'{n}';src:url(file:///home/claude/bnb/{f}.woff2) format('woff2')}}" for n,f in files)
pr=css+'.pages{display:block}.sheet{page-break-after:always}@page{size:8.5in 11in;margin:0}'
open(f'final-{sk}.html','w').write('<!doctype html><html><head><meta charset="utf-8"><style>'+ff+css+'</style></head><body>'+body+'</body></html>')
open(f'final-print-{sk}.html','w').write('<!doctype html><html><head><meta charset="utf-8"><style>'+ff+pr+'</style></head><body>'+body+'</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1700,'height':1100},device_scale_factor=3.125)
    pg.goto(f'file:///home/claude/bnb/final-{sk}.html'); pg.wait_for_timeout(1500)
    print(pg.evaluate("[...document.querySelectorAll('.bd')].map(e=>[e.scrollHeight,e.clientHeight,e.scrollWidth,e.clientWidth])"))
    pg.locator('#pg-sheet').screenshot(path=f'{sk}-page1.png'); pg.locator('#pg-ref').screenshot(path=f'{sk}-page2.png')
    pg2=b.new_page(); pg2.goto(f'file:///home/claude/bnb/final-print-{sk}.html'); pg2.wait_for_timeout(1500)
    pg2.pdf(path=f'Brain-and-Brawn-{Ed}-Character-Sheet.pdf',width='8.5in',height='11in',print_background=True,prefer_css_page_size=True)
