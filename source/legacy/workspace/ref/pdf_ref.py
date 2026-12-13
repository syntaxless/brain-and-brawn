import sys,os,base64
from playwright.sync_api import sync_playwright
D=sys.argv[1]; out=sys.argv[2]
os.chdir('/home/claude/bnb/'+D)
f=base64.b64encode(open('/home/claude/bnb/fell.woff2','rb').read()).decode() if D!='docs-modern' else None
sys.path.insert(0,'/home/claude/bnb/'+D)
src=open('pdf.py').read()
# reuse the skin's own footer (fonts differ per skin)
ns={}
exec(src.split('with sync_playwright()')[0],ns)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto(f'file:///home/claude/bnb/{D}/ref.html'); pg.wait_for_timeout(1000)
    print('overflow check pages:',end=' ')
    import pypdf
    z=pg.evaluate("parseFloat(getComputedStyle(document.body).zoom)||1")
    for _ in range(25):
        pg.evaluate(f"document.body.style.zoom='{z}'")
        pg.pdf(path=out,prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<span></span>',footer_template=ns['foot']('Stewards Reference'),margin={'top':'0.5in','bottom':'0.62in','left':'0.5in','right':'0.5in'})
        if len(pypdf.PdfReader(out).pages)==1: break
        z=round(z-0.02,3)
    print('zoom',z)
    b.close()
