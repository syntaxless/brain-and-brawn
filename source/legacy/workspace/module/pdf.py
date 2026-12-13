import base64,pypdf
from playwright.sync_api import sync_playwright
f=base64.b64encode(open('/home/claude/bnb/fell.woff2','rb').read()).decode()
foot=f"""<style>@font-face{{font-family:'IM Fell English SC';src:url(data:font/woff2;base64,{f})}}</style><div style="width:100%;box-sizing:border-box;padding:0 0.5in;font:11px 'IM Fell English SC';letter-spacing:.06em;color:#444;display:flex;justify-content:space-between"><span class="pageNumber"></span><span>Brain &amp; Brawn &nbsp;|&nbsp; Module 1: The Sunken Sanctum &nbsp; ©2026 itschefff.ltd</span></div>"""
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(); pg.goto('file:///home/claude/bnb/module/body.html'); pg.wait_for_timeout(800)
    pg.pdf(path='/home/claude/bnb/module/_body.pdf',prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<span></span>',footer_template=foot,margin={'top':'0.5in','bottom':'0.62in','left':'0.5in','right':'0.5in'})
    pg=b.new_page(); pg.goto('file:///home/claude/bnb/module/cover.html'); pg.wait_for_timeout(800)
    pg.pdf(path='/home/claude/bnb/module/_cover.pdf',width='8.5in',height='11in',print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'})
    b.close()
w=pypdf.PdfWriter()
for n in ('_cover.pdf','_body.pdf'):
    for x in pypdf.PdfReader('/home/claude/bnb/module/'+n).pages: w.add_page(x)
w.write('/home/claude/bnb/module/Brain-and-Brawn-Fantasy-Module-1-The-Sunken-Sanctum.pdf')
print(len(w.pages),'pages')
