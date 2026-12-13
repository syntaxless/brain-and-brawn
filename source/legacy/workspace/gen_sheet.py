import json,sys
ART=sys.argv[1] if len(sys.argv)>1 else '/_blob/PLACEHOLDER'
W,H=1536,1187
K=H/1024.0
def Y(v): return round(v*K,1)
o=[]
def put(s): o.append(s)
def box(x,y,w,h,style='',inner='',cls=''):
    put(f'<div class="{cls}" style="left:{x}px;top:{Y(y)}px;width:{w}px;height:{round(h*K,1)}px;{style}">{inner}</div>')
def txt(x,y,s,cls,style='',w=None,h=None):
    ws=f'width:{w}px;' if w else ''
    hs=f'height:{round(h*K,1)}px;' if h else ''
    put(f'<div class="{cls}" style="left:{x}px;top:{Y(y)}px;{ws}{hs}{style}">{s}</div>')
def rawy(x,y,s,cls,style='',w=None):  # y already in board px
    ws=f'width:{w}px;' if w else ''
    put(f'<div class="{cls}" style="left:{x}px;top:{y}px;{ws}{style}">{s}</div>')

# ---- titles
txt(110,23,'BRAIN &amp; BRAWN','ttl','text-align:center;width:570px;height:%spx;line-height:%spx'%(round(42*K,1),round(42*K,1)))
txt(855,23,'QUICK REFERENCE','ttl','text-align:center;width:570px;height:%spx;line-height:%spx'%(round(42*K,1),round(42*K,1)))

# ---- stat cards (new layout): cover the art interior, redraw
def cover(cx):
    put(f'<div style="left:{cx-3}px;top:{Y(106)}px;width:339px;height:{round(151*K,1)}px;background:#fff"></div>')
def bb(x,y,w,h,lab,note=None,right=None,th=3):
    put(f'<div style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:{th}px solid #000;background:#fff"></div>')
    put(f'<div class="cap" style="left:{x+8}px;top:{y+7}px;font-size:{11.5 if th==3 else 9.5}px">{lab}</div>')
    if note: put(f'<div class="cap en" style="left:{x+8}px;top:{y+h-15}px;font-size:8.5px;color:#666!important">{note}</div>')
    if right: put(f'<div class="cap" style="left:{x+w-8}px;top:{y+7}px;transform:translateX(-100%);font-size:11.5px">{right}</div>')
def card(cx,name,quirk):
    x0=cx-12
    txt(x0,80,name.upper(),'hd','width:352px;text-align:center;height:%spx;line-height:%spx;font-size:24px'%(round(21*K,1),round(21*K,1)))
    cover(cx)
    X=cx+8; t=Y(106)+7           # content origin
    bb(X,t,318,62,'NOW',note='MAX = 10 + MODIFIER &#8722; '+quirk,right='MAX')
    put(f'<div style="left:{X+159}px;top:{t+8}px;width:0;height:32px;border-left:2px solid #000;transform:rotate(25deg)"></div>')
    t2=t+70
    bb(X,t2,155,54,'MODIFIER',note='BASE + GEAR')
    bb(X+163,t2,155,54,name.upper()+' DEFENSE',note='10 + MODIFIER')
    t3=t2+62
    for i,l in enumerate(('BASE','GEAR',quirk)):
        bb(X+i*111,t3,96,34,l,th=2)
card(43,'Brain','QUIRKS')
card(410,'Brawn','SCARS')
# ---- slots
LS=[('Head',True),('Neck',False),('Right Hand',True),('Right Wrist',True),('Right Ring',False),('Belt',False)]
RS=[('Torso',True),('Left Hand',True),('Left Wrist',True),('Left Ring',False),('Legs',True),('Feet',True)]
rowsy=[(272,58),(352,58),(431,55),(506,57),(584,54),(657,54)]
def slot(x,y0,h0,name,g):
    y=round(y0*K,1);h=round(h0*K,1);w=200
    put(f'<div class="sl" style="left:{x+6}px;top:{y+3}px">{name.upper()}</div>')
    n=3 if g else 2
    labs=['BRAIN','BRAWN']
    bw=25;gap=3
    sx=x+w-6-(2*bw+gap)
    for i,l in enumerate(labs):
        bxx=sx+i*(bw+gap)
        put(f'<div class="mb" style="left:{bxx}px;top:{y+6}px;width:{bw}px;height:22px"></div>')
