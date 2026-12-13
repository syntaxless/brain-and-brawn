# Two portrait letter pages (816x1056 wire px = 8.5x11in at 96dpi; 1 px = 0.75pt printed)
W,H=816,1056
M=24; G=8                       # margin (0.25in), gutter
CW=380                          # half-width panel (768-8)/2
LX=24; RX=LX+CW+G               # 24, 412
TY=24; TH=44
ID1=30; ID2=64
CY=102; CBAR=38; CBODY=174      # stat cards: bar top, bar h, body h
SW=264                          # slot width
SLOT_X=(LX, LX+768-SW)          # 24, 552
PORT_X=LX+SW+G; PORT_W=768-2*SW-2*G
S0=CY+CBAR+CBODY+8              # slots start (352)
BAR=30                          # section bar height
FOOT=20; PACK_H=328; BOT_END=H-M-FOOT         # 1032
P0=BOT_END-PACK_H               # 714
REG=P0-G-S0
SH=(REG-5*4)/6.0; SP=SH+4
CBH=36                          # Catch Your Breath frame
WH=46                           # Wealth frame
PORT_Y=S0+CBH+G
PH=REG-CBH-G-G-WH
WEALTH_Y=PORT_Y+PH+G
KN_H=110; SCAR_Y=P0+BAR+KN_H+G
# reference page
RBAR=32
RPH=((H-2*M-FOOT)-4*G)/5.0
RPX=(LX,RX); RPW=CW
def RPY(i): return M+i*(RPH+G)
