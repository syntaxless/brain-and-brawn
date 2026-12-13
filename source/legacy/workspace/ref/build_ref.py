import sys,os,html
skin=sys.argv[1]; D=sys.argv[2]      # setting key, docs dir
os.chdir('/home/claude/bnb/'+D)
sys.path.insert(0,'/home/claude/bnb/'+D); sys.path.insert(0,'/home/claude/bnb/ref')
import build                          # skin CSS + helpers
from refdata import DATA
d=DATA[skin]
WIDE=d.get('wide',('Adventure seeds',))
HAVE=os.path.exists('art/refbanner.png')
def tbl(t):
    hd='<tr>'+''.join(f'<th>{h}</th>' for h in t['h'])+'</tr>'
    rows=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in t['rows'])
    return f'<table class="{t["cls"]}">{hd}{rows}</table>'
body='';wide='';L='';R=''
for title,lead,t,*note in d['secs']:
    n=f'<p class="note">{note[0]}</p>' if note else ''
    blk=f'<div class="kt{" wide" if title in WIDE else ""}">{("<h3>"+title+"</h3>") if title else ""}{("<p class=lead>"+lead+"</p>") if lead else ""}{tbl(t)}{n}</div>'
    if title in WIDE: wide+=blk
    elif d['secs'].index((title,lead,t,*note)) in d.get('left',(0,1,2,3)): L+=blk
    else: R+=blk
head=('<div class="qrh">'+('<div class="rbn"><img src="art/refbanner.png"></div><h1>stewards reference</h1>' if HAVE else '<h1>stewards reference</h1>'+build.spot(d['banner'][0],d['banner'][1],'banner'))+f'<p class="intro">{d["intro"]}</p></div>')
extra="<style>.rbn{text-align:center;margin:0 0 3pt}.rbn img{width:5.6in;height:auto;display:block;margin:0 auto}.banner{height:1.05in!important;margin:4pt 0 2pt!important}.rw .kt{margin-top:2pt}.rr{display:grid;grid-template-columns:1fr 1fr;gap:0 .28in;align-items:start;font-size:8.6pt;line-height:1.25}.rr h3{font-size:11.5pt;margin:5pt 0 2pt}.rr p.lead{margin:0 0 3pt;font-size:8.2pt}.rr p.note{margin:-3pt 0 4pt;font-size:8pt}.rr table,.rw table{font-size:7.9pt;margin:2pt 0 4pt}.rr td,.rr th,.rw td,.rw th{padding:1.1pt 4pt}.rw h3{font-size:11.5pt;margin:5pt 0 2pt}.rw p.lead{margin:0 0 3pt;font-size:8.2pt}.rw{font-size:8.6pt;line-height:1.25}.rr .kt{break-inside:avoid}.rw table.dcs td,.rw table.dcs th{text-align:center}.rr table.dcs td,.rr table.dcs th{text-align:center}.rr table.dcs td{font-size:10pt;padding:2pt 4pt}.rw table.dcs td{font-size:10pt;padding:2pt 4pt}.rw .note{margin:-1pt 0 0;font-size:8pt}</style>"
open('ref.html','w').write(build.page(extra+head,'<div class="rr"><div>'+L+'</div><div>'+R+'</div></div><div class="rw">'+wide+'</div>'))
print('ref.html written')
