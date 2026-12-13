exec(open('wire2.py').read().split('# page frames')[0].replace("W,H=1056,816","W,H=540,240"))
def card(x,y,name,pool,defn,quirk):
    bar(x,y,244,16,name)
    R(x,y+16,244,168,sw=1.5)
    # tier 1: NOW / MAX
    R(x+8,y+24,228,58,sw=2)
    T(x+14,y+34,'NOW',7,700,fill='#444'); T(x+230,y+34,'MAX',7,700,anchor='end',fill='#444')
    L(x+110,y+68,x+134,y+30,1.5)
    T(x+122,y+80+0,'',5)
    T(x+14,y+78,'MAX = 10 + MODIFIER − '+quirk,5.5,600,fill='#666',ls=0.3)
    # tier 2: MODIFIER + DEFENSE
    R(x+8,y+90,110,48,sw=2); T(x+14,y+100,'MODIFIER',7,700,fill='#444'); T(x+14,y+134,'BASE + GEAR',5.5,600,fill='#666',ls=0.3)
    R(x+126,y+90,110,48,sw=2); T(x+132,y+100,defn+' DEFENSE',7,700,fill='#444'); T(x+132,y+134,'10 + MODIFIER',5.5,600,fill='#666',ls=0.3)
    # tier 3: small boxes, labels inside
    for lab,bx,bw in (('BASE',x+8,60),('GEAR',x+92,60),(quirk,x+176,60)):
        R(bx,y+148,bw,30,sw=1); T(bx+5,y+157,lab,5.5,700,fill='#666')
card(24,6,'BRAIN','Nerve','BRAIN','QUIRKS')
card(272,6,'BRAWN','Health','BRAWN','SCARS')
# central catch-breath strip
R(24,196,492,22,sw=1.5); R(32,201,12,12,sw=1.5)
T(52,211,'CATCH YOUR BREATH',8,700); T(178,211,'once per delve · one turn · regain 1d6 Brain or 1d6 Brawn',6.5,500,fill='#444')
open('stat_cards.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*2}" height="{H*2}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>'+''.join(o)+'</svg>')
