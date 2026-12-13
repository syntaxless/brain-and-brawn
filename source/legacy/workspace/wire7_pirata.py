from geom import *
EL_='Special Elite'
LBL=11; FOR=10; NAME=12
def cham(x,y,w,h,c,tc=True,bc=None):
    if bc is None: bc=True
    t=c if tc else 0
    b=c if bc else 0
    return (f"M{x+t:.2f} {y:.2f} L{x+w-t:.2f} {y:.2f} L{x+w:.2f} {y+t:.2f} L{x+w:.2f} {y+h-b:.2f} "
            f"L{x+w-b:.2f} {y+h:.2f} L{x+b:.2f} {y+h:.2f} L{x:.2f} {y+h-b:.2f} L{x:.2f} {y+t:.2f} Z")
class Pg:
    def __init__(s): s.fr=[]; s.o=[]; s.plain=[]
    def FR(s,x,y,w,h,fill='none',sw=1.5,tc=True):
        s.plain.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="#000" stroke-width="{sw}"/>')
        if fill!='none' or sw<1.5:
            s.fr.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="#000" stroke-width="{sw}"/>'); return
        s.fr.append(f'<path d="{cham(x,y,w,h,5,tc)}" fill="none" stroke="#000" stroke-width="2" stroke-linejoin="miter"/>')
        s.fr.append(f'<path d="{cham(x+3.6,y+3.6,w-7.2,h-7.2,3.2,tc)}" fill="none" stroke="#000" stroke-width="0.7" stroke-linejoin="miter"/>')
        # corner ticks: short heavy marks on the inner line at the chamfers
        for cx,cy,dx,dy in ((x+3.6,y+3.6,1,1),(x+w-3.6,y+3.6,-1,1),(x+3.6,y+h-3.6,1,-1),(x+w-3.6,y+h-3.6,-1,-1)):
            if (dy==1 and not tc) or h<80: continue
            s.fr.append(f'<path d="M{cx+dx*9:.2f} {cy:.2f} L{cx+dx*3.2:.2f} {cy:.2f} L{cx:.2f} {cy+dy*3.2:.2f} L{cx:.2f} {cy+dy*9:.2f}" fill="none" stroke="#000" stroke-width="2.4" stroke-linecap="butt"/>')
    def knot(s,x,y,w,h,ins=3.5,bw=13):
        import math
        s.plain.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="none" stroke="#000" stroke-width="1.5"/>')
        s.fr.append(f'<path d="{cham(x,y,w,h,5,True)}" fill="none" stroke="#000" stroke-width="2" stroke-linejoin="miter"/>')
        ii=ins+bw+1
        s.fr.append(f'<rect x="{x+ii:.2f}" y="{y+ii:.2f}" width="{w-2*ii:.2f}" height="{h-2*ii:.2f}" fill="none" stroke="#000" stroke-width="0.8"/>')
        a=(bw-5.4)/2
        def braid(L):
            n=max(2,round(L/13)); P=2*L/n
            def pts(sign,t0=0,t1=None):
                t1=L if t1 is None else t1; out=[]; t=t0
                while t<=t1+0.01:
                    out.append(f'{t:.1f},{sign*a*math.sin(2*math.pi*t/P):.2f}'); t+=0.5
                return 'M'+' L'.join(out)
            def rib(p): return f'<path d="{p}" fill="none" stroke="#000" stroke-width="5.4" stroke-linejoin="round"/><path d="{p}" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/>'
            g=rib(pts(1))+rib(pts(-1))
            for k in range(0,n+1):
                xc=k*P/2; sign=1 if k%2==0 else -1
                t0=max(0,xc-P/5); t1=min(L,xc+P/5)
                if k%2==0: g+=rib(pts(1,t0,t1))
            return g
        c0=ins+bw/2
        Lh=w-2*(ins+bw); Lv=h-2*(ins+bw)
        s.fr.append(f'<g transform="translate({x+ins+bw:.2f},{y+c0:.2f})">{braid(Lh)}</g>')
        s.fr.append(f'<g transform="translate({x+ins+bw:.2f},{y+h-c0:.2f})">{braid(Lh)}</g>')
        s.fr.append(f'<g transform="translate({x+c0:.2f},{y+ins+bw:.2f}) rotate(90)">{braid(Lv)}</g>')
        s.fr.append(f'<g transform="translate({x+w-c0:.2f},{y+ins+bw:.2f}) rotate(90)">{braid(Lv)}</g>')
        for cx,cy in ((x+ins,y+ins),(x+w-ins-bw,y+ins),(x+ins,y+h-ins-bw),(x+w-ins-bw,y+h-ins-bw)):
            m=bw/2
            s.fr.append(f'<rect x="{cx:.2f}" y="{cy:.2f}" width="{bw}" height="{bw}" fill="#fff" stroke="#000" stroke-width="1.6"/>')
            s.fr.append(f'<path d="M{cx+m:.2f} {cy+1.8:.2f} L{cx+bw-1.8:.2f} {cy+m:.2f} L{cx+m:.2f} {cy+bw-1.8:.2f} L{cx+1.8:.2f} {cy+m:.2f} Z" fill="none" stroke="#000" stroke-width="1.1"/>')
            s.fr.append(f'<circle cx="{cx+m:.2f}" cy="{cy+m:.2f}" r="1.5" fill="#000"/>')
    def R(s,x,y,w,h,fill='none',sw=1.5,dash=None):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        s.o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="#000" stroke-width="{sw}"{d}/>')
    def L(s,x1,y1,x2,y2,sw=1,dash=None):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        s.o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#000" stroke-width="{sw}"{d}/>')
    def T(s,x,y,t,size=8,w=700,anchor='start',font='IM Fell English SC',fill='#000',ls=0.5):
        s.o.append(f'<text x="{x:.2f}" y="{y:.2f}" font-family="{font}, sans-serif" font-size="{size}" font-weight="{w}" text-anchor="{anchor}" fill="{fill}" letter-spacing="{ls}">{t}</text>')
    def bar(s,x,y,w,h,t,fs=28,full=False):
        s.plain.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#000" stroke="#000" stroke-width="1"/>')
        c=6 if h>=30 else 5
        s.fr.append(f'<path d="{cham(x,y,w,h,c,True,full)}" fill="#000" stroke="#000" stroke-width="1" stroke-linejoin="miter"/>')
        s.fr.append(f'<path d="{cham(x+2.6,y+2.6,w-5.2,h-(5.2 if full else 2.6),c-1.5,True,full)}" fill="none" stroke="#fff" stroke-width="0.8" stroke-linejoin="miter"/>')
        cy=y+h/2; d=min(7,max(3.6,0.17*h))
        for cx in (x+13,x+w-13):
            s.fr.append(f'<path d="M{cx-d:.2f} {cy:.2f} L{cx:.2f} {cy-d:.2f} L{cx+d:.2f} {cy:.2f} L{cx:.2f} {cy+d:.2f} Z" fill="#fff"/>')
        for k in (1,2):
            for cx in (x+13+k*(2*d+3)+d, x+w-13-k*(2*d+3)-d):
                s.fr.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="1.3" fill="#fff"/>')
        s.T(x+w/2,y+h/2+fs*0.37,t,fs,400,'middle','Pirata One','#fff',1.5 if fs>26 else 1)
