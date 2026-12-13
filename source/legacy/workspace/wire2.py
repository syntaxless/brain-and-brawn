W,H=1056,816
o=[]
def R(x,y,w,h,fill='none',sw=1.5,dash=None,rx=0):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#000" stroke-width="{sw}"{d}/>')
def L(x1,y1,x2,y2,sw=1,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="{sw}"{d}/>')
def T(x,y,s,size=8,w=700,anchor='start',font='IM Fell English SC',fill='#000',ls=0.5):
    o.append(f'<text x="{x}" y="{y}" font-family="{font}, sans-serif" font-size="{size}" font-weight="{w}" text-anchor="{anchor}" fill="{fill}" letter-spacing="{ls}">{s}</text>')
def C(x,y,r=6):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#000" stroke-width="1.3"/>')
def bar(x,y,w,h,s):
    R(x,y,w,h,fill='#000',sw=1)
    T(x+w/2,y+h/2+5.5,s,15,400,'middle','Pirata One','#fff',1)

# page frames
R(14,10,512,796,sw=2.5); R(530,10,512,796,sw=2.5)
# titles
bar(24,18,492,30,'BRAIN &amp; BRAWN')
bar(540,18,492,30,'QUICK REFERENCE')

# identity
bar(24,56,492,16,'CHARACTER')
def field(x,y,w,label):
    L(x,y+16,x+w,y+16,1)
    T(x,y+8,label,6.5,700,fill='#444')
field(28,76,160,'NAME'); field(196,76,150,'RACE'); field(354,76,158,'BACKGROUND')
field(28,100,90,'AGE'); field(126,100,90,'HEIGHT'); field(224,100,90,'WEIGHT'); field(322,100,90,'EYES'); field(420,100,92,'HAIR')

# stat cards
def card(x,y,name,pool,defn,quirk):
    bar(x,y,244,16,name)
    R(x,y+16,244,168,sw=1.5)
    # tier 1: NOW / MAX
    R(x+8,y+24,228,58,sw=2)
    T(x+14,y+34,'NOW',7,700,fill='#444'); T(x+230,y+34,'MAX',7,700,anchor='end',fill='#444')
    L(x+110,y+68,x+134,y+30,1.5)
    T(x+122,y+80+0,'',5)
    T(x+14,y+78,'MAX = 10 + MODIFIER − '+quirk,5.5,600,font='Special Elite',fill='#666',ls=0.3)
    # tier 2: MODIFIER + DEFENSE
    R(x+8,y+90,110,48,sw=2); T(x+14,y+100,'MODIFIER',7,700,fill='#444'); T(x+14,y+134,'BASE + GEAR',5.5,600,font='Special Elite',fill='#666',ls=0.3)
    R(x+126,y+90,110,48,sw=2); T(x+132,y+100,defn+' DEFENSE',7,700,fill='#444'); T(x+132,y+134,'10 + MODIFIER',5.5,600,font='Special Elite',fill='#666',ls=0.3)
    # tier 3: small boxes, labels inside
    for lab,bx,bw in (('BASE',x+8,60),('GEAR',x+92,60),(quirk,x+176,60)):
        R(bx,y+148,bw,30,sw=1); T(bx+5,y+157,lab,5.5,700,fill='#666')
card(24,124,'BRAIN','Nerve','BRAIN','QUIRKS')
card(272,124,'BRAWN','Health','BRAWN','SCARS')

# slots
LS=['Head','Neck','Right Hand','Right Wrist','Right Ring','Belt']
RS=['Torso','Left Hand','Left Wrist','Left Ring','Legs','Feet']
noG={'Neck','Right Ring','Left Ring','Belt'}
def slot(x,y,name):
    R(x,y,150,40)
    T(x+5,y+10,name.upper(),7.5,700)
    labs=['BRN','BRW']
    for i,l in enumerate(labs):
        bx=x+150-5-(2*22+3)+i*25
        T(bx+11,y+8,l,5,700,'middle',fill='#444'); R(bx,y+11,22,15)
    L(x+5,y+35,x+145,y+35,0.8)
for i,n in enumerate(LS): slot(24,316+i*44,n)
for i,n in enumerate(RS): slot(366,316+i*44,n)
# silhouette placeholder
R(184,316,172,224,fill='#eee',sw=1,dash='4 3')
T(270,440,'SILHOUETTE',9,700,'middle',fill='#888'); T(270,454,'draw items here if you like',7,500,'middle',font='Special Elite',fill='#888')
R(188,320,164,30,fill='#fff',sw=1.5); R(194,328,12,12,sw=1.5); T(212,334,'CATCH YOUR BREATH',8,700); T(212,345,'once per delve · 1d6 Brain or 1d6 Brawn',5.5,500,font='Special Elite',fill='#444')
T(270,364,'SLOT BOXES: BRAIN · BRAWN',5.5,700,'middle',fill='#444'); T(270,372,'Write each item\'s Brain / Brawn, like 0 / +2',5.5,500,'middle',font='Special Elite',fill='#444')
# gold & notes
R(184,546,84,34); T(190,558,'GOLD',7.5,700)
R(272,546,84,34); T(278,558,'NOTES',7.5,700)

# bottom: pack | knacks etc
bar(24,584,244,16,'PACK')
R(24,600,244,128)
for i in range(6):
    y=618+i*18
    L(52,y,262,y,0.8); T(30,y-3,str(i+1),7,700)
bar(24,732,244,14,'EXTRA SLOTS')
R(24,746,244,58)
for i in range(3):
    y=760+i*16
    L(52,y,262,y,0.8,'3 2'); T(30,y-3,str(i+7),7,700)
bar(272,584,244,16,'KNACKS')
R(272,600,244,64)
for i in range(3):
    y=618+i*20
    L(298,y,510,y,0.8); T(278,y-3,str(i+1),7,700)
bar(272,668,244,16,'SCARS &amp; QUIRKS')
R(272,684,244,50)
for i in range(2):
    y=704+i*20
    L(278,y,462,y,0.8)
    R(472,y-14,9,9); T(485,y-7,'treated',5.5,500,font='Special Elite',fill='#444')
bar(272,738,244,14,'NOTES')
R(272,752,244,52)
for i in range(2): L(278,770+i*18,510,770+i*18,0.8)

# right page
rows=[(56,'THE CORE ROLL','MAKING A CHARACTER',150),(212,'ON YOUR TURN','DAMAGE &amp; REST',160),(378,'WEAPONS','ARMOR',140),(524,'POWERS','GROWING STRONGER',140),(670,'GEAR MODIFIERS','CARRYING ROOM',130)]
for y,a,b,h in rows:
    for x,t in ((540,a),(790,b)):
        bar(x,y,242,16,t); R(x,y+16,242,h-22)
open('/home/claude/bnb/wireframe-sheet-v4.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><style>@font-face{{font-family:"IM Fell English SC";src:url(file:///home/claude/bnb/fell.woff2) format("woff2")}}@font-face{{font-family:"Special Elite";src:url(file:///home/claude/bnb/elite.woff2) format("woff2")}}@font-face{{font-family:"Pirata One";src:url(file:///home/claude/bnb/pirata.woff2) format("woff2")}}</style><rect width="{W}" height="{H}" fill="#fff"/>'+''.join(o)+'</svg>')

