import json
from playwright.sync_api import sync_playwright
C=json.load(open('/home/claude/bnb/app/char.json'))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':430,'height':900})
    pg.goto('file:///home/claude/bnb/app/index.html'); pg.wait_for_timeout(400)
    pg.evaluate("c=>{const s=JSON.parse(localStorage.getItem('bnb-character-v3')||'null')||null;localStorage.setItem('bnb-character-v3',JSON.stringify(c))}",C)
    pg.reload(); pg.wait_for_timeout(500)
    out=pg.evaluate("localStorage.getItem('bnb-character-v3')")
    open('/home/claude/bnb/app/char_export.json','w').write(out)
    pg.screenshot(path='/home/claude/bnb/app/step_top.png')
    pg.screenshot(path='/home/claude/bnb/app/step_full.png',full_page=True)
