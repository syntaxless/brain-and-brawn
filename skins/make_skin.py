import json,sys,textwrap
from PIL import Image,ImageDraw,ImageFont
skin=sys.argv[1]; base='/home/claude/bnb/'
S=json.load(open(base+f'skins/{skin}/skin.json')); A=json.load(open(base+'skins/art_specs.json'))
import os
if os.path.exists(base+f'skins/{skin}/art.json'):
    for k,v in json.load(open(base+f'skins/{skin}/art.json')).items(): A[k]['subject']=v
# 1. text
for n in ('rules','qr'):
    s=open(f'/tmp/{n}.xml').read(); miss=[]
    import sys; sys.path.insert(0,base+'skins'); from fz import fz
    for a,b in S['replace']:
        if a.startswith('>'):
            c=s.count(a); s=s.replace(a,b)
        else: s,c=fz(s,a,b)
        if not c: miss.append(a)
    open(f'/tmp/{n}.{skin}.xml','w').write(s); print(n,'unmatched:',miss)
# 2. placeholders
D='/usr/share/fonts/truetype/dejavu/'
def F(sz,b=False): return ImageFont.truetype(D+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),sz)
out=base+f'docs-{skin}/art/'
md=[f"# {S['title']}: art brief\n","Every image below is already placed in the PDFs at exactly this pixel size, so a finished file with the same name and size drops in with no layout change. Keep key detail away from the outer 5% of the frame.\n",f"**Style line (append to every prompt):** {S['art_style']}\n","| File | Size (px) | Ratio | Where |","|---|---|---|---|"]
def notes(k,w,h):
    r=w/h
    if r>=4: g=f'Ask GPT for a 3:2 landscape image (1536x1024) as a wide strip: all the action in the middle third with empty white space above and below. Then crop to {w}x{h}. If the subject is cut off, ask for a looser, smaller composition.'
    elif r>=1.9: g=f'Ask GPT for a 3:2 landscape image (1536x1024) with the subject centered and at least 10% empty margin on every side, then crop to {w}x{h}.'
    elif r>=1.3: g=f'Ask GPT for a 3:2 landscape image (1536x1024); it is resized to {w}x{h}, so keep key detail off the outer 5%.'
    elif r>=0.9: g=f'Ask GPT for a square 1024x1024 image; it is resized to {w}x{h}.'
    else: g=f'Ask GPT for a 2:3 portrait image (1024x1536); it is cropped to {w}x{h}.'
    return g+' Pure white background (#FFFFFF), black ink only, no gray wash, no color, no text or lettering, no frame. Redo it if any of those appear.'
for k,v in A.items():
    w,h=v['px']; im=Image.new('RGB',(w,h),'white'); d=ImageDraw.Draw(im)
    for i in range(0,w,36): d.line([(i,6),(min(i+18,w),6)],fill='black',width=4); d.line([(i,h-7),(min(i+18,w),h-7)],fill='black',width=4)
    for j in range(0,h,36): d.line([(6,j),(6,min(j+18,h))],fill='black',width=4); d.line([(w-7,j),(w-7,min(j+18,h))],fill='black',width=4)
    u=min(w,h*1.6)/1000.0
    tx=int(40*max(u,0.5)); y=int(h*0.07)
    d.text((tx,y),f"{k}.png   {w} x {h} px",font=F(int(46*u)+6,True),fill='black'); y+=int(46*u)+int(20*u)+14
    d.text((tx,y),v['where'],font=F(int(28*u)+4),fill='#444'); y+=int(28*u)+int(22*u)+12
    prompt=v['subject']+' Style: '+S['art_style']+' GPT NOTES: '+notes(k,w,h)
    size=int(30*u)+5
    while True:
        f=F(size); cw=d.textlength('M',font=f)*0.62; lines=textwrap.wrap(prompt,max(10,int((w-2*tx)/cw)))
        if len(lines)*(size*1.3)<=h*0.82-y or size<=9: break
        size-=1
    d.text((tx,y),"GPT PROMPT",font=F(size,True),fill='black'); y+=int(size*1.5)
    for l in lines: d.text((tx,y),l,font=f,fill='black'); y+=int(size*1.3)
    if not os.path.exists(out+'.final'): im.save(out+k+'.png')
    from math import gcd
    md.append(f"| {k}.png | {w} × {h} | {w/h:.2f}:1 | {v['where']} |")
md.append("\n## Prompts\n")
for k,v in A.items():
    w,h=v['px']; md.append(f"### {k}.png ({w} × {h} px)\n{v['subject']} Style: {S['art_style']}\n\n**GPT notes:** {notes(k,w,h)}\n")
open(base+f'skins/{skin}/art-brief.md','w').write('\n'.join(md)); print('placeholders',len(A))
