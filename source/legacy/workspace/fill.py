import re
from playwright.sync_api import sync_playwright
K=1187/1024.0
src=open('/home/claude/bnb/final.html').read()
o=[]
def ink(x,y,s,size=21,w=None,center=False,color='#1b2a52'):
    st=f'left:{x}px;top:{y}px;font-size:{size}px;'
    if w: st+=f'width:{w}px;'
    if center: st+='text-align:center;'
    o.append(f'<div class="ink" style="{st}">{s}</div>')
def line_text(x,y_line,s,size=22): ink(x,round(y_line*K-size+0,1),s,size)
# stat cards (new layout)
def cardvals(cx,now,mx,mod,df,base,gear,third):
    X=cx+8; t=round(106*K+7,1); t2=t+70; t3=t2+62
    ink(X+8,t+15,now,28,w=143,center=True); ink(X+167,t+15,mx,28,w=143,center=True)
    ink(X+8,t2+14,mod,26,w=139,center=True); ink(X+171,t2+14,df,26,w=139,center=True)
    for i,v in enumerate((base,gear,third)): ink(X+i*111+4,t3+11,v,21,w=88,center=True)
cardvals(43,'5','7','−3','7','−2','−1','0')
cardvals(410,'11','14','+5','15','+2','+3','1')
# slots
rowsy=[(272,58),(352,58),(431,55),(506,57),(584,54),(657,54)]
L=['Head','Neck','Right Hand','Right Wrist','Right Ring','Belt']
R=['Torso','Left Hand','Left Wrist','Left Ring','Legs','Feet']
items={'Head':('Iron cap','0','+1'),'Neck':('Cursed charm','−1','0'),'Right Hand':('Sword (1d6)','0','0'),
 'Belt':('Belt pouch (+2)','0','0'),
 'Torso':('Padded vest','0','+1'),'Left Hand':('Shield','0','+1'),'Legs':('Trousers','0','0'),'Feet':('Boots','0','0')}
for names,x in ((L,37),(R,544)):
    for n,(y0,h0) in zip(names,rowsy):
        y=y0*K; h=h0*K
        it=items.get(n)
        if not it: continue
        ink(x+10,round(y+h*0.5,1),it[0],21,w=105)
        sx=x+200-6-(2*25+3)
        for k,v in enumerate(it[1:]):
            if v!='0': ink(sx+k*28,round(y+7,1),v,19,w=25,center=True)
# gold, guard
ink(266+62,round(686*K+4,1),'45',25,w=50,center=True)

# character
line_text(110,766,'Mara Voss'); line_text(96,788,'Human'); line_text(150,810,'Soldier'); line_text(138,831,'Held the gate at Karn')
line_text(78,851,'29',21); line_text(214,851,"5'9\"",21); line_text(328,851,'160 lb',21)
line_text(88,872,'Gray',21); line_text(260,872,'Black, braided',21)
line_text(172,893,'Burn scar, left forearm',21)
line_text(110,947,'Drill, tactics, war stories',21)
# pack
for y,s in ((766,'Rations (bundle of 6)'),(789,'Lights (bundle of 6)'),(810.5,'Rope, 50 ft'),(831,'Waterskin'),(851,'Whetstone')):
    line_text(436,y,s)
for y,s in ((906,'Flint and tinder'),(933.5,'Silver whistle')):
    line_text(436,y,s)
css="@font-face{font-family:'Hand';src:url(file:///home/claude/bnb/caveat.woff2) format('woff2');font-weight:600}.ink{position:absolute;font-family:'Hand',cursive;font-weight:600;color:#1b2a52;line-height:1;white-space:nowrap}"
html=src.replace('</style>',css+'</style>')
# insert overlay before closing sheet div: find last '</div>' before </body>
idx=html.rfind('</div>')
html=html[:idx]+''.join(o)+html[idx:]
open('/home/claude/bnb/filled.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1536,'height':1187},device_scale_factor=2)
    pg.goto('file:///home/claude/bnb/filled.html'); pg.wait_for_timeout(1500)
    pg.screenshot(path='/home/claude/bnb/Example-character-Mara-Voss.png')
