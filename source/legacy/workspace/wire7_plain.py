from geom import *
EL_='Special Elite'
LBL=11; FOR=10; NAME=12
class Pg:
    def __init__(s): s.fr=[]; s.o=[]
    def FR(s,x,y,w,h,fill='none',sw=1.5):
        s.fr.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="#000" stroke-width="{sw}"/>')
    def R(s,x,y,w,h,fill='none',sw=1.5,dash=None):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        s.o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="#000" stroke-width="{sw}"{d}/>')
    def L(s,x1,y1,x2,y2,sw=1,dash=None):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        s.o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#000" stroke-width="{sw}"{d}/>')
    def T(s,x,y,t,size=8,w=700,anchor='start',font='IM Fell English SC',fill='#000',ls=0.5):
        s.o.append(f'<text x="{x:.2f}" y="{y:.2f}" font-family="{font}, sans-serif" font-size="{size}" font-weight="{w}" text-anchor="{anchor}" fill="{fill}" letter-spacing="{ls}">{t}</text>')
    def bar(s,x,y,w,h,t,fs=19):
        s.FR(x,y,w,h,fill='#000',sw=1)
        s.T(x+w/2,y+h/2+fs*0.37,t,fs,400,'middle','Pirata One','#fff',1.5 if fs>26 else 1)
# ---------- page 1: character sheet
A=Pg()
A.bar(LX,TY,768,TH,'BRAIN &amp; BRAWN',40)
def field(x,y,w,label):
    A.L(x,y+26,x+w,y+26,1); A.T(x,y+18,label,LBL,700,fill='#444')
w1=(768-28)/3
for i,l in enumerate(('NAME','RACE','BACKGROUND')): field(LX+i*(w1+14),ID1,w1,l)
w2=(768-4*12)/5
for i,l in enumerate(('AGE','HEIGHT','WEIGHT','EYES','HAIR')): field(LX+i*(w2+12),ID2,w2,l)
def card(x,y,name,quirk):
    A.bar(x,y,CW,CBAR,name,19)
    A.FR(x,y+CBAR,CW,CBODY)
    A.R(x+10,y+28,360,58,sw=2)
    A.T(x+17,y+42,'NOW',LBL,700,fill='#444'); A.T(x+363,y+42,'MAX',LBL,700,anchor='end',fill='#444')
    A.T(x+190,y+41.5,'MAX = 10 + MODIFIER − '+quirk,FOR,600,'middle',EL_,'#666',0.1)
    A.L(x+180,y+80,x+200,y+50,1.5)
    A.R(x+10,y+94,176,48,sw=2); A.T(x+17,y+108,'MODIFIER',LBL,700,fill='#444'); A.T(x+180,y+107.5,'BASE + GEAR',FOR,600,'end',EL_,'#666',0.1)
    A.R(x+194,y+94,176,48,sw=2); A.T(x+201,y+108,'DEFENSE',LBL,700,fill='#444'); A.T(x+364,y+107.5,'10 + MODIFIER',FOR,600,'end',EL_,'#666',0.1)
    bw=(360-16)/3
    for i,lab in enumerate(('BASE','GEAR',quirk)):
        bx=x+10+i*(bw+8); A.R(bx,y+150,bw,36,sw=1); A.T(bx+6,y+163,lab,LBL,700,fill='#666')
card(LX,CY,'BRAIN','QUIRKS'); card(RX,CY,'BRAWN','SCARS')
LS=['Head','Neck','Right Hand','Right Wrist','Right Ring','Belt']
RS=['Torso','Left Hand','Left Wrist','Left Ring','Legs','Feet']
BXW,BXH=92,26
def slot(x,y,name):
    A.FR(x,y,SW,SH,sw=1.5); A.T(x+6,y+14,name.upper(),NAME,700)
    bx=x+SW-8-BXW; by=y+(SH-BXH)/2+3
    A.R(bx,by,BXW,BXH,sw=1.3); A.L(bx+42,by+BXH-3,bx+50,by+3,1)
    A.T(bx+23,by-3.5,'BRAIN',FOR,700,'middle',fill='#444'); A.T(bx+69,by-3.5,'BRAWN',FOR,700,'middle',fill='#444')