# ---------- page 1: character sheet
A=Pg()
A.bar(LX,TY,768,TH,'BRAIN &amp; BRAWN',40,full=True)
def field(x,y,w,label):
    A.L(x,y+26,x+w,y+26,1); A.T(x,y+18,label,LBL,700,fill='#444')
w1=(768-28)/3
for i,l in enumerate(('NAME','RACE','BACKGROUND')): field(LX+i*(w1+14),ID1,w1,l)
w2=(768-4*12)/5
for i,l in enumerate(('AGE','HEIGHT','WEIGHT','EYES','HAIR')): field(LX+i*(w2+12),ID2,w2,l)
def card(x,y,name,quirk):
    A.bar(x,y,CW,CBAR,name,28)
    A.FR(x,y+CBAR,CW,CBODY,tc=False)
    y2=y+(CBAR-20)
    A.R(x+10,y2+28,360,58,sw=2)
    A.T(x+17,y2+42,'NOW',LBL,700,fill='#444'); A.T(x+363,y2+42,'MAX',LBL,700,anchor='end',fill='#444')
    A.T(x+190,y2+41.5,'MAX = 10 + MODIFIER − '+quirk,FOR,600,'middle',EL_,'#666',0.1)
    A.L(x+180,y2+80,x+200,y2+50,1.5)
    A.R(x+10,y2+94,176,48,sw=2); A.T(x+17,y2+108,'MODIFIER',LBL,700,fill='#444'); A.T(x+180,y2+107.5,'BASE + GEAR',FOR,600,'end',EL_,'#666',0.1)
    A.R(x+194,y2+94,176,48,sw=2); A.T(x+201,y2+108,'DEFENSE',LBL,700,fill='#444'); A.T(x+364,y2+107.5,'10 + MODIFIER',FOR,600,'end',EL_,'#666',0.1)
    bw=(360-16)/3
    for i,lab in enumerate(('BASE','GEAR',quirk)):
        bx=x+10+i*(bw+8); A.R(bx,y2+150,bw,36,sw=1); A.T(bx+6,y2+163,lab,LBL,700,fill='#666')
