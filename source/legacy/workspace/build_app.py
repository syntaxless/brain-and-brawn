import re,base64,json,io
from PIL import Image
s=open('p-sheet-composite.svg').read()
inner=re.sub(r'^<svg[^>]*>','',s); inner=re.sub(r'<style>.*?</style>','',inner,flags=re.S); inner=inner.replace('<rect width="816" height="1056" fill="#fff"/>','',1); inner=inner.rsplit('</svg>',1)[0]
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
fonts={'ts':b('tradewinds.woff2'),'fell':b('fell.woff2'),'elite':b('elite.woff2'),'salt':b('rocksalt.woff2')}
import geom
g={k:getattr(geom,k) for k in dir(geom) if k.isupper() and not callable(getattr(geom,k))}; g['SLOT_X']=list(geom.SLOT_X)
im=Image.open('Brain-and-Brawn-page2-reference.png').convert('L').resize((2550,3300)); bio=io.BytesIO(); im.save(bio,'JPEG',quality=88); p2=base64.b64encode(bio.getvalue()).decode()
t=open('app/template.html').read()
t=t.replace('/*FONTS*/{}',json.dumps(fonts)).replace('/*GEOM*/{}',json.dumps(g)).replace('/*STATIC_SVG*/""',json.dumps(inner)).replace('/*PAGE2*/""',json.dumps(p2))
open('app/index.html','w').write(t)
