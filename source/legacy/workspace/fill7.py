from playwright.sync_api import sync_playwright
from geom import *
src=open('/home/claude/bnb/final.html').read()
o=[]
def ink(cx,cy,s,size=24,left=None,w=None):
    size=size*0.6
    st=f'top:{cy-size*0.55:.1f}px;font-size:{size}px;'
    st+= f'left:{left:.1f}px;' if left is not None else f'left:{cx-w/2:.1f}px;width:{w}px;text-align:center;'
    o.append(f'<div class="ink" style="{st}">{s}</div>')
def card(x,y,now,mx,mod,df,base,gear,third):
    y=y+(CBAR-20)
    ink(x+95,y+60,now,40,w=140); ink(x+285,y+60,mx,40,w=140)
    ink(x+98,y+123,mod,34,w=120); ink(x+282,y+123,df,34,w=120)
    bw=(360-16)/3
    for i,v in enumerate((base,gear,third)): ink(x+10+i*(bw+8)+bw/2+14,y+174,v,26,w=60)
card(LX,CY,'5','7','−3','7','−2','−1','0'); card(RX,CY,'11','14','+5','15','+2','+3','1')
items={'Head':('Iron cap','0','+1'),'Neck':('Cursed charm','−1','0'),'Right Hand':('Sword (1d6)','0','0'),'Belt':('Belt pouch (+2)','0','0'),'Torso':('Padded vest','0','+1'),'Left Hand':('Shield','0','+1'),'Legs':('Trousers','0','0'),'Feet':('Boots','0','0')}
LS=['Head','Neck','Right Hand','Right Wrist','Right Ring','Belt']; RS=['Torso','Left Hand','Left Wrist','Left Ring','Legs','Feet']
for names,x in ((LS,SLOT_X[0]),(RS,SLOT_X[1])):
    for i,n in enumerate(names):
        it=items.get(n)
        if not it: continue
        y=S0+i*SP; ink(0,y+SH-12,it[0],23,left=x+11)
        bx=x+SW-8-92; by=y+(SH-26)/2+3
        ink(bx+23,by+14,it[1],25,w=40); ink(bx+69,by+14,it[2],25,w=40)
ink(0,WEALTH_Y+28,'45',32,left=PORT_X+98)
w1=(768-28)/3; w2=(768-48)/5
def f(i,row,lw,s,w,y,size=26): ink(0,y+13,s,size,left=LX+i*(w+(14 if row==1 else 12))+lw)
f(0,1,50,'Mara Voss',w1,ID1); f(1,1,50,'Human',w1,ID1); f(2,1,94,'Soldier',w1,ID1)
f(0,2,36,'29',w2,ID2); f(1,2,56,"5'9\"",w2,ID2); f(2,2,58,'160 lb',w2,ID2); f(3,2,42,'Gray',w2,ID2); f(4,2,44,'Black braids',w2,ID2,17)
bt=P0+BAR
for i,s in enumerate(['Rations (bundle of 6)','Lights (bundle of 6)','Rope, 50 ft','Waterskin','Whetstone']): ink(0,bt+20+22*i-10,s,22,left=LX+40)
for i,s in enumerate(['Flint and tinder','Silver whistle']): ink(0,bt+178+22*i-10,s,22,left=LX+40)
ink(0,bt+30-11,'Drill, tactics, war stories',22,left=RX+34)
ink(0,bt+KN_H+8+BAR+28-11,'Burn scar, left forearm',22,left=RX+14)
css="@font-face{font-family:'Hand';src:url(file:///home/claude/bnb/rocksalt.woff2) format('woff2')}.ink{position:absolute;font-family:'Hand',cursive;font-weight:400;color:#1b2a52;line-height:1;white-space:nowrap}"
html=src.replace('</style>',css+'</style>')
i=html.index('id="pg-ref"'); j=html.rfind('</div>',0,i)  # end of sheet div
html=html[:j]+''.join(o)+html[j:]
open('/home/claude/bnb/filled.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1700,'height':1100},device_scale_factor=2)
    pg.goto('file:///home/claude/bnb/filled.html'); pg.wait_for_timeout(1500)
    pg.locator('#pg-sheet').screenshot(path='/home/claude/bnb/Example-character-Mara-Voss.png')