for (n,g),(y0,h0) in zip(LS,rowsy): slot(37,y0,h0,n,g)
for (n,g),(y0,h0) in zip(RS,rowsy): slot(544,y0,h0,n,g)
put(f'<div style="left:262px;top:{Y(276)}px;width:246px;height:34px;border:3px solid #000;background:#fff"></div>')
put(f'<div style="left:272px;top:{Y(276)+9}px;width:14px;height:14px;border:2px solid #000;background:#fff"></div>')
put(f'<div class="sl" style="left:294px;top:{Y(276)+4}px;font-size:18px">CATCH YOUR BREATH</div>')
put(f'<div class="lc en" style="left:294px;top:{Y(276)+22}px;font-size:8.5px;font-weight:500">once per delve &#183; 1d6 Brain or 1d6 Brawn</div>')
put(f'<div class="lc" style="left:262px;top:{Y(276)+44}px;width:246px;text-align:center;font-size:9px;line-height:1.5;white-space:normal">SLOT BOXES: BRAIN &#183; BRAWN<br>Write each item&#8217;s Brain / Brawn, like 0 / +2</div>')
# gold, guard
for x,w,l in ((266,119,'WEALTH'),(405,116,'NOTES')):
    put(f'<div class="sl" style="left:{x+10}px;top:{Y(686)}px;height:{round(32*K,1)}px;line-height:{round(32*K,1)}px;font-size:19px">{l}</div>')

# ---- header bars (left bottom)
def bar(x,y,h,s,fs=20,w=350):
    put(f'<div class="hd" style="text-align:center;width:{w}px;left:{x}px;top:{Y(y)}px;height:{round(h*K,1)}px;line-height:{round(h*K,1)}px;font-size:{fs}px">{s}</div>')
bar(33,727,19,'CHARACTER',w=351)
bar(33,912,19,'KNACKS',w=351)
bar(402,727,19,'PACK',w=347)
bar(402,868,19,'EXTRA SLOTS &#183; containers',w=347)

# ---- character lines (y orig): captions above line at left
cl=[(766,[('NAME',46,372)]),(788,[('RACE',46,372)]),(810,[('BACKGROUND',46,372)]),(831,[('REPUTATION',46,372)]),
    (851,[('AGE',46,144),('HEIGHT',160,259),('WEIGHT',273,372)]),(872,[('EYES',46,199),('HAIR',215,372)]),(893,[('SCARS &amp; QUIRKS',46,372)])]
for y,segs in cl:
    for l,a,b in segs:
        put(f'<div class="lc" style="left:{a+2}px;top:{round(y*K-15,1)}px">{l}</div>')
# knacks
put(f'<div class="lc" style="left:48px;top:{round(947*K-15,1)}px">KNACK 1</div>')
put(f'<div class="lc" style="left:48px;top:{round(972.5*K-15,1)}px">KNACK 2</div>')
put(f'<div class="lc" style="left:{210}px;top:{round(972.5*K-15,1)}px">KNACK 3</div>')
put(f'<div class="tk" style="left:206px;top:{round(972.5*K-14,1)}px;height:14px"></div>')
# pack
for i,y in enumerate((766,789,810.5,831,851)):
    put(f'<div class="lc en" style="left:418px;top:{round(y*K-15,1)}px">{i+1}</div>')
put(f'<div class="lc en" style="left:582px;top:{round(851*K-15,1)}px">6</div>')
put(f'<div class="tk" style="left:576px;top:{round(851*K-14,1)}px;height:14px"></div>')
for i,y in enumerate((906,933.5)):
    put(f'<div class="lc en" style="left:418px;top:{round(y*K-15,1)}px">{i+7}</div>')
put(f'<div class="lc en" style="left:418px;top:{round(963*K-15,1)}px">9</div>')
put(f'<div class="lc en" style="left:582px;top:{round(963*K-15,1)}px">10</div>')
put(f'<div class="tk" style="left:576px;top:{round(963*K-14,1)}px;height:14px"></div>')

# ---- right page
def rhead(col,y,h,s):
    x=786 if col==0 else 1162
    wd=349 if col==0 else 344
    put(f'<div class="hd" style="text-align:center;width:{wd}px;left:{x}px;top:{Y(y)}px;height:{round(h*K,1)}px;line-height:{round(h*K,1)}px;font-size:21px">{s}</div>')
def rbody(col,y,h,html):
    x=786 if col==0 else 1162
    w=349 if col==0 else 344
    put(f'<div class="bd" style="left:{x+12}px;top:{Y(y)+5}px;width:{w-22}px;height:{round(h*K,1)-8}px">{html}</div>')
