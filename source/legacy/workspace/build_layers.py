import re,subprocess
from playwright.sync_api import sync_playwright
from PIL import Image
g=open('gen_sheet2.py').read()
g=g.replace("/home/claude/bnb/project/Main.dc.html","/home/claude/bnb/Overlay.dc.html").replace("layer-composite.svg","layer-overlay-wire.svg").replace("svg.split('fill=\"#fff\"/>',1)[1].rsplit('</svg>',1)[0].replace('fill=\"#eee\"','fill=\"#fff\"')","svg.split('</style>',1)[1].rsplit('</svg>',1)[0]")
open('gen_overlay.py','w').write(g)
subprocess.run(['python3','gen_overlay.py'],check=True,capture_output=True)
s=open('Overlay.dc.html').read()
css=re.search(r'<style>(.*?)</style>',s,re.S).group(1)
body=re.search(r'<x-dc>.*?</helmet>(.*?)</x-dc>',s,re.S).group(1).replace('background:#fff;overflow:hidden','background:transparent;overflow:hidden')
ff="@font-face{font-family:'Special Elite';src:url(file:///home/claude/bnb/elite.woff2) format('woff2')}@font-face{font-family:'IM Fell English SC';src:url(file:///home/claude/bnb/fell.woff2) format('woff2')}@font-face{font-family:'Pirata One';src:url(file:///home/claude/bnb/pirata.woff2) format('woff2')}"
open('overlay.html','w').write('<!doctype html><html><head><meta charset="utf-8"><style>html,body{background:transparent}'+ff+css+'</style></head><body>'+body+'</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1536,'height':1187},device_scale_factor=2)
    pg.goto('file:///home/claude/bnb/overlay.html'); pg.wait_for_timeout(1500)
    pg.screenshot(path='layer-overlay.png',omit_background=True); b.close()
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1056,'height':816},device_scale_factor=2.909)
    for n in ('frames','composite'):
        pg.goto(f'file:///home/claude/bnb/layer-{n}.svg'); pg.wait_for_timeout(800); pg.screenshot(path=f'layer-{n}.png')
    b.close()
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1056,'height':816},device_scale_factor=2)
    pg.goto('file:///home/claude/bnb/wireframe-sheet-v7.svg'); pg.wait_for_timeout(800)
    pg.screenshot(path='wireframe-sheet-v7.png'); pg.pdf(path='wireframe-sheet-v7.pdf',width='1056px',height='816px',print_background=True); b.close()
f=Image.open('layer-frames.png').convert('RGBA'); o=Image.open('layer-overlay.png').convert('RGBA')
Image.alpha_composite(f,o).convert('RGB').save('layer-composite-check.png')
