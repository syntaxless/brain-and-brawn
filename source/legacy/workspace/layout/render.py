import json,sys
W,H=1056,816
els=json.load(open('els.json'))
def html(mode):
    review=(mode=='review')
    o=[]
    for e in els:
        k=e['kind'];x,y,w,h=e['x'],e['y'],e['w'],e['h'];lb=e.get('label','') if review else ''
        if k=='frame':
            o.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:4px solid #000;box-sizing:border-box"></div>')
            o.append(f'<div style="position:absolute;left:526px;top:20px;width:6px;height:776px;background:#000"></div>')
        elif k=='bar':
            o.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#000;color:#fff;font:italic 700 {13 if h<28 else 20}px/{h}px Arial Narrow,Arial,sans-serif;padding-left:8px;box-sizing:border-box;letter-spacing:.04em">{lb}</div>')
        elif k=='box':
            o.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:2px solid #000;box-sizing:border-box"></div>')
        elif k=='mini':
            o.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:2px solid #000;box-sizing:border-box;font:700 9px/1 Arial,sans-serif;padding:2px 3px;color:#444">{lb}</div>')
        elif k=='glyph':
            o.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;text-align:center;font:700 20px/{h}px Arial">{lb}</div>')
        elif k=='slot':
            o.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:2px solid #000;box-sizing:border-box;background:#fff"></div>')
            if review: o.append(f'<div style="position:absolute;left:{x+6}px;top:{y+20}px;font:700 10px/1 Arial;">{lb}</div>')
            for j,t in enumerate(['BRAIN','BRAWN','GUARD'][:3 if e.get('guard') else 2]):
                bxx=x+w-3*25-4+j*25
                o.append(f'<div style="position:absolute;left:{bxx}px;top:{y+14}px;width:23px;height:20px;border:2px solid #000;box-sizing:border-box"></div>')
                if review: o.append(f'<div style="position:absolute;left:{bxx-2}px;top:{y+4}px;width:27px;text-align:center;font:700 5.5px/1 Arial;color:#444">{t}</div>')
            o.append(f'<div style="position:absolute;left:{x+6}px;top:{y+44}px;width:{w-12}px;border-top:1.5px solid #000"></div>')
            ax,ay=e['anchor']
            ex=x+w if e['side']=='L' else x
            o.append(f'<svg style="position:absolute;left:0;top:0" width="{W}" height="{H}"><line x1="{ex}" y1="{y+27}" x2="{ax}" y2="{ay}" stroke="#000" stroke-width="1.5"/><circle cx="{ax}" cy="{ay}" r="3" fill="#000"/></svg>'.replace('{W}','1056').replace('{H}','816'))
        elif k=='silhouette':
            o.append('<svg style="position:absolute;left:174px;top:200px" width="200" height="240" viewBox="0 0 200 240"><g fill="#dcdcdc" stroke="#999" stroke-width="2"><ellipse cx="100" cy="24" rx="19" ry="23"/><path d="M80 50 L120 50 L150 62 L176 128 L160 134 L142 92 L140 150 L132 236 L108 236 L100 160 L92 236 L68 236 L60 150 L58 92 L40 134 L24 128 L50 62 Z"/></g></svg>')
        elif k=='line':
            o.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;border-top:1.5px solid #000"></div>')
            if review: o.append(f'<div style="position:absolute;left:{x+1}px;top:{y-13}px;font:9px/1 Arial;color:#555">{lb}</div>')
        elif k=='dline':
            o.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;border-top:1.5px dashed #000"></div>')
            if review: o.append(f'<div style="position:absolute;left:{x+1}px;top:{y-13}px;font:9px/1 Arial;color:#555">{lb}</div>')
        elif k=='pips':
            for r in range(2):
                for c in range(10):
                    o.append(f'<div style="position:absolute;left:{x+c*22.6:.1f}px;top:{y+r*17}px;width:14px;height:14px;border:1.8px solid #000;border-radius:50%;box-sizing:border-box"></div>')
    return '<!doctype html><html><body style="margin:0;background:#fff"><div style="position:relative;width:1056px;height:816px;background:#fff">'+''.join(o)+'</div></body></html>'
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for m in ('review','guide'):
        open(f'{m}.html','w').write(html(m))
        pg=b.new_page(viewport={'width':1056,'height':816},device_scale_factor=2)
        pg.goto(f'file:///home/claude/bnb/layout/{m}.html');pg.wait_for_timeout(300)
        pg.screenshot(path=f'wireframe-{m}.png')
