exec(open('wire2.py').read().split('# page frames')[0].replace("W,H=1056,816","W,H=300,230"))
x=26;y0=22
def N(cx,cy,n):
    o.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#fff" stroke="#000" stroke-width="1.2"/>')
    T(cx,cy+3.5,str(n),9,700,'middle')
# shift card so it sits at (x,y0): draw at origin offsets
def card(x,y,name):
    bar(x,y,244,16,name)
    R(x,y+16,244,150,sw=1.5)
    for lab,bx in (('BASE',x+8),('GEAR',x+88),('MODIFIER',x+178)):
        R(bx,y+24,58,34); T(bx+4,y+33,lab,6.5,700,fill='#444')
    T(x+77,y+46,'+',16,700,'middle'); T(x+157,y+46,'=',16,700,'middle')
    T(x+8,y+84,'10 + MODIFIER −',8.5,700)
    R(x+92,y+67,46,26); T(x+95,y+75,'QUIRKS',6,700,fill='#444')
    T(x+146,y+84,'=',13,700,'middle')
    R(x+158,y+64,78,32); T(x+162,y+72,'NOW',6.5,700,fill='#444'); T(x+232,y+72,'MAX',6.5,700,anchor='end',fill='#444')
    L(x+190,y+90,x+203,y+69,1)
    T(x+8,y+128,'10 + MODIFIER =',8.5,700)
    R(x+110,y+108,126,32); T(x+114,y+116,'BRAIN DEFENSE',6,700,fill='#444')
    R(x+8,y+152,9,9); T(x+22,y+160,'Caught breath this delve',6.5,500,fill='#444')
    L(x+150,y+160,x+236,y+160,0.8)
    T(x+150,y+167,'Notes',5.5,700,fill='#444')
    return x,y
card(x,y0,'BRAIN → NERVE')
N(x+4,y0+22,1);N(x+84,y0+22,2);N(x+174,y0+22,3);N(x+88,y0+65,4);N(x+154,y0+62,5);N(x+104,y0+106,6);N(x+4,y0+150,7)
open('brain_box.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*3}" height="{H*3}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>'+''.join(o)+'</svg>')
