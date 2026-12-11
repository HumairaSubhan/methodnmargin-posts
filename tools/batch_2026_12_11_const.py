from lib import *
GO=ROOT+'/assets/goal/'; DB=ROOT+'/assets/debt/'; PRC=ROOT+'/assets/pricing/'
# new product palettes (match Etsy listing images)
GBG='#F1EADF'; GINK='#1C1C1C'; BLU='#2456E0'; RED='#D23A2E'                 # Goal Planner 2027
SL='#27344F'; SLD='#1A2438'; TEAL='#8CCFC2'; TEALD='#2F7D74'                 # Debt Payoff Tracker
PN='#0F2230'; PT='#14A39A'; PCR='#F5F0E6'; PG='#E3B65A'                      # Pricing App
pillsty='border-radius:999px;padding:10px 24px;font-size:20px;font-weight:700;letter-spacing:.16em;display:inline-block'
def crop(p,x,y,w,cx,cy,cw,ch,r=22,z=4,rot=0):
    W,H=sz(p); s=w/cw; hh=round(ch*s)
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;border-radius:{r}px;overflow:hidden;z-index:{z};transform:rotate({rot}deg);{SH};background:url(file://{p}) no-repeat;background-size:{round(W*s)}px {round(H*s)}px;background-position:-{round(cx*s)}px -{round(cy*s)}px"></div>'
