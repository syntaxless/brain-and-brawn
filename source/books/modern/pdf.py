import os
HERE=os.path.dirname(os.path.abspath(__file__))
FONTS=os.path.join(HERE,'..','..','..','fonts')
OUT=os.environ.get('BNB_OUT',os.path.join(HERE,'_out'))
os.makedirs(OUT,exist_ok=True)
from playwright.sync_api import sync_playwright
import sys
import json
REV=lambda t:(lambda d:f'Revised {d}' if d else '')(json.loads(os.environ.get('BNB_REVISED','{}')).get(t,''))
FOOT=lambda t:f"""<div style="width:100%;box-sizing:border-box;padding:0 0.5in;font:11px 'Barlow Condensed';letter-spacing:.06em;color:#444;display:flex;justify-content:space-between"><span class="pageNumber"></span><span>Brain &amp; Brawn: Modern &nbsp;|&nbsp; {t} &nbsp;|&nbsp; {REV(t)} &nbsp; ©2026 itschefff.ltd</span></div>"""
import base64
f=base64.b64encode(open(os.path.join(FONTS,'barlow.woff2'),'rb').read()).decode()
def foot(t): return f"<style>@font-face{{font-family:'Barlow Condensed';src:url(data:font/woff2;base64,{f})}}</style>"+FOOT(t)
FIX="""()=>{
function lastPct(e){const r=document.createRange();r.selectNodeContents(e);const rs=[...r.getClientRects()].filter(x=>x.width>1);const L={};rs.forEach(x=>{const k=Math.round(x.top/4);L[k]=L[k]||{l:1e9,r:0};L[k].l=Math.min(L[k].l,x.left);L[k].r=Math.max(L[k].r,x.right)});const ks=Object.keys(L).map(Number).sort((a,b)=>a-b);if(ks.length<2)return 1;const full=Math.max(...ks.map(k=>L[k].r-L[k].l));return (L[ks[ks.length-1]].r-L[ks[ks.length-1]].l)/full}
let n=0;for(const e of document.querySelectorAll('p,li')){if(e.closest('table'))continue;if(lastPct(e)>=0.25)continue;
 for(const v of [-0.012,-0.02,-0.03,0.012,0.02,0.03,0.04]){e.style.letterSpacing=v+'em';if(lastPct(e)>=0.25){n++;break}e.style.letterSpacing=''}}
return n}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,t,out in (('rules','Rules','_rules_body.pdf'),('qr','Players Reference','Brain-and-Brawn-Modern-Players-Reference.pdf')):
        pg=b.new_page(); pg.goto(f'file://{HERE}/{n}.html'); pg.wait_for_timeout(800); print(n,'fixed',pg.evaluate(FIX))
        pg.pdf(path=OUT+'/'+out,prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<span></span>',footer_template=foot(t),margin={'top':'0.5in','bottom':'0.62in','left':'0.5in','right':'0.5in'})
    pg=b.new_page(); pg.goto('file://'+HERE+'/cover.html'); pg.wait_for_timeout(800)
    pg.pdf(path=OUT+'/_cover.pdf',width='8.5in',height='11in',print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'})
    b.close()
import pypdf
w=pypdf.PdfWriter()
for f in ('_cover.pdf','_rules_body.pdf'):
    for pgx in pypdf.PdfReader(OUT+'/'+f).pages: w.add_page(pgx)
w.write(OUT+'/Brain-and-Brawn-Modern-Rules.pdf')