card(LX,CY,'BRAIN','QUIRKS'); card(RX,CY,'BRAWN','SCARS')
LS=['Head','Neck','Right Hand','Right Wrist','Right Ring','Belt']
RS=['Torso','Left Hand','Left Wrist','Left Ring','Legs','Feet']
BXW,BXH=92,26
def slot(x,y,name):
    A.FR(x,y,SW,SH,sw=1.5); A.T(x+11,y+17,name.upper(),NAME,700)
    bx=x+SW-8-BXW; by=y+(SH-BXH)/2+3
    A.R(bx,by,BXW,BXH,sw=1.3); A.L(bx+42,by+BXH-3,bx+50,by+3,1)
    A.T(bx+23,by-3.5,'BRAIN',FOR,700,'middle',fill='#444'); A.T(bx+69,by-3.5,'BRAWN',FOR,700,'middle',fill='#444')
for i,n in enumerate(LS): slot(SLOT_X[0],S0+i*SP,n)
for i,n in enumerate(RS): slot(SLOT_X[1],S0+i*SP,n)
A.FR(PORT_X,S0,PORT_W,CBH,sw=1.5)
gw=16+9+135; gx=PORT_X+(PORT_W-gw)/2; cy=S0+CBH/2
A.R(gx,cy-8,16,16,sw=1.5); A.T(gx+25,cy+4.2,'CATCH YOUR BREATH',NAME,700)
A.knot(PORT_X,PORT_Y,PORT_W,PH)
A.FR(PORT_X,WEALTH_Y,PORT_W,WH); A.T(PORT_X+11,WEALTH_Y+19,'WEALTH',NAME,700)
# pack
bt=P0+BAR
A.bar(LX,P0,CW,BAR,'INVENTORY'); A.FR(LX,bt,CW,BOT_END-bt,tc=False)
for i in range(6):
    y=bt+20+22*i; A.L(LX+34,y,LX+CW-8,y,0.8); A.T(LX+10,y-4,str(i+1),LBL,700,font=EL_)
A.T(LX+CW/2,bt+148,'7–12 NEED A CONTAINER (SEE ENCUMBRANCE)',FOR,500,'middle',EL_,'#444',0.2)
A.L(LX+8,bt+154,LX+CW-8,bt+154,0.6,'1 2')
for i in range(6):
    y=bt+178+22*i; A.L(LX+34,y,LX+CW-8,y,0.8,'3 2'); A.T(LX+10,y-4,str(i+7),LBL,700,font=EL_)
# knacks + scars
A.bar(RX,P0,CW,BAR,'KNACKS'); A.FR(RX,bt,CW,KN_H,tc=False)
for i in range(3):
    y=bt+30+32*i; A.L(RX+30,y,RX+CW-8,y,0.8); A.T(RX+10,y-4,str(i+1),LBL,700,font=EL_)
A.bar(RX,SCAR_Y,CW,BAR,'SCARS &amp; QUIRKS'); sb=SCAR_Y+BAR; A.FR(RX,sb,CW,BOT_END-sb,tc=False)
for i in range(5):
    y=sb+28+28*i
    A.L(RX+10,y,RX+CW-92,y,0.8); A.R(RX+CW-80,y-12,12,12,sw=1.2); A.T(RX+CW-62,y-2.5,'treated',FOR,500,font=EL_,fill='#444')
# ---------- page 2: reference frames
B=Pg()
rows=[('MAKING A CHARACTER','CORE ROLLS'),('ON YOUR TURN','DAMAGE &amp; REST'),('WEAPONS','ARMOR'),('POWERS','GROWING STRONGER'),('GEAR MODIFIERS','ENCUMBRANCE')]
for i,(a,b) in enumerate(rows):
    y=RPY(i)
    for x,t in zip(RPX,(a,b)): B.bar(x,y,RPW,RBAR,t,30); B.FR(x,y+RBAR,RPW,RPH-RBAR,tc=False)
fonts='<style>@font-face{font-family:"IM Fell English SC";src:url(file:///home/claude/bnb/fell.woff2) format("woff2")}@font-face{font-family:"Special Elite";src:url(file:///home/claude/bnb/elite.woff2) format("woff2")}@font-face{font-family:"Pirata One";src:url(file:///home/claude/bnb/pirata.woff2) format("woff2")}</style>'
def svg(body,bg):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{fonts}'+(f'<rect width="{W}" height="{H}" fill="#fff"/>' if bg else '')+body+'</svg>'
for n,P in (('sheet',A),('ref',B)):
    open(f'p-{n}-frames.svg','w').write(svg(''.join(P.fr),True))
    open(f'p-{n}-overlay.svg','w').write(svg(''.join(P.o),False))
    open(f'p-{n}-composite.svg','w').write(svg(''.join(P.fr)+''.join(P.o),True))
    open(f'p-{n}-frames-plain.svg','w').write(svg(''.join(P.plain),True))
    open(f'p-{n}-composite-plain.svg','w').write(svg(''.join(P.plain)+''.join(P.o),True))