rows=[(80,26,112,142),(266,30,302,145),(459,29,494,145),(651,28,685,130),(826,27,859,121)]
heads=[('THE CORE ROLL','MAKING A CHARACTER'),('ON YOUR TURN','DAMAGE &amp; REST'),('WEAPONS','ARMOR'),('POWERS','GROWING STRONGER'),('GEAR MODIFIERS','CARRYING ROOM')]
for (hy,hh,by,bh),(a,b) in zip(rows,heads):
    rhead(0,hy,hh,a); rhead(1,hy,hh,b)
B=lambda s:'<b>%s</b>'%s
bodies=[
 ('<p>Roll <b>1d20 + your Brain or Brawn Modifier</b>. Meet or beat the DC to succeed.</p>'
  '<p><b>DC:</b> Easy 8 &#183; Standard 12 &#183; Hard 16 &#183; Heroic 20. Against a foe: its Defense.</p>'
  '<p><b>Nat 20:</b> always succeed, with a bonus. <b>Nat 1:</b> always fail, with a complication.</p>'
  '<p><b>Advantage:</b> 2d20, keep higher. <b>Disadvantage:</b> 2d20, keep lower. They never stack; one of each cancels.</p>',
  '<ol><li><b>Set Base:</b> both start at +0. Shift points between them (+1 one, &#8722;1 the other, &#8722;5 to +5).</li>'
  '<li>Pick a background or roll <b>1d12</b>: a Knack and a starting item.</li>'
  '<li>Roll <b>3d6 &#215; 10</b> Wealth.</li>'
  '<li>Buy gear and fill your slots.</li>'
  '<li>Name yourself; add one thing everyone knows.</li></ol>'
  '<p>Max Brain = 10 + Brain Modifier. Max Brawn = 10 + Brawn Modifier. Defense = 10 + Modifier.</p>'),
 (''
  '<p><b>Brain attack:</b> 1d20 + Brain vs foe&#8217;s Brain Defense. Focus die off its Brain (1, 1d4, 1d6, 1d8). At 0 it flees.</p>'
  '<p><b>Brawn attack:</b> 1d20 + Brawn vs foe&#8217;s Brawn Defense. Weapon die off its Brawn.</p>'
  '<p><b>Foes&#8217; turn:</b> the Referee rolls 1d20 + Attack vs your Defense. You roll nothing.</p>'
  '<p><b>Flee:</b> 1d20 + Brawn vs the best foe&#8217;s Brawn Defense.</p>',
  '<p>Max = 10 + Modifier &#8722; Quirks or Scars.</p>'
  '<p><b>Brain Dead (Brain 0):</b> shattered; lost for good in an hour unless calmed.</p>'
  '<p><b>Dead (Brawn 0):</b> down; dead in 10 min unless tended.</p>'
  '<p>Either way you wake at 1, Max &#8722;1, and roll a quirk or scar. 100 at base treats one.</p>'
  '<p><b>Catch Your Breath:</b> once per delve, 1d6 Brain or 1d6 Brawn. <b>Rest:</b> camp half back, safe bed all back.</p>'),
 ('<table><tr><th>Weapon</th><th>Dmg</th><th>Hands</th><th>Cost</th></tr>'
  '<tr><td>Fists, rock</td><td>1</td><td>1</td><td>0</td></tr>'
  '<tr><td>Light (dagger, sling)</td><td>1d4</td><td>1</td><td>5</td></tr>'
  '<tr><td>Standard (sword, pistol)</td><td>1d6</td><td>1</td><td>15</td></tr>'
  '<tr><td>Bow or carbine</td><td>1d6</td><td>2</td><td>20</td></tr>'
  '<tr><td>Heavy ranged (rifle)</td><td>1d8</td><td>2</td><td>40</td></tr>'
  '<tr><td>Two-hander (maul)</td><td>1d8</td><td>2</td><td>40</td></tr></table>',
  '<table style="font-size:11.4px"><tr><th>Armor</th><th>Brain/Brawn</th><th>Cost</th><th>Slot</th></tr>'
  '<tr><td>Cap, helm</td><td>0/+1</td><td>50</td><td>Head</td></tr>'
  '<tr><td>Padded, leather, vest</td><td>0/+1</td><td>50</td><td>Torso</td></tr>'
  '<tr><td>Chain, armored coat</td><td>0/+2</td><td>200</td><td>Torso</td></tr>'
  '<tr><td>Plate, powered frame</td><td>0/+3</td><td>450</td><td>Torso + Legs</td></tr>'
  '<tr><td>Shield</td><td>0/+1</td><td>50</td><td>One hand</td></tr>'
  '<tr><td>Bracers</td><td>0/+1</td><td>50</td><td>One wrist</td></tr></table><p>Charm, hood or implant: +1/0, 50.</p>'),
 ('<p>Magic, tech, psionics or miracles. Anyone can try.</p>'
  '<p>Roll <b>1d20 + Brain vs DC 12</b>. Costs 1 Brain. Fail: it backfires and you lose 1d4 Brain more. Nat 20: free, at its best.</p>'
  '<p><b>One-shot</b> (scroll): used up. <b>Charged device</b> (wand): 1d6 charges, spend one instead of Brain. <b>Source book:</b> 3 powers, reusable.</p>',
  '<p><b>No levels.</b> Treasure is how you grow. Prices use your setting&#8217;s money. Bring it home alive and spend it at base.</p>'
  '<p><b>Train:</b> pay 100 &#215; the new Modifier to raise Brain or Brawn by 1 (max +5 before gear).</p>'
  '<p><b>Gear:</b> a +N item costs 50 &#215; N &#215; N (+1 is 50, +2 is 200, +3 is 450).</p>'
  '<p><b>Knacks:</b> up to 3. 150 for a teacher or manual.</p>'
  ''),
 ('<p>Every item is written <b>Brain / Brawn</b>, like 0/+2 or &#8722;5/+3. Write the two numbers in its slot&#8217;s boxes and the totals in your <b>Gear</b> boxes.</p>'
  '<p>Gear moves your Modifier, Max and Defense but never your current points. Cursed items stick. Pack items do nothing.</p>',
  '<p><b>Pack:</b> 6 slots. Belt pouch +2, satchel +4, backpack +6, pack animal +4, cart +12.</p>'
  '<p><b>Stashes</b> (not on you): lockbox 4, chest 8, safe 12, vault 20.</p>'
  '<p>Two-hander fills both hands. Plate fills Torso + Legs. 6 small things share a slot.</p>')]
