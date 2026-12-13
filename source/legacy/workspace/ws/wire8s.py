from geom import *
EL_='Share Tech Mono'
LBL=11; FOR=10; NAME=12
def cham(x,y,w,h,c,tc=True,bc=None):
    if bc is None: bc=True
    t=c if tc else 0
    b=c if bc else 0
    c2=c*1.6
    t=c2 if tc else 0
    b=c2 if bc else 0
    return (f"M{x+t:.2f} {y:.2f} L{x+w:.2f} {y:.2f} L{x+w:.2f} {y+h-b:.2f} L{x+w-b:.2f} {y+h:.2f} "
            f"L{x:.2f} {y+h:.2f} L{x:.2f} {y+t:.2f} Z")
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
            continue
            s.fr.append(f'<path d="M{cx+dx*9:.2f} {cy:.2f} L{cx+dx*3.2:.2f} {cy:.2f} L{cx:.2f} {cy+dy*3.2:.2f} L{cx:.2f} {cy+dy*9:.2f}" fill="none" stroke="#000" stroke-width="2.4" stroke-linecap="butt"/>')
    def knot(s,x,y,w,h,ins=3.5,bw=13):
        s.plain.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="none" stroke="#000" stroke-width="1.5"/>')
        s.fr.append(f'<path d="{cham(x,y,w,h,5,True)}" fill="none" stroke="#000" stroke-width="2" stroke-linejoin="miter"/>')
        g=12
        s.fr.append(f'<rect x="{x+g:.2f}" y="{y+g:.2f}" width="{w-2*g:.2f}" height="{h-2*g:.2f}" fill="none" stroke="#000" stroke-width="0.9"/>')
        n=int((w-2*g)//10)
        for k in range(1,n):
            tx=x+g+k*10; L=4 if k%5 else 7
            s.fr.append(f'<path d="M{tx:.2f} {y+g:.2f} L{tx:.2f} {y+g-L:.2f} M{tx:.2f} {y+h-g:.2f} L{tx:.2f} {y+h-g+L:.2f}" stroke="#000" stroke-width="0.8"/>')
        m=int((h-2*g)//10)
        for k in range(1,m):
            ty=y+g+k*10; L=4 if k%5 else 7
            s.fr.append(f'<path d="M{x+g:.2f} {ty:.2f} L{x+g-L:.2f} {ty:.2f} M{x+w-g:.2f} {ty:.2f} L{x+w-g+L:.2f} {ty:.2f}" stroke="#000" stroke-width="0.8"/>')
        for cx,cy in ((x+g,y+g),(x+w-g,y+g),(x+g,y+h-g),(x+w-g,y+h-g)):
            s.fr.append(f'<rect x="{cx-3:.2f}" y="{cy-3:.2f}" width="6" height="6" fill="#000"/>')
    def R(s,x,y,w,h,fill='none',sw=1.5,dash=None):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        s.o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="#000" stroke-width="{sw}"{d}/>')
    def L(s,x1,y1,x2,y2,sw=1,dash=None):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        s.o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#000" stroke-width="{sw}"{d}/>')
    def T(s,x,y,t,size=8,w=700,anchor='start',font='Rajdhani',fill='#000',ls=0.5):
        s.o.append(f'<text x="{x:.2f}" y="{y:.2f}" font-family="{font}, sans-serif" font-size="{size}" font-weight="400" text-anchor="{anchor}" fill="{fill}" letter-spacing="{ls}">{t}</text>')
    def bar(s,x,y,w,h,t,fs=29,full=False):
        s.plain.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#000" stroke="#000" stroke-width="1"/>')
        c=6 if h>=30 else 5
        s.fr.append(f'<path d="{cham(x,y,w,h,c,True,full)}" fill="#000" stroke="#000" stroke-width="1" stroke-linejoin="miter"/>')
        s.fr.append(f'<path d="{cham(x+2.6,y+2.6,w-5.2,h-(5.2 if full else 2.6),c-1.5,True,full)}" fill="none" stroke="#fff" stroke-width="0.8" stroke-linejoin="miter"/>')
        cy=y+h/2; d=min(7,max(3.6,0.17*h))
        for cx in (x+10+d,x+w-10-d):
            s.fr.append(''.join(f'<path d="M{cx-d*1.1+i*d*0.95:.2f} {cy+d:.2f} L{cx-d*0.5+i*d*0.95:.2f} {cy-d:.2f} L{cx+d*0.1+i*d*0.95:.2f} {cy-d:.2f} L{cx-d*0.5+i*d*0.95+d*0.0-d*0.6:.2f} {cy+d:.2f} Z" fill="#fff"/>' for i in range(3)))
        s.T(x+w/2,y+h/2+fs*0.38,t.upper().replace('&AMP;','&amp;'),fs*0.74,400,'middle','Orbitron','#fff',1.6)
# ---------- page 1: character sheet
A=Pg()
def field(x,y,w,label):
    A.L(x,y+26,x+w,y+26,1); A.T(x,y+18,label,LBL,700,fill='#444')
w1=(768-28)/3
for i,l in enumerate(('NAME','RACE','BACKGROUND')): field(LX+i*(w1+14),ID1,w1,l)
w2=(768-4*12)/5
for i,l in enumerate(('AGE','HEIGHT','WEIGHT','EYES','HAIR')): field(LX+i*(w2+12),ID2,w2,l)
field(LX,ID3,768,'KNOWN FOR')
def card(x,y,name,quirk):
    A.bar(x,y,CWC,CBAR,name,38)
    A.FR(x,y+CBAR,CWC,CBODY,tc=False)
    y0=y+CBAR; iw=CWC-20
    A.R(x+10,y0+8,iw,50,sw=2)
    A.T(x+17,y0+22,'NOW',LBL,700,fill='#444'); A.T(x+CWC-17,y0+22,'MAX',LBL,700,anchor='end',fill='#444')
    A.T(x+CWC/2,y0+21.5,'MAX = 10 + MODIFIER − '+quirk,9.6,600,'middle',EL_,'#666',0.1)
    A.L(x+CWC/2-9,y0+52,x+CWC/2+9,y0+28,1.5)
    hw=(iw-8)/2
    A.R(x+10,y0+66,hw,44,sw=2); A.T(x+16,y0+80,'MODIFIER',LBL,700,fill='#444'); A.T(x+16,y0+93,'BASE + GEAR',9.6,600,'start',EL_,'#666',0.1)
    A.R(x+18+hw,y0+66,hw,44,sw=2); A.T(x+24+hw,y0+80,'DEFENSE',LBL,700,fill='#444'); A.T(x+24+hw,y0+93,'10 + MODIFIER',9.6,600,'start',EL_,'#666',0.1)
    bw=(iw-16)/3
    for i,lab in enumerate(('BASE','GEAR',quirk)):
        bx=x+10+i*(bw+8); A.R(bx,y0+118,bw,26,sw=1); A.T(bx+6,y0+130,lab,LBL,700,fill='#666')
card(LX,CY,'BRAIN','QUIRKS'); card(CRX,CY,'BRAWN','SCARS')
A.knot(PTX,CY,PTW,PTH)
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
# attacks strip (grey)
A.FR(PORT_X,S0,PORT_W,ATK_H,tc=False)
A.R(PORT_X+4,S0+4,PORT_W-8,ATK_H-8,fill='#e6e6e6',sw=0)
A.T(PORT_X+12,S0+20,'ATTACKS',NAME,700)
cx1=PORT_X+104; cw=104
A.T(cx1+cw/2,S0+19,'DAMAGE',FOR,700,'middle',fill='#444')
for j,lab in enumerate(('RIGHT HAND','LEFT HAND')):
    ry=S0+28+j*26
    A.T(PORT_X+12,ry+16,lab,LBL,700,fill='#444')
    A.R(cx1,ry,cw,22,fill='#fff',sw=1.5)
CYB_Y=S0+ATK_H+G
A.FR(PORT_X,CYB_Y,PORT_W,CBH,sw=1.5)
gw=16+9+135; gx=PORT_X+(PORT_W-gw)/2; cy=CYB_Y+CBH/2
A.R(gx,cy-8,16,16,sw=1.5); A.T(gx+25,cy+4.2,'CATCH YOUR BREATH',NAME,700)
A.bar(PORT_X,PW_Y,PORT_W,BAR,'BOONS',26)
A.FR(PORT_X,PW_Y+BAR,PORT_W,PW_H-BAR,tc=False)
for i in range(4):
    y=PW_LN+30*i
    A.L(PORT_X+10,y,PORT_X+PORT_W-10,y,0.8)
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
A.bar(RX,SCAR_Y,CW,BAR,'QUIRKS &amp; SCARS'); sb=SCAR_Y+BAR; A.FR(RX,sb,CW,BOT_END-sb,tc=False)
for i in range(5):
    y=sb+28+28*i
    A.L(RX+10,y,RX+CW-92,y,0.8); A.R(RX+CW-80,y-12,12,12,sw=1.2); A.T(RX+CW-62,y-2.5,'Treated',FOR,500,font=EL_,fill='#444')
# ---------- page 2: reference frames
B=Pg()
rows=[('MAKING A CHARACTER','CORE ROLLS'),('ON YOUR TURN','DAMAGE &amp; REST'),('WEAPONS','ARMOR'),('BOONS','GROWING STRONGER'),('GEAR MODIFIERS','ENCUMBRANCE')]
for i,(a,b) in enumerate(rows):
    y=RPY(i)
    for x,t in zip(RPX,(a,b)): B.bar(x,y,RPW,RBAR,t,28); B.FR(x,y+RBAR,RPW,RPH-RBAR,tc=False)

def footer(P,label):
    P.T(LX+768,H-M-4,f'Brain &amp; Brawn  |  {label}   ©2026 itschefff.ltd',10.5,400,'end','Rajdhani','#444',0.6)
footer(A,'Character Sheet'); footer(B,'Quick Reference')
fonts='<style>@font-face{font-family:"Rajdhani";src:url(file:///home/claude/bnb/rajdhani.woff2) format("woff2")}@font-face{font-family:"Share Tech Mono";src:url(file:///home/claude/bnb/sharetech.woff2) format("woff2")}@font-face{font-family:"Orbitron";src:url(file:///home/claude/bnb/orbitron.woff2) format("woff2")}</style>'
def svg(body,bg):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{fonts}'+(f'<rect width="{W}" height="{H}" fill="#fff"/>' if bg else '')+body+'</svg>'
for n,P in (('sheet',A),('ref',B)):
    open(f'p-{n}-frames.svg','w').write(svg(''.join(P.fr),True))
    open(f'p-{n}-overlay.svg','w').write(svg(''.join(P.o),False))
    open(f'p-{n}-composite.svg','w').write(svg(''.join(P.fr)+''.join(P.o),True))
    open(f'p-{n}-frames-plain.svg','w').write(svg(''.join(P.plain),True))
    open(f'p-{n}-composite-plain.svg','w').write(svg(''.join(P.plain)+''.join(P.o),True))
