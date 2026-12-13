import re
from playwright.sync_api import sync_playwright
from PIL import Image
s=open('project/Main.dc.html').read()
css=re.search(r'<style>(.*?)</style>',s,re.S).group(1)
body=re.search(r'<x-dc>.*?</helmet>(.*?)</x-dc>',s,re.S).group(1)
ff="@font-face{font-family:'Special Elite';src:url(file:///home/claude/bnb/elite.woff2) format('woff2')}@font-face{font-family:'IM Fell English SC';src:url(file:///home/claude/bnb/fell.woff2) format('woff2')}@font-face{font-family:'Trade Winds';src:url(file:///home/claude/bnb/tradewinds.woff2) format('woff2')}"
# overlay html: swap each page's composite svg for the overlay-only svg, transparent bg
def inner(f): return open(f).read().split('</style>',1)[1].rsplit('</svg>',1)[0]
for n in ('sheet','ref'):
    c=inner(f'p-{n}-composite.svg').replace('<rect width="816" height="1056" fill="#fff"/>','')
    # composite inner begins after style; rebuild with overlay-only
    ovs=inner(f'p-{n}-overlay.svg')
    body=body.replace(c,ovs) if c in body else body
body=body.replace('background:#fff;overflow:hidden','background:transparent;overflow:hidden')
open('overlay7.html','w').write('<!doctype html><html><head><meta charset="utf-8"><style>html,body{background:transparent}'+ff+css+'</style></head><body>'+body+'</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1700,'height':1100},device_scale_factor=3.125)
    pg.goto('file:///home/claude/bnb/overlay7.html'); pg.wait_for_timeout(1500)
    pg.locator('#pg-sheet').screenshot(path='page1-sheet-overlay.png',omit_background=True)
    pg.locator('#pg-ref').screenshot(path='page2-reference-overlay.png',omit_background=True)
    pg=b.new_page(viewport={'width':816,'height':1056},device_scale_factor=3.125)
    for n,name in (('sheet','page1-sheet-frames'),('ref','page2-reference-frames')):
        pg.goto(f'file:///home/claude/bnb/p-{n}-frames.svg'); pg.wait_for_timeout(700); pg.screenshot(path=name+'.png')
    b.close()
for a,bn in (('page1-sheet','sheet'),('page2-reference','ref')):
    f=Image.open(a+'-frames.png').convert('RGBA'); o=Image.open(a+'-overlay.png').convert('RGBA')
    print(a,f.size,o.size)
    Image.alpha_composite(f,o).convert('RGB').save(a+'-stacked-check.png')
