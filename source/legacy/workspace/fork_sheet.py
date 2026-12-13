import sys,re
sk=sys.argv[1]
S=open('ws/wire8s.py').read()
cfg={'modern':dict(head='Bebas Neue',lab='Barlow Condensed',body='Courier Prime',files=[('Bebas Neue','bebas'),('Barlow Condensed','barlow'),('Courier Prime','courier')],tx="t.upper().replace('&AMP;','&amp;')",ed='Modern',fs='fs*0.95',ls='1.8'),
'victorian':dict(head='Pirata One',lab='Cinzel',body='IM Fell English',files=[('Pirata One','pirata'),('Cinzel','cinzel'),('IM Fell English','fellen')],tx="t.title().replace('&Amp;','&amp;')",ed='Victorian',fs='fs*0.9',ls='0.6')}[sk]
S=S.replace("EL_='Share Tech Mono'",f"EL_='{cfg['body']}'").replace("font='Rajdhani'",f"font='{cfg['lab']}'").replace("'Rajdhani','#444'",f"'{cfg['lab']}','#444'")
# cham
i=S.index('def cham'); j=S.index('class Pg')
if sk=='modern':
    cham='''def cham(x,y,w,h,c,tc=True,bc=None):
    return f"M{x:.2f} {y:.2f} L{x+w:.2f} {y:.2f} L{x+w:.2f} {y+h:.2f} L{x:.2f} {y+h:.2f} Z"
'''
else:
    cham='''def cham(x,y,w,h,c,tc=True,bc=None):
    return f"M{x:.2f} {y:.2f} L{x+w:.2f} {y:.2f} L{x+w:.2f} {y+h:.2f} L{x:.2f} {y+h:.2f} Z"
'''
S=S[:i]+cham+S[j:]
# bar
i=S.index('    def bar('); j=S.index('# ---------- page 1')
if sk=='modern':
    bar=f'''    def bar(s,x,y,w,h,t,fs=29,full=False):
        s.plain.append(f'<rect x="{{x:.2f}}" y="{{y:.2f}}" width="{{w:.2f}}" height="{{h:.2f}}" fill="#000" stroke="#000" stroke-width="1"/>')
        s.fr.append(f'<rect x="{{x:.2f}}" y="{{y:.2f}}" width="{{w:.2f}}" height="{{h:.2f}}" fill="#000" stroke="#000" stroke-width="1"/>')
        s.fr.append(f'<rect x="{{x+2.6:.2f}}" y="{{y+2.6:.2f}}" width="{{w-5.2:.2f}}" height="{{h-(5.2 if full else 2.6):.2f}}" fill="none" stroke="#fff" stroke-width="0.8"/>')
        cy=y+h/2; d=min(3.6,max(2.4,0.1*h))
        for cx in (x+14,x+w-14):
            s.fr.append(f'<rect x="{{cx-d:.2f}}" y="{{cy-d:.2f}}" width="{{2*d:.2f}}" height="{{2*d:.2f}}" fill="#fff"/>')
        s.T(x+w/2,y+h/2+fs*0.36,{cfg['tx']},{cfg['fs']},400,'middle','{cfg['head']}','#fff',{cfg['ls']})
'''
else:
    bar=f'''    def bar(s,x,y,w,h,t,fs=29,full=False):
        nt=min(10,h*0.3)
        def poly(x,y,w,h,n): return f"M{{x:.2f}} {{y:.2f}} L{{x+w:.2f}} {{y:.2f}} L{{x+w-n:.2f}} {{y+h/2:.2f}} L{{x+w:.2f}} {{y+h:.2f}} L{{x:.2f}} {{y+h:.2f}} L{{x+n:.2f}} {{y+h/2:.2f}} Z"
        s.plain.append(f'<rect x="{{x:.2f}}" y="{{y:.2f}}" width="{{w:.2f}}" height="{{h:.2f}}" fill="#000" stroke="#000" stroke-width="1"/>')
        s.fr.append(f'<path d="{{poly(x,y,w,h,nt)}}" fill="#000" stroke="#000" stroke-width="1"/>')
        s.fr.append(f'<path d="{{poly(x+2.6,y+2.6,w-5.2,h-5.2,nt-1)}}" fill="none" stroke="#fff" stroke-width="0.8"/>')
        cy=y+h/2
        for cx in (x+nt+13,x+w-nt-13):
            s.fr.append(f'<text x="{{cx:.2f}}" y="{{cy+3.6:.2f}}" font-family="DejaVu Sans, sans-serif" font-size="10" text-anchor="middle" fill="#fff">\\u2726</text>')
        s.T(x+w/2,y+h/2+fs*0.34,{cfg['tx']},{cfg['fs']},400,'middle','{cfg['head']}','#fff',{cfg['ls']})
'''
S=S[:i]+bar+S[j:]
if sk=='victorian':
    # knot: swap square corner marks and ticks for stars
    S=re.sub(r"        n=int\(\(w-2\*g\)//10\).*?        for cx,cy in \(\(x\+g,y\+g\),\(x\+w-g,y\+g\),\(x\+g,y\+h-g\),\(x\+w-g,y\+h-g\)\):\n.*?\n","        for cx,cy in ((x+g,y+g),(x+w-g,y+g),(x+g,y+h-g),(x+w-g,y+h-g)):\n            s.fr.append(f'<text x=\"{cx:.2f}\" y=\"{cy+4:.2f}\" font-family=\"DejaVu Sans, sans-serif\" font-size=\"12\" text-anchor=\"middle\" fill=\"#000\">\\\\u2726</text>')\n",S,flags=re.S)
fonts='<style>'+''.join(f'@font-face{{font-family:"{n}";src:url(file:///home/claude/bnb/{f}.woff2) format("woff2")}}' for n,f in cfg['files'])+'</style>'
S=re.sub(r"fonts='<style>.*?</style>'","fonts="+repr(fonts),S)
open(f'w{sk[0]}/wire8{sk[0]}.py','w').write(S)
