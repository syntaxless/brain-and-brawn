import re,base64,sys
S=1536/1056.0
W,H=1536,1187
svg=open('/home/claude/bnb/layer-composite.svg').read()
inner=svg.split('fill="#fff"/>',1)[1].rsplit('</svg>',1)[0].replace('fill="#eee"','fill="#fff"')
b64=base64.b64encode(open('/home/claude/bnb/sil.png','rb').read()).decode()
ih=172; iw=ih*214/410
sil=''
# panel text
bodies=[
 ('<ol><li><b>Set Base:</b> both start at +0. Shift points between them (+1 one, &#8722;1 the other, &#8722;5 to +5).</li>'
  '<li>Pick a background or roll <b>1d12</b>: a Knack and a starting item.</li>'
  '<li>Roll <b>3d6 &#215; 10</b> Wealth.</li>'
  '<li>Buy gear and fill your slots.</li>'
  '<li>Name yourself; add one thing everyone knows.</li></ol>'
  '<p>Max Brain = 10 + Brain Modifier. Max Brawn = 10 + Brawn Modifier. Defense = 10 + Modifier.</p>',
  '<p>Roll <b>1d20 + your Brain or Brawn Modifier</b>. Meet or beat the DC to succeed.</p>'
  '<p><b>DC:</b> Easy 8 &#183; Standard 12 &#183; Hard 16 &#183; Heroic 20. Against a foe: its Defense.</p>'
  '<p><b>Nat 20:</b> always succeed, with a bonus. <b>Nat 1:</b> always fail, with a complication.</p>'
  '<p><b>Advantage:</b> 2d20, keep higher. <b>Disadvantage:</b> 2d20, keep lower. They never stack; one of each cancels.</p>'),
 ('<p><b>Brain attack:</b> 1d20 + Brain vs foe&#8217;s Brain Defense. Focus die off its Brain (1, 1d4, 1d6, 1d8). At 0 it flees.</p>'
  '<p><b>Brawn attack:</b> 1d20 + Brawn vs foe&#8217;s Brawn Defense. Weapon die off its Brawn.</p>'
  '<p><b>Foes&#8217; turn:</b> the Referee rolls 1d20 + Attack vs your Defense. You roll nothing.</p>'
  '<p><b>Flee:</b> 1d20 + Brawn vs the best foe&#8217;s Brawn Defense.</p>',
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
  '<table><tr><th>Armor</th><th>Brain/Brawn</th><th>Cost</th><th>Slot</th></tr>'
  '<tr><td>Cap, helm</td><td>0/+1</td><td>50</td><td>Head</td></tr>'
  '<tr><td>Padded, vest</td><td>0/+1</td><td>50</td><td>Torso</td></tr>'
  '<tr><td>Chain, coat</td><td>0/+2</td><td>200</td><td>Torso</td></tr>'
  '<tr><td>Plate, frame</td><td>0/+3</td><td>450</td><td>Torso + Legs</td></tr>'
  '<tr><td>Shield</td><td>0/+1</td><td>50</td><td>One hand</td></tr>'
  '<tr><td>Bracers</td><td>0/+1</td><td>50</td><td>One wrist</td></tr></table><p>Charm, hood or implant: +1/0, 50.</p>'),
 ('<p>Magic, tech, psionics or miracles. Anyone can try.</p>'
  '<p>Roll <b>1d20 + Brain vs DC 12</b>. Costs 1 Brain. Fail: it backfires and you lose 1d4 Brain more. Nat 20: free, at its best.</p>'
  '<p><b>One-shot</b> (scroll): used up. <b>Charged device</b> (wand): 1d6 charges, spend one instead of Brain. <b>Source book:</b> 3 powers, reusable.</p>',
  '<p><b>No levels.</b> Treasure is how you grow. Prices use your setting&#8217;s money. Bring it home alive and spend it at base.</p>'
  '<p><b>Train:</b> pay 100 &#215; the new Modifier to raise Brain or Brawn by 1 (max +5 before gear).</p>'
  '<p><b>Gear:</b> a +N item costs 50 &#215; N &#215; N (+1 is 50, +2 is 200, +3 is 450).</p>'
  '<p><b>Knacks:</b> up to 3. 150 for a teacher or manual.</p>'),
 ('<p>Every item is written <b>Brain / Brawn</b>, like 0/+2 or &#8722;5/+3. Write the two numbers in its slot&#8217;s box and the totals in your <b>Gear</b> boxes.</p>'
  '<p>Gear moves your Modifier, Max and Defense but never your current points. Cursed items stick. Pack items do nothing.</p>',
  '<p><b>Pack:</b> 6 slots. Belt pouch +2, satchel +4, backpack +6, pack animal +4, cart +12.</p>'
  '<p><b>Stashes</b> (not on you): lockbox 4, chest 8, safe 12, vault 20.</p>'
  '<p>Two-hander fills both hands. Plate fills Torso + Legs. 6 small things share a slot.</p>')]
from geom import *
W,H=1536,1187
ov=[]
for i,(a_,b_) in enumerate(bodies):
    y=RPY(i)
    for x,t in zip(RPX,(a_,b_)):
        ov.append(f'<div class="bd" style="left:{x*S+12:.1f}px;top:{(y+16)*S+6:.1f}px;width:{RPW*S-24:.1f}px;height:{(RPH-16)*S-10:.1f}px">{t}</div>')
css='''
body{margin:0}
.sheet div{position:absolute;box-sizing:border-box;color:#000}
.bd{font:400 13.6px/1.25 'Special Elite',monospace;color:#000!important;overflow:hidden;display:flex;flex-direction:column;justify-content:center}
.bd p{margin:0 0 3px}
.bd b{font-weight:700}
.bd ol{margin:0 0 3px;padding-left:17px}
.bd li{margin:0}
.bd table{border-collapse:collapse;width:100%;font-size:13px;line-height:1.3}
.bd th{font:400 1.1em 'IM Fell English SC',serif;text-align:left;border-bottom:1.2px solid #000;padding:0 6px 2px 4px}
.bd tr:nth-child(odd):not(:first-child) td{background:#e4e4e4}
.bd td{padding:2px 6px 2px 4px}
.bd td,.bd th{white-space:nowrap}
'''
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
<svg style="position:absolute;left:0;top:0" width="{W}" height="{H}" viewBox="0 0 1056 816" xmlns="http://www.w3.org/2000/svg">{inner}{sil}</svg>
{chr(10).join(ov)}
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
