W,H=1056,816
o=[]
fr=[]
def FR(x,y,w,h,fill='none',sw=1.5,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    fr.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#000" stroke-width="{sw}"{d}/>')
def R(x,y,w,h,fill='none',sw=1.5,dash=None,rx=0):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#000" stroke-width="{sw}"{d}/>')
def L(x1,y1,x2,y2,sw=1,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="{sw}"{d}/>')
def T(x,y,s,size=8,w=700,anchor='start',font='IM Fell English SC',fill='#000',ls=0.5):
    o.append(f'<text x="{x}" y="{y}" font-family="{font}, sans-serif" font-size="{size}" font-weight="{w}" text-anchor="{anchor}" fill="{fill}" letter-spacing="{ls}">{s}</text>')
EL_='Special Elite'
def C(x,y,r=6):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#000" stroke-width="1.3"/>')
def bar(x,y,w,h,s,fs=15):
    FR(x,y,w,h,fill='#000',sw=1)
    T(x+w/2,y+h/2+fs*0.37,s,fs,400,'middle','Pirata One','#fff',1.5 if fs>20 else 1)

# page frames

# titles
bar(24,18,492,30,'BRAIN &amp; BRAWN',27)



# identity (no CHARACTER heading)
def field(x,y,w,label):
    L(x,y+16,x+w,y+16,1)
    T(x,y+8,label,6.5,700,fill='#444')
field(28,56,160,'NAME'); field(196,56,150,'RACE'); field(354,56,158,'BACKGROUND')
field(28,80,90,'AGE'); field(126,80,90,'HEIGHT'); field(224,80,90,'WEIGHT'); field(322,80,90,'EYES'); field(420,80,92,'HAIR')

# stat cards: 8px margins and 8px gaps everywhere (compact)
def card(x,y,name,defn,quirk):
    bar(x,y,244,16,name)
    FR(x,y+16,244,136,sw=1.5)
    # tier 1: NOW / MAX
    R(x+8,y+24,228,40,sw=2)
    T(x+14,y+34,'NOW',7,700,fill='#444'); T(x+230,y+34,'MAX',7,700,anchor='end',fill='#444')
    T(x+122,y+34,'MAX = 10 + MODIFIER − '+quirk,5,600,'middle',EL_,'#666',0.2) if False else None
    L(x+112,y+60,x+126,y+38,1.5)
    # tier 2: label left, formula right on the top line
    R(x+8,y+72,110,36,sw=2); T(x+14,y+82,'MODIFIER',7,700,fill='#444'); T(x+112,y+82,'BASE + GEAR',5,600,'end',EL_,'#666',0.2)
    R(x+126,y+72,110,36,sw=2); T(x+132,y+82,'DEFENSE',7,700,fill='#444'); T(x+230,y+82,'10 + MODIFIER',5,600,'end',EL_,'#666',0.2)
    # tier 3: three equal boxes, equal gaps
    bw=(228-16)/3
    for i,lab in enumerate(('BASE','GEAR',quirk)):
        bx=x+8+i*(bw+8)
        R(bx,y+116,bw,28,sw=1); T(bx+5,y+125,lab,5.5,700,fill='#666')
EL_='Special Elite'
card(24,106,'BRAIN','BRAIN','QUIRKS')
card(272,106,'BRAWN','BRAWN','SCARS')
# MAX formula note sits on the NOW/MAX top line, between the labels
for cx,q in ((24,'QUIRKS'),(272,'SCARS')):
    T(cx+85,106+34,'MAX = 10 + MODIFIER − '+q,5,600,'start',EL_,'#666',0.2)

# slots
S0=266
SH=(292-5*4)/6.0; P=SH+4
LS=['Head','Neck','Right Hand','Right Wrist','Right Ring','Belt']
RS=['Torso','Left Hand','Left Wrist','Left Ring','Legs','Feet']
def slot(x,y,name):
    FR(x,y,150,SH,sw=1.5)
    T(x+5,y+10,name.upper(),7.5,700)
    bx=x+150-6-62; by=y+(SH-18)/2          # one [ / ] box, vertically centred
    R(bx,by,62,18,sw=1.3)
    L(bx+28,by+15,bx+34,by+3,1)
    T(bx+15.5,by-2.5,'BRAIN',5,700,'middle',fill='#444'); T(bx+46.5,by-2.5,'BRAWN',5,700,'middle',fill='#444')
for i,n in enumerate(LS): slot(24,S0+i*P,n)
for i,n in enumerate(RS): slot(366,S0+i*P,n)
# portrait: empty frame, plus catch-your-breath and wealth
PH=292-34-8
FR(184,S0,172,PH,sw=1.5)
R(188,S0+4,164,30,fill='#fff',sw=1.5); R(194,S0+13,12,12,sw=1.5); T(212,S0+22.5,'CATCH YOUR BREATH',8,700)
FR(184,S0+PH+8,172,34); T(190,S0+PH+20,'WEALTH',7.5,700)

# bottom: pack (12) | knacks, scars
bar(24,566,244,16,'PACK')
FR(24,582,244,222)
for i in range(6):
    y=596+i*17
    L(52,y,262,y,0.8); T(30,y-3,str(i+1),7,700,font=EL_)
T(146,698,'SLOTS 7–12: NEED A CONTAINER (POUCH +2, SATCHEL +4, PACK +6)',5,500,'middle',EL_,'#444',0.2)
L(30,702,262,702,0.6,'1 2')
for i in range(6):
    y=714+i*17
    L(52,y,262,y,0.8,'3 2'); T(30,y-3,str(i+7),7,700,font=EL_)
bar(272,566,244,16,'KNACKS')
FR(272,582,244,84)
for i in range(3):
    y=604+i*24
    L(298,y,510,y,0.8); T(278,y-3,str(i+1),7,700,font=EL_)
bar(272,674,244,16,'SCARS &amp; QUIRKS')
FR(272,690,244,114)
for i in range(4):
    y=714+i*26
    L(278,y,462,y,0.8)
    R(472,y-14,9,9); T(485,y-7,'treated',5.5,500,font=EL_,fill='#444')

# right page: no header, 5 rows x 2 cols, 8px gaps, same top/bottom as left page
rows=[('MAKING A CHARACTER','CORE ROLLS'),('ON YOUR TURN','DAMAGE &amp; REST'),('WEAPONS','ARMOR'),('POWERS','GROWING STRONGER'),('GEAR MODIFIERS','ENCUMBRANCE')]
h=(786-4*8)/5
for i,(a_,b_) in enumerate(rows):
    y=18+i*(h+8)
    for x,t in ((540,a_),(790,b_)):
        bar(x,y,242,16,t); FR(x,y+16,242,h-16)

fonts='<style>@font-face{font-family:"IM Fell English SC";src:url(file:///home/claude/bnb/fell.woff2) format("woff2")}@font-face{font-family:"Special Elite";src:url(file:///home/claude/bnb/elite.woff2) format("woff2")}@font-face{font-family:"Pirata One";src:url(file:///home/claude/bnb/pirata.woff2) format("woff2")}</style>'
def svg(body,bg):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{fonts}'+(f'<rect width="{W}" height="{H}" fill="#fff"/>' if bg else '')+body+'</svg>'
open('/home/claude/bnb/layer-frames.svg','w').write(svg(''.join(fr),True))
open('/home/claude/bnb/layer-overlay-wire.svg','w').write(svg(''.join(o),False))
open('/home/claude/bnb/layer-composite.svg','w').write(svg(''.join(fr)+''.join(o),True))
