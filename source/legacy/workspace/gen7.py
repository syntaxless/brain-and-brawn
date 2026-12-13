import re
from geom import *
exec(open('bodies.py').read())
def inner(f):
    s=open(f).read(); return s.split('fill="#fff"/>',1)[1].rsplit('</svg>',1)[0]
def page(name,extra=''):
    return f'<div class="sheet" id="pg-{name}" style="position:relative;width:{W}px;height:{H}px;background:#fff;overflow:hidden"><svg style="position:absolute;left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{inner(f"p-{name}-composite.svg")}</svg>{extra}</div>'
ov=[]
for i,(a_,b_) in enumerate(bodies):
    y=RPY(i)
    for x,t in zip(RPX,(a_,b_)):
        ov.append(f'<div class="bd" style="left:{x+14}px;top:{y+RBAR+6}px;width:{RPW-28}px;height:{RPH-RBAR-12}px">{t}</div>')
css='''
body{margin:0}
.sheet div{position:absolute;box-sizing:border-box;color:#000}
.bd{font:400 12.5px/1.22 'Special Elite',monospace;color:#000!important;overflow:hidden;display:flex;flex-direction:column;justify-content:center}
.bd p{margin:0 0 4px}
.bd b{font-weight:700}
.bd ol{margin:0 0 4px;padding-left:20px}
.bd li{margin:0}
.bd table{border-collapse:collapse;width:100%;font-size:12px;line-height:1.22}
.bd th{font:400 1.1em 'IM Fell English SC',serif;text-align:left;border-bottom:1.2px solid #000;padding:0 6px 2px 4px}
.bd tr:nth-child(odd):not(:first-child) td{background:#e4e4e4}
.bd td{padding:1.5px 6px 1.5px 4px}
.bd td,.bd th{white-space:nowrap}
.pages{display:flex;gap:24px;align-items:flex-start}
'''
body=f'<div class="pages">{page("sheet")}{page("ref","".join(ov))}</div>'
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IM+Fell+English+SC&amp;family=Special+Elite&amp;family=Trade+Winds&amp;display=swap">
<style>
{css}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{2*W+24},"height":{H}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open('project/Main.dc.html','w').write(html)