for (hy,hh,by,bh),(a,b) in zip(rows,bodies):
    rbody(0,by,bh,a); rbody(1,by,bh,b)

css='''
body{margin:0}
.art{position:absolute;left:0;top:0;width:%dpx;height:%dpx}
.sheet div{position:absolute;box-sizing:border-box;color:#000}
.ttl{font:400 52px 'Pirata One',serif;color:#fff!important;letter-spacing:.05em;white-space:nowrap}
.hd{font:400 21px 'Pirata One',serif;color:#fff!important;letter-spacing:.06em;white-space:nowrap}
.capw{font:700 10.5px/1 'IM Fell English SC',serif;color:#fff!important;letter-spacing:.06em;white-space:nowrap}
.cap{font:700 11px/1 'IM Fell English SC',serif;color:#333!important;letter-spacing:.06em;white-space:nowrap}
.op{font:700 30px 'IM Fell English SC',serif;text-align:center}
.pip{width:22px;height:22px;border:2px solid #000;border-radius:50%%;background:#fff}
.sl{font:400 17px/1 'Pirata One',serif;letter-spacing:.05em;white-space:nowrap}
.mc{font:700 8px/1 'IM Fell English SC',serif;color:#333!important;text-align:center;letter-spacing:.04em}
.mb{border:1.5px solid #000;background:#fff}
.ln{border-top:1.2px solid #000;height:0}
.lc{font:700 9.5px/1 'IM Fell English SC',serif;color:#444!important;letter-spacing:.05em;white-space:nowrap}
.en{font-family:'Special Elite',monospace!important;font-weight:400!important}
.tk{border-left:1.2px solid #000;width:0}
.bd{font:400 12.2px/1.26 'Special Elite',monospace;color:#000!important;overflow:hidden}
.bd p{margin:0 0 3px}
.bd b{font-weight:700}
.bd ol{margin:0 0 3px;padding-left:16px}
.bd li{margin:0}
.bd table{border-collapse:collapse;width:100%%;font-size:12px;line-height:1.3}
.bd th{font:400 1.1em 'IM Fell English SC',serif;text-align:left;border-bottom:1.2px solid #000;padding:0 3px 1px 0}
.bd td{padding:1px 3px 1px 0}
.bd td,.bd th{white-space:nowrap}
''' % (W,H)
html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Brain &amp; Brawn Character Sheet and Quick Reference</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IM+Fell+English+SC&amp;family=Special+Elite&amp;family=Pirata+One&amp;display=swap">
<style>
{css}
</style>
</helmet>
<div class="sheet" style="position:relative;width:{W}px;height:{H}px;background:#fff;overflow:hidden">
<img class="art" src="{ART}" alt="">
{chr(10).join(o)}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{W},"height":{H}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open('/home/claude/bnb/project/Main.dc.html','w').write(html)
print(len(html))
