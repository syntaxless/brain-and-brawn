from geom import *
o=[]; fr=[]
EL_='Special Elite'
def FR(x,y,w,h,fill='none',sw=1.5):
    fr.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="#000" stroke-width="{sw}"/>')
def R(x,y,w,h,fill='none',sw=1.5,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="#000" stroke-width="{sw}"{d}/>')
def L(x1,y1,x2,y2,sw=1,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#000" stroke-width="{sw}"{d}/>')
def T(x,y,s,size=8,w=700,anchor='start',font='IM Fell English SC',fill='#000',ls=0.5,cls=''):
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" font-family="{font}, sans-serif" font-size="{size}" font-weight="{w}" text-anchor="{anchor}" fill="{fill}" letter-spacing="{ls}">{s}</text>')
LBL=8; FOR=7.4; NAME=8.8       # px: 6pt labels, 5.5pt formulas, 6.6pt names (printed on letter)
def bar(x,y,w,h,s,fs=15):
    FR(x,y,w,h,fill='#000',sw=1)
    T(x+w/2,y+h/2+fs*0.37,s,fs,400,'middle','Pirata One','#fff',1.5 if fs>20 else 1)
bar(M,TY,HW,TH,'BRAIN &amp; BRAWN',27)
# identity
def field(x,y,w,label):
    L(x,y+19,x+w,y+19,1); T(x,y+13,label,LBL,700,fill='#444')
w1=(HW-28)/3
for i,l in enumerate(('NAME','RACE','BACKGROUND')): field(LX+i*(w1+14),ID1,w1,l)
w2=(HW-4*12)/5
for i,l in enumerate(('AGE','HEIGHT','WEIGHT','EYES','HAIR')): field(LX+i*(w2+12),ID2,w2,l)
# stat cards
def card(x,y,name,quirk):
    bar(x,y,CW,16,name)
    FR(x,y+16,CW,136,sw=1.5)
    R(x+8,y+24,228,40,sw=2)
    T(x+14,y+36,'NOW',LBL,700,fill='#444'); T(x+230,y+36,'MAX',LBL,700,anchor='end',fill='#444')
    T(x+122,y+35.5,'MAX = 10 + MODIFIER − '+quirk,FOR,600,'middle',EL_,'#666',0.1)
    L(x+112,y+60,x+126,y+40,1.5)
    R(x+8,y+72,110,36,sw=2); T(x+14,y+84,'MODIFIER',LBL,700,fill='#444'); T(x+112,y+83.5,'BASE + GEAR',FOR,600,'end',EL_,'#666',0.1)
    R(x+126,y+72,110,36,sw=2); T(x+132,y+84,'DEFENSE',LBL,700,fill='#444'); T(x+230,y+83.5,'10 + MODIFIER',FOR,600,'end',EL_,'#666',0.1)
    bw=(228-16)/3
    for i,lab in enumerate(('BASE','GEAR',quirk)):
        bx=x+8+i*(bw+8); R(bx,y+116,bw,28,sw=1); T(bx+5,y+126,lab,LBL,700,fill='#666')
card(CARD_X[0],CY,'BRAIN','QUIRKS'); card(CARD_X[1],CY,'BRAWN','SCARS')
# slots
LS=['Head','Neck','Right Hand','Right Wrist','Right Ring','Belt']
RS=['Torso','Left Hand','Left Wrist','Left Ring','Legs','Feet']
def slot(x,y,name):
    FR(x,y,SW,SH,sw=1.5); T(x+5,y+10.5,name.upper(),NAME,700)
    bx=x+SW-6-62; by=y+(SH-18)/2
    R(bx,by,62,18,sw=1.3); L(bx+28,by+15,bx+34,by+3,1)
    T(bx+15.5,by-2.2,'BRAIN',FOR,700,'middle',fill='#444'); T(bx+46.5,by-2.2,'BRAWN',FOR,700,'middle',fill='#444')
for i,n in enumerate(LS): slot(SLOT_X[0],S0+i*SP,n)
for i,n in enumerate(RS): slot(SLOT_X[1],S0+i*SP,n)
# Catch Your Breath: its own frame above the portrait, checkbox + text centred in it
FR(PORT_X,S0,PORT_W,CBH,sw=1.5)
gw=12+7+109.3; gx=PORT_X+(PORT_W-gw)/2; cy=S0+CBH/2
R(gx,cy-6,12,12,sw=1.5); T(gx+19,cy+3.2,'CATCH YOUR BREATH',NAME,700)
FR(PORT_X,PORT_Y,PORT_W,PH,sw=1.5)
FR(PORT_X,WEALTH_Y,PORT_W,34); T(PORT_X+6,WEALTH_Y+13,'WEALTH',NAME,700)
# pack
bar(LX,P0,CW,16,'PACK'); FR(LX,P0+16,CW,BOT_END-P0-16)
bt=P0+16
for i in range(6):
    y=bt+17+19*i; L(LX+28,y,LX+CW-6,y,0.8); T(LX+6,y-3,str(i+1),LBL,700,font=EL_)
T(LX+CW/2,bt+124,'7–12 NEED A CONTAINER (SEE ENCUMBRANCE)',FOR,500,'middle',EL_,'#444',0.2)
L(LX+6,bt+128,LX+CW-6,bt+128,0.6,'1 2')
for i in range(6):
    y=bt+147+19*i; L(LX+28,y,LX+CW-6,y,0.8,'3 2'); T(LX+6,y-3,str(i+7),LBL,700,font=EL_)
# knacks
KX=LX+CW+G
bar(KX,P0,CW,16,'KNACKS'); FR(KX,P0+16,CW,84)
for i in range(3):
    y=P0+16+22+24*i; L(KX+24,y,KX+CW-6,y,0.8); T(KX+6,y-3,str(i+1),LBL,700,font=EL_)
SY=P0+16+84+G
bar(KX,SY,CW,16,'SCARS &amp; QUIRKS'); FR(KX,SY+16,CW,BOT_END-SY-16)
for i in range(5):
    y=SY+16+24+26*i
    L(KX+8,y,KX+CW-66,y,0.8); R(KX+CW-58,y-10,9,9,sw=1.2); T(KX+CW-46,y-2.5,'treated',FOR,500,font=EL_,fill='#444')
# right page
rows=[('MAKING A CHARACTER','CORE ROLLS'),('ON YOUR TURN','DAMAGE &amp; REST'),('WEAPONS','ARMOR'),('POWERS','GROWING STRONGER'),('GEAR MODIFIERS','ENCUMBRANCE')]
for i,(a,b) in enumerate(rows):
    y=RPY(i)
    for x,t in zip(RPX,(a,b)): bar(x,y,RPW,16,t); FR(x,y+16,RPW,RPH-16)
fonts='<style>@font-face{font-family:"IM Fell English SC";src:url(file:///home/claude/bnb/fell.woff2) format("woff2")}@font-face{font-family:"Special Elite";src:url(file:///home/claude/bnb/elite.woff2) format("woff2")}@font-face{font-family:"Pirata One";src:url(file:///home/claude/bnb/pirata.woff2) format("woff2")}</style>'
def svg(body,bg):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{fonts}'+(f'<rect width="{W}" height="{H}" fill="#fff"/>' if bg else '')+body+'</svg>'
open('layer-frames.svg','w').write(svg(''.join(fr),True))
open('layer-overlay-wire.svg','w').write(svg(''.join(o),False))
open('layer-composite.svg','w').write(svg(''.join(fr)+''.join(o),True))
open('wireframe-sheet-v7.svg','w').write(svg(''.join(fr)+''.join(o),True))
