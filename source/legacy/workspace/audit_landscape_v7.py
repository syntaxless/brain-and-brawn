import re,collections
W,H=1056,816
PT=792/W           # pt per wire px (letter landscape 11in wide)
fr=open('layer-frames.svg').read(); ov=open('layer-overlay-wire.svg').read()
rects=[tuple(float(v) for v in m) for m in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',fr)]
rects=[r for r in rects if r[2]<W-5]
print("PANELS:",len(rects))
# page margins
x0=min(r[0] for r in rects); x1=max(r[0]+r[2] for r in rects); y0=min(r[1] for r in rects); y1=max(r[1]+r[3] for r in rects)
print(f"MARGINS (in): left {x0/96:.3f}  right {(W-x1)/96:.3f}  top {y0/96:.3f}  bottom {(H-y1)/96:.3f}   (printers usually need >= 0.17-0.25)")
# gaps
gx=collections.Counter(); gy=collections.Counter(); ex=[]
for i,a in enumerate(rects):
    for b in rects[i+1:]:
        ya=max(a[1],b[1]); yb=min(a[1]+a[3],b[1]+b[3])
        if yb-ya>3:
            g=round(max(b[0]-(a[0]+a[2]),a[0]-(b[0]+b[2])),1)
            if 0<=g<40: gx[g]+=1
        xa=max(a[0],b[0]); xb=min(a[0]+a[2],b[0]+b[2])
        if xb-xa>3:
            g=round(max(b[1]-(a[1]+a[3]),a[1]-(b[1]+b[3])),1)
            if 0<=g<40: gy[g]+=1
print("HORIZONTAL GAPS between neighbouring panels (value: count):",dict(sorted(gx.items())))
print("VERTICAL GAPS between neighbouring panels (value: count):",dict(sorted(gy.items())))
# text sizes in wireframe (pt when printed on letter)
sz=collections.defaultdict(list)
for m in re.finditer(r'font-family="([^,]+),[^"]*" font-size="([\d.]+)"[^>]*>([^<]*)</text>',ov):
    sz[float(m.group(2))].append((m.group(1),m.group(3)[:24]))
print("\nWIREFRAME TEXT SIZES (px -> printed pt):")
for k in sorted(sz): print(f"  {k:>5}px = {k*PT:5.1f}pt  x{len(sz[k]):<3} e.g. {sz[k][0][1]!r} ({sz[k][0][0]})")
# board html sizes
BPT=792/1536
print("\nSHEET COPY SIZES (board px -> pt):")
for n,v in (("panel body",13.6),("tables",13.0)): print(f"  {n}: {v}px = {v*BPT:.1f}pt")
# rule pitches
lines=[(float(a),float(b),float(c),float(d)) for a,b,c,d in re.findall(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"',ov) if a==c or b==d]
hl=[l for l in lines if abs(l[1]-l[3])<0.01 and l[2]-l[0]>100]
cols=collections.defaultdict(list)
for l in hl: cols[(round(l[0]),round(l[2]))].append(l[1])
print("\nWRITING-LINE PITCH (px -> mm), minimum comfortable handwriting ~6-7mm:")
for k,ys in sorted(cols.items()):
    ys=sorted(ys)
    if len(ys)>2:
        d=[round(b-a,1) for a,b in zip(ys,ys[1:])]
        print(f"  x{k}: {len(ys)} lines, pitch {sorted(set(d))} px = {min(d)/96*25.4:.1f}mm (smallest)")

# ---- automated collision check: render SVG, measure every text box
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1056,'height':816})
    pg.goto('file:///home/claude/bnb/layer-composite.svg'); pg.wait_for_timeout(900)
    res=pg.evaluate("""()=>{
      const T=[...document.querySelectorAll('text')].map(t=>{const b=t.getBBox();return {s:t.textContent,x:b.x,y:b.y,w:b.width,h:b.height}});
      const Rr=[...document.querySelectorAll('rect')].map(r=>({x:+r.getAttribute('x'),y:+r.getAttribute('y'),w:+r.getAttribute('width'),h:+r.getAttribute('height')})).filter(r=>r.w<1000);
      return {T,Rr}}""")
    b.close()
T=res['T']; Rr=res['Rr']
ov=[]
for i,a in enumerate(T):
    for c in T[i+1:]:
        if a['x']<c['x']+c['w']-0.5 and c['x']<a['x']+a['w']-0.5 and a['y']<c['y']+c['h']-1.2 and c['y']<a['y']+a['h']-1.2:
            ov.append((a['s'],c['s']))
print("\nTEXT-ON-TEXT COLLISIONS:",ov if ov else "none")
bad=[]
for t in T:
    cont=[r for r in Rr if r['x']-0.5<=t['x']+t['w']/2<=r['x']+r['w']+0.5 and r['y']<=t['y']+t['h']/2<=r['y']+r['h'] and r['w']>t['w']*0.5]
    if not cont: continue
    r=min(cont,key=lambda r:r['w']*r['h'])
    if t['x']<r['x']-0.3 or t['x']+t['w']>r['x']+r['w']+0.3: bad.append((t['s'],round(t['x']+t['w']-(r['x']+r['w']),1)))
print("TEXT SPILLING OUT OF ITS BOX:",bad if bad else "none")
