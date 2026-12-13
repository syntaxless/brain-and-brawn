import json
W,H=1056,816
els=[]   # (kind,name,x,y,w,h,extra)
def add(kind,name,x,y,w,h,**k): els.append(dict(kind=kind,name=name,x=x,y=y,w=w,h=h,**k))

# frame
add('frame','page frame',20,20,1016,776)
add('bar','LEFT title banner',24,24,500,30,label='BRAIN & BRAWN')
add('bar','RIGHT title banner',532,24,500,30,label='QUICK REFERENCE')

# stat cards: Brain left, Brawn right
def stat(name,x,y,sub,pool,pool_lbl):
    w,h=246,136
    add('box',name+' card',x,y,w,h)
    add('bar',name+' card header',x,y,w,22,label=name.upper()+'  '+sub)
    for i,(lbl) in enumerate(['BASE','GEAR','TOTAL']):
        add('mini',name+' '+lbl+' box',x+10+i*82,y+28,62,34,label=lbl)
    add('glyph','plus',x+72,y+28,20,34,label='+')
    add('glyph','equals',x+154,y+28,20,34,label='=')
    add('mini',name+' MAX box',x+10+2*82,y+66,62,30,label='MAX')
    add('pips',name+' '+pool+' track (20 boxes)',x+10,y+102,226,30,label=pool_lbl)
stat('Brain',24,58,'','Nerve','NERVE')
stat('Brawn',278,58,'','Health','HEALTH')

# doll slots
L=['Head','Neck','Right Hand','Right Ring','Belt']
R=['Torso','Left Hand','Left Ring','Legs','Feet']
anch={'Head':(274,222),'Neck':(274,262),'Right Hand':(206,336),'Right Ring':(204,352),'Belt':(274,350),
      'Torso':(274,300),'Left Hand':(342,336),'Left Ring':(344,352),'Legs':(296,400),'Feet':(300,432)}
for col,names,x in ((0,L,24),(1,R,378)):
    for i,n in enumerate(names):
        y=200+i*60
        add('slot',n+' slot',x,y,146,54,label=n.upper(),anchor=anch[n],side='L' if col==0 else 'R',guard=n in('Head','Torso','Legs','Feet','Right Hand','Left Hand'))
add('silhouette','character silhouette',174,200,200,240)
add('mini','Gold box',178,446,96,48,label='GOLD')
add('mini','Guard box',278,446,96,48,label='GUARD')

# description block
bx,by,bw=24,502,246
add('bar','Character header',bx,by,bw,20,label='CHARACTER')
rows=[('Name',[(0,1)]),('Race',[(0,1)]),('Background',[(0,1)]),('Reputation',[(0,1)]),
      ('Age / Height / Weight',[(0,.3),(.35,.33),(.7,.3)]),('Eyes / Hair',[(0,.45),(.5,.5)]),
      ('Scars',[(0,1)]),('Quirks',[(0,1)])]
y=by+22
for lbl,segs in rows:
    names=lbl.split(' / ')
    for (a,b),nm in zip(segs,names):
        add('line',lbl,bx+6+a*(bw-12),y+17,b*(bw-12)-(4 if len(segs)>1 else 0),0,label=nm)
    y+=23
add('bar','Knacks header',bx,y+2,bw,18,label='KNACKS (up to 3)')
y+=24
for i in range(3):
    add('line','Knack %d'%(i+1),bx+6,y+17,bw-12,0,label='Knack %d'%(i+1)); y+=20

# pack
px,py,pw=278,502,246
add('bar','Pack header',px,py,pw,20,label='PACK (6 SLOTS)')
y=py+22
for i in range(6):
    add('line','Pack line %d'%(i+1),px+6,y+18,pw-12,0,label=str(i+1)); y+=22
add('bar','Extra header',px,y+2,pw,16,label='EXTRA SLOTS (containers)')
y+=22
for i in range(4):
    add('dline','Extra line %d'%(i+1),px+6,y+18,pw-12,0,label=str(i+7)); y+=22

# quick reference boxes
rx=[532,786]; rw=246
rows=[(58,138,[('The Core Roll','Making a Character')]),
      (200,176,[('On Your Turn','Damage & Rest')]),
      (380,122,[('Weapons','Armor')]),
      (506,138,[('Powers','Growing Stronger')]),
      (648,144,[('Gear Modifiers','Carrying Room')])]
for (yy,hh,pairs) in rows:
    for a,b in pairs:
        for xx,n in zip(rx,(a,b)):
            add('box',n+' box',xx,yy,rw,hh)
            add('bar',n+' header',xx,yy,rw,22,label=n.upper())
json.dump(els,open('els.json','w'))
print(len(els))
