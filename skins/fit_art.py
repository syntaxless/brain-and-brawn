import sys,json,glob,os
from PIL import Image
skin,src=sys.argv[1],sys.argv[2]
base='/home/claude/bnb/'
A=json.load(open(base+'skins/art_specs.json'))
dest=base+('docs/art/' if skin=='fantasy' else f'docs-{skin}/art/')
files=[f for f in glob.glob(src+'/*') if f.lower().endswith(('.png','.jpg','.jpeg','.webp'))]
for k,v in A.items():
    w,h=v['px']; m=[f for f in files if k in os.path.basename(f).lower()]
    if not m: print('missing',k); continue
    im=Image.open(sorted(m)[0]).convert('L'); iw,ih=im.size; r=w/h
    if iw/ih>r: nw=int(ih*r); im=im.crop(((iw-nw)//2,0,(iw-nw)//2+nw,ih))
    else: nh=int(iw/r); im=im.crop((0,(ih-nh)//2,iw,(ih-nh)//2+nh))
    im=im.resize((w,h),Image.LANCZOS).point(lambda p:255 if p>238 else p)
    im.convert('RGB').save(dest+k+'.png'); print('ok',k,(w,h))
