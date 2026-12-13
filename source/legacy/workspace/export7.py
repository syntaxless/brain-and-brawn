import re
from playwright.sync_api import sync_playwright
s=open('/home/claude/bnb/combined/Main.dc.html').read()
css=re.search(r'<style>(.*?)</style>',s,re.S).group(1)
body=re.search(r'<x-dc>.*?</helmet>(.*?)</x-dc>',s,re.S).group(1)
ff="@font-face{font-family:'Special Elite';src:url(file:///home/claude/bnb/elite.woff2) format('woff2')}@font-face{font-family:'IM Fell English SC';src:url(file:///home/claude/bnb/fell.woff2) format('woff2')}@font-face{font-family:'Trade Winds';src:url(file:///home/claude/bnb/tradewinds.woff2) format('woff2')}"
open('/home/claude/bnb/final.html','w').write('<!doctype html><html><head><meta charset="utf-8"><style>'+ff+css+'</style></head><body>'+body+'</body></html>')
# print version: pages stacked, one per sheet
pr=css+'.pages{display:block}.sheet{page-break-after:always}@page{size:8.5in 11in;margin:0}'
open('/home/claude/bnb/final-print.html','w').write('<!doctype html><html><head><meta charset="utf-8"><style>'+ff+pr+'</style></head><body>'+body+'</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1700,'height':1100},device_scale_factor=3.125)
    pg.goto('file:///home/claude/bnb/final.html'); pg.wait_for_timeout(1500)
    print(pg.evaluate("[...document.querySelectorAll('.bd')].map(e=>[e.scrollHeight,e.clientHeight,e.scrollWidth,e.clientWidth])"))
    pg.locator('#pg-sheet').screenshot(path='/home/claude/bnb/Brain-and-Brawn-page1-sheet.png')
    pg.locator('#pg-ref').screenshot(path='/home/claude/bnb/Brain-and-Brawn-page2-reference.png')
    pg2=b.new_page(); pg2.goto('file:///home/claude/bnb/final-print.html'); pg2.wait_for_timeout(1500)
    pg2.pdf(path='/home/claude/bnb/Brain-and-Brawn-sheet.pdf',width='8.5in',height='11in',print_background=True,prefer_css_page_size=True)
