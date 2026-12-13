import json,sys
from playwright.sync_api import sync_playwright
st=json.load(open('/home/claude/bnb/app/fill_state.json'))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':430,'height':900})
    pg.goto('file:///home/claude/bnb/app/index.html'); pg.wait_for_timeout(500)
    for k,v in st.get('fields',{}).items(): pg.fill(f'[data-k="{k}"]',str(v))
    for k in ('name','bg','rep'):
        if k in st: pg.fill(f'[data-k="{k}"]',st[k])
    pg.wait_for_timeout(200)
    pg.screenshot(path='/home/claude/bnb/app/step.png')
    print(pg.evaluate("localStorage.getItem('bnb-character-v3')"))
