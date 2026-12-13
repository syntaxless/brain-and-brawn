import re,collections
from playwright.sync_api import sync_playwright
from geom import *
PT=0.75
for pg in ('sheet','ref'):
    fr=open(f'p-{pg}-frames-plain.svg').read(); ov=open(f'p-{pg}-overlay.svg').read()
    rects=[tuple(float(v) for v in m) for m in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',fr)]
    rects=[r for r in rects if r[2]<W-5]
    x0=min(r[0] for r in rects); x1=max(r[0]+r[2] for r in rects); y0=min(r[1] for r in rects); y1=max(r[1]+r[3] for r in rects)
    print(f"\n=== PAGE {pg}: {len(rects)} frames. MARGINS in: L {x0/96:.3f} R {(W-x1)/96:.3f} T {y0/96:.3f} B {(H-y1)/96:.3f}")
    gx=collections.Counter(); gy=collections.Counter()
    for i,a in enumerate(rects):
        for b in rects[i+1:]:
            if min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1])>3:
                g=round(max(b[0]-(a[0]+a[2]),a[0]-(b[0]+b[2])),1)
                if 0<=g<40: gx[g]+=1
            if min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0])>3:
                g=round(max(b[1]-(a[1]+a[3]),a[1]-(b[1]+b[3])),1)
                if 0<=g<40: gy[g]+=1
    print(" horiz gaps:",dict(sorted(gx.items()))," vert gaps:",dict(sorted(gy.items())))
    sz=collections.defaultdict(list)
    for m in re.finditer(r'font-family="([^,]+),[^"]*" font-size="([\d.]+)"[^>]*>([^<]*)</text>',ov): sz[float(m.group(2))].append(m.group(3)[:20])
    for k in sorted(sz): print(f"  text {k}px = {k*PT:.1f}pt x{len(sz[k])} e.g. {sz[k][0]!r}")
    lines=[(float(a),float(b),float(c),float(d)) for a,b,c,d in re.findall(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"',ov)]
    cols=collections.defaultdict(list)
    for l in lines:
        if abs(l[1]-l[3])<.01 and l[2]-l[0]>100: cols[(round(l[0]),round(l[2]))].append(l[1])
    for k,ys in sorted(cols.items()):
        ys=sorted(ys)
        if len(ys)>2:
            d=[round(b-a,1) for a,b in zip(ys,ys[1:])]; print(f"  writing lines x{k}: {len(ys)}, min pitch {min(d)/96*25.4:.1f}mm")
with sync_playwright() as p:
    b=p.chromium.launch(); pgx=b.new_page(viewport={'width':W,'height':H})
    for pg in ('sheet','ref'):
        pgx.goto(f'file:///home/claude/bnb/p-{pg}-composite-plain.svg'); pgx.wait_for_timeout(700)
        res=pgx.evaluate("""()=>{const T=[...document.querySelectorAll('text')].map(t=>{const b=t.getBBox();return {s:t.textContent,x:b.x,y:b.y,w:b.width,h:b.height}});
          const Rr=[...document.querySelectorAll('rect')].map(r=>({x:+r.getAttribute('x'),y:+r.getAttribute('y'),w:+r.getAttribute('width'),h:+r.getAttribute('height')})).filter(r=>r.w<800);return {T,Rr}}""")
        T=res['T'];Rr=res['Rr'];c=[];bad=[]
        for i,a in enumerate(T):
            for d in T[i+1:]:
                if a['x']<d['x']+d['w']-.5 and d['x']<a['x']+a['w']-.5 and a['y']<d['y']+d['h']-1.2 and d['y']<a['y']+a['h']-1.2: c.append((a['s'],d['s']))
        for t in T:
            cont=[r for r in Rr if r['x']-.5<=t['x']+t['w']/2<=r['x']+r['w']+.5 and r['y']<=t['y']+t['h']/2<=r['y']+r['h'] and r['w']>t['w']*.5]
            if cont:
                r=min(cont,key=lambda r:r['w']*r['h'])
                if t['x']<r['x']-.3 or t['x']+t['w']>r['x']+r['w']+.3: bad.append(t['s'])
        print(f"{pg}: collisions {c or 'none'}; spills {bad or 'none'}")
    b.close()
