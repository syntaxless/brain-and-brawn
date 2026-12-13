import json
from playwright.sync_api import sync_playwright
C=json.load(open('/home/claude/bnb/app/char.json'))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':430,'height':900})
    pg.goto('file:///home/claude/bnb/app/index.html'); pg.add_style_tag(content="@font-face{font-family:'Caveat';src:url(file:///home/claude/bnb/caveat.woff2) format('woff2');font-weight:600}@font-face{font-family:'Special Elite';src:url(file:///home/claude/bnb/elite.woff2) format('woff2')}@font-face{font-family:'IM Fell English SC';src:url(file:///home/claude/bnb/fell.woff2) format('woff2')}@font-face{font-family:'Pirata One';src:url(file:///home/claude/bnb/pirata.woff2) format('woff2')}"); pg.evaluate("document.fonts.load('600 21px Caveat')"); pg.wait_for_timeout(1500)
    pg.evaluate("c=>{const s=JSON.parse(localStorage.getItem('bnb-character-v3')||'null')||null;localStorage.setItem('bnb-character-v3',JSON.stringify(c))}",C)
    pg.reload(); pg.wait_for_timeout(500)
    out=pg.evaluate("localStorage.getItem('bnb-character-v3')")
    open('/home/claude/bnb/app/char_export.json','w').write(out)
    pg.screenshot(path='/home/claude/bnb/app/step_top2.png')
    pg.screenshot(path='/home/claude/bnb/app/step_full2.png',full_page=True)
