import re,base64,json,io,sys
from PIL import Image
skin=sys.argv[1]; A=json.load(open(f'skins/{skin}/app.json'))
s=open(A['svg']).read()
inner=re.sub(r'^<svg[^>]*>','',s); inner=re.sub(r'<style>.*?</style>','',inner,flags=re.S); inner=inner.replace('<rect width="816" height="1056" fill="#fff"/>','',1); inner=inner.rsplit('</svg>',1)[0]
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
fonts={'ts':b(A['head'][1]),'fell':b(A['label'][1]),'elite':b(A['body'][1]),'salt':b('rocksalt.woff2')}
import geom
g={k:getattr(geom,k) for k in dir(geom) if k.isupper() and not callable(getattr(geom,k))}; g['SLOT_X']=list(geom.SLOT_X)
im=Image.open(A['page2']).convert('L').resize((2550,3300)); bio=io.BytesIO(); im.save(bio,'JPEG',quality=88); p2=base64.b64encode(bio.getvalue()).decode()
t=open('app/template.html').read()
miss=[]
for a,c in A['app_replace']:
    if a in t: t=t.replace(a,c)
    else: miss.append(a)
if miss: print('app misses',miss)
t=t.replace("'Trade Winds'","'"+A['head'][0]+"'").replace("'IM Fell English SC'","'"+A['label'][0]+"'").replace("'Special Elite'","'"+A['body'][0]+"'")
t=t.replace('text-transform:lowercase','text-transform:'+A['transform'])
t=t.replace('.dv i{width:8px;height:8px;background:#fff;transform:rotate(45deg)}',A['dv'])  # DVFIX
t=t.replace('content:"";position:absolute;top:50%;width:8px;height:8px;background:#fff;transform:translateY(-50%) rotate(45deg)',A['orn'])
t=t.replace('var KEY="bnb-character-v3"','var KEY="'+A['key']+'"').replace('o.label=c[1]+" gold"','o.label=c[1]+" '+A['cur']+'"')
t=t.replace('<title>Brain &amp; Brawn: Character Creator','<title>Brain &amp; Brawn: '+A['edition']+' Character Creator').replace('<h1 class="title">character creator</h1>','<h1 class="title">character creator</h1><p style="text-align:center;margin:-6px 0 14px;font:400 13px \''+A['label'][0]+'\',serif;letter-spacing:.12em;text-transform:uppercase;color:#bbb">'+A['edition']+'</p>')
t=t.replace('</style>',A.get('css','')+'</style>',1)
t=t.replace('/*FONTS*/{}',json.dumps(fonts)).replace('/*GEOM*/{}',json.dumps(g)).replace('/*STATIC_SVG*/""',json.dumps(inner)).replace('/*PAGE2*/""',json.dumps(p2))
open(f'app/index-{skin}.html','w').write(t); print(skin,len(t))