for i,n in enumerate(LS): slot(SLOT_X[0],S0+i*SP,n)
for i,n in enumerate(RS): slot(SLOT_X[1],S0+i*SP,n)
A.FR(PORT_X,S0,PORT_W,CBH,sw=1.5)
gw=16+9+135; gx=PORT_X+(PORT_W-gw)/2; cy=S0+CBH/2
A.R(gx,cy-8,16,16,sw=1.5); A.T(gx+25,cy+4.2,'CATCH YOUR BREATH',NAME,700)
A.FR(PORT_X,PORT_Y,PORT_W,PH,sw=1.5)
A.FR(PORT_X,WEALTH_Y,PORT_W,WH); A.T(PORT_X+8,WEALTH_Y+17,'WEALTH',NAME,700)
# pack
bt=P0+BAR
A.bar(LX,P0,CW,BAR,'INVENTORY'); A.FR(LX,bt,CW,BOT_END-bt)
for i in range(6):
    y=bt+20+22*i; A.L(LX+34,y,LX+CW-8,y,0.8); A.T(LX+8,y-4,str(i+1),LBL,700,font=EL_)
A.T(LX+CW/2,bt+148,'7–12 NEED A CONTAINER (SEE ENCUMBRANCE)',FOR,500,'middle',EL_,'#444',0.2)
A.L(LX+8,bt+154,LX+CW-8,bt+154,0.6,'1 2')
for i in range(6):
    y=bt+178+22*i; A.L(LX+34,y,LX+CW-8,y,0.8,'3 2'); A.T(LX+8,y-4,str(i+7),LBL,700,font=EL_)
# knacks + scars
A.bar(RX,P0,CW,BAR,'KNACKS'); A.FR(RX,bt,CW,KN_H)
for i in range(3):
    y=bt+30+32*i; A.L(RX+30,y,RX+CW-8,y,0.8); A.T(RX+8,y-4,str(i+1),LBL,700,font=EL_)
A.bar(RX,SCAR_Y,CW,BAR,'SCARS &amp; QUIRKS'); sb=SCAR_Y+BAR; A.FR(RX,sb,CW,BOT_END-sb)
for i in range(5):
    y=sb+30+30*i
    A.L(RX+10,y,RX+CW-92,y,0.8); A.R(RX+CW-80,y-12,12,12,sw=1.2); A.T(RX+CW-62,y-2.5,'treated',FOR,500,font=EL_,fill='#444')
# ---------- page 2: reference frames
B=Pg()
rows=[('MAKING A CHARACTER','CORE ROLLS'),('ON YOUR TURN','DAMAGE &amp; REST'),('WEAPONS','ARMOR'),('POWERS','GROWING STRONGER'),('GEAR MODIFIERS','ENCUMBRANCE')]
for i,(a,b) in enumerate(rows):
    y=RPY(i)
    for x,t in zip(RPX,(a,b)): B.bar(x,y,RPW,RBAR,t,20); B.FR(x,y+RBAR,RPW,RPH-RBAR)
fonts='<style>@font-face{font-family:"IM Fell English SC";src:url(file:///home/claude/bnb/fell.woff2) format("woff2")}@font-face{font-family:"Special Elite";src:url(file:///home/claude/bnb/elite.woff2) format("woff2")}@font-face{font-family:"Pirata One";src:url(file:///home/claude/bnb/pirata.woff2) format("woff2")}</style>'
def svg(body,bg):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{fonts}'+(f'<rect width="{W}" height="{H}" fill="#fff"/>' if bg else '')+body+'</svg>'
for n,P in (('sheet',A),('ref',B)):
    open(f'p-{n}-frames.svg','w').write(svg(''.join(P.fr),True))
    open(f'p-{n}-overlay.svg','w').write(svg(''.join(P.o),False))
    open(f'p-{n}-composite.svg','w').write(svg(''.join(P.fr)+''.join(P.o),True))
