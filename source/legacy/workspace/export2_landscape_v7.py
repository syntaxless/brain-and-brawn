import re
from playwright.sync_api import sync_playwright
s=open('/home/claude/bnb/project/Main.dc.html').read()
css=re.search(r'<style>(.*?)</style>',s,re.S).group(1)
body=re.search(r'<x-dc>.*?</helmet>(.*?)</x-dc>',s,re.S).group(1)
body=body.replace('src="/home/claude/bnb/art.png"','src="file:///home/claude/bnb/art.png"')
ff="@font-face{font-family:'Special Elite';src:url(file:///home/claude/bnb/elite.woff2) format('woff2')}@font-face{font-family:'IM Fell English SC';src:url(file:///home/claude/bnb/fell.woff2) format('woff2')}@font-face{font-family:'Pirata One';src:url(file:///home/claude/bnb/pirata.woff2) format('woff2')}"
open('/home/claude/bnb/final.html','w').write('<!doctype html><html><head><meta charset="utf-8"><style>'+ff+css+'</style></head><body>'+body+'</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1536,'height':1187},device_scale_factor=2)
    pg.goto('file:///home/claude/bnb/final.html'); pg.wait_for_timeout(1500)
    print(pg.evaluate("[...document.querySelectorAll('.bd')].map(e=>[e.scrollHeight,e.clientHeight])")); pg.screenshot(path='/home/claude/bnb/Brain-and-Brawn-sheet.png')
    pg.pdf(path='/home/claude/bnb/Brain-and-Brawn-sheet.pdf',width='1536px',height='1187px',print_background=True,page_ranges='1')
