from playwright.sync_api import sync_playwright
from geom import *
src=open('/home/claude/bnb/final.html').read()
o=[]
def ink(cx,cy,s,size=21,left=None,w=None):
    st=f'top:{cy*S-size*0.55:.1f}px;font-size:{size}px;'
    if left is not None: st+=f'left:{left*S:.1f}px;'
    else: st+=f'left:{cx*S-w/2:.1f}px;width:{w}px;text-align:center;'
    o.append(f'<div class="ink" style="{st}">{s}</div>')
def card(x,y,now,mx,mod,df,base,gear,third):
    ink(x+60,y+51,now,28,w=100); ink(x+178,y+51,mx,28,w=100)
    ink(x+63,y+97.5,mod,26,w=100); ink(x+181,y+97.5,df,26,w=100)
    bw=(228-16)/3
    for i,v in enumerate((base,gear,third)): ink(x+8+i*(bw+8)+bw/2+9,y+135,v,21,w=60)
card(CARD_X[0],CY,'5','7','−3','7','−2','−1','0')
card(CARD_X[1],CY,'11','14','+5','15','+2','+3','1')
items={'Head':('Iron cap','0','+1'),'Neck':('Cursed charm','−1','0'),'Right Hand':('Sword (1d6)','0','0'),
 'Belt':('Belt pouch (+2)','0','0'),'Torso':('Padded vest','0','+1'),'Left Hand':('Shield','0','+1'),'Legs':('Trousers','0','0'),'Feet':('Boots','0','0')}
LS=['Head','Neck','Right Hand','Right Wrist','Right Ring','Belt']
RS=['Torso','Left Hand','Left Wrist','Left Ring','Legs','Feet']
for names,x in ((LS,SLOT_X[0]),(RS,SLOT_X[1])):
    for i,n in enumerate(names):
        it=items.get(n)
        if not it: continue
        y=S0+i*SP
        ink(0,y+SH-9.5,it[0],18,left=x+6)
        bx=x+SW-6-62; by=y+(SH-18)/2
        ink(bx+15.5,by+9,it[1],19,w=34); ink(bx+46.5,by+9,it[2],19,w=34)
ink(0,WEALTH_Y+24,'45',27,left=PORT_X+70)
w1=(HW-28)/3; w2=(HW-4*12)/5
def f(i,row,lw,s,w,y): ink(0,y+10.5,s,20,left=LX+i*(w+(14 if row==1 else 12))+lw)
f(0,1,33,'Mara Voss',w1,ID1); f(1,1,33,'Human',w1,ID1); f(2,1,66,'Soldier',w1,ID1)
f(0,2,24,'29',w2,ID2); f(1,2,38,"5'9\"",w2,ID2); f(2,2,40,'160 lb',w2,ID2); f(3,2,28,'Gray',w2,ID2); f(4,2,28,'Black braids',w2,ID2)
bt=P0+16
for i,s in enumerate(['Rations (bundle of 6)','Lights (bundle of 6)','Rope, 50 ft','Waterskin','Whetstone']): ink(0,bt+17+19*i-7,s,18,left=LX+32)
for i,s in enumerate(['Flint and tinder','Silver whistle']): ink(0,bt+147+19*i-7,s,18,left=LX+32)
KX=LX+CW+G; SY=P0+16+84+G
ink(0,P0+16+22-8,'Drill, tactics, war stories',19,left=KX+28)
ink(0,SY+16+24-8,'Burn scar, left forearm',19,left=KX+10)
css="@font-face{font-family:'Hand';src:url(file:///home/claude/bnb/caveat.woff2) format('woff2');font-weight:600}.ink{position:absolute;font-family:'Hand',cursive;font-weight:600;color:#1b2a52;line-height:1;white-space:nowrap}"
html=src.replace('</style>',css+'</style>')
idx=html.rfind('</div>')
html=html[:idx]+''.join(o)+html[idx:]
open('/home/claude/bnb/filled.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1536,'height':1187},device_scale_factor=2)
    pg.goto('file:///home/claude/bnb/filled.html'); pg.wait_for_timeout(1500)
    pg.screenshot(path='/home/claude/bnb/Example-character-Mara-Voss.png')
