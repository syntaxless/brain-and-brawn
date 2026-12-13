W,H=1056,816
M=24; G=8                       # page margin (0.25in) and panel gutter
HW=496; CG=16                   # half-page width, centre gutter
LX=24; RX=LX+HW+CG              # left / right half x  (24, 536)
TY=24; TH=30                    # title bar
ID1=62; ID2=86                  # identity rows
CY=113; CW=244                  # stat cards (bar top, width)
CARD_X=(LX, LX+CW+G)
S0=273; SW=152                  # slots start, slot width
SLOT_X=(LX, LX+HW-SW)           # 24, 368
PORT_X=LX+SW+G; PORT_W=HW-2*SW-2*G
P0=528                          # bottom band top
BOT_END=H-M                     # 792
REG=P0-G-S0                     # slot region height
SH=(REG-5*4)/6.0; SP=SH+4
RPX=(RX, RX+CW+G); RPW=CW
RPH=((H-2*M)-4*G)/5.0           # right panel height
def RPY(i): return M+i*(RPH+G)
S=1536/1056.0
CBH=28                                   # Catch Your Breath frame (above the portrait)
PORT_Y=S0+CBH+G
PH=REG-CBH-G-G-34
WEALTH_Y=PORT_Y+PH+G
