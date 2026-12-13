import re
from playwright.sync_api import sync_playwright
s=open('/home/claude/bnb/project/Main.dc.html').read()
css=re.search(r'<style>(.*?)</style>',s,re.S).group(1)
body=re.search(r'<x-dc>.*?</helmet>(.*?)</x-dc>',s,re.S).group(1)
body=body.replace('src="/home/claude/bnb/art.png"','src="file:///home/claude/bnb/art.png"')
open('/home/claude/bnb/prev.html','w').write('<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+body+'</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1536,'height':1187})
    pg.goto('file:///home/claude/bnb/prev.html'); pg.wait_for_timeout(1200)
    pg.screenshot(path='/home/claude/bnb/prev.png')
    # overflow check
    print(pg.evaluate("""[...document.querySelectorAll('.bd')].map(e=>[e.scrollHeight,e.clientHeight])"""))
