"""Wednesday 16 Dec — Pinterest pins, style v2 (1000x1500): poster / polaroid / editorial, like the owner's Etsy listing images."""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib2 import *
W,H=1000,1500
pins={}

def brand_center(col,acc,label):
    return f'<div class="a" style="left:0;right:0;top:58px;text-align:center;z-index:6;color:{col}"><span style="font-family:D;font-size:32px">Method <span style="color:{acc}">&amp;</span> Margin</span><span style="font-size:15px;font-weight:800;letter-spacing:.2em;margin-left:16px;vertical-align:5px">· {label}</span></div>'

def brand_lines(col,acc):
    return f'<div class="a" style="left:0;right:0;top:58px;display:flex;align-items:center;justify-content:center;gap:22px;z-index:6;color:{col}"><i style="width:90px;height:2px;background:{col};opacity:.4;display:block"></i><span style="font-family:D;font-size:34px">Method <span style="color:{acc}">&amp;</span> Margin</span><i style="width:90px;height:2px;background:{col};opacity:.4;display:block"></i></div>'

# ---------- POSTER (ref 2) — Pricing 09:00 ----------
def poster(bg,ink,boxbg,boxfg,label,l1,l2,sub,img,crop,stk,chiplist,tip,l1fs=96,l2fs=96):
    cx,cy,cw,ch=crop; sw=860; sh=round(ch*sw/cw)
    return page(f'''{brand_center(ink,ink,label)}
<div class="a" style="left:30px;right:30px;top:120px;text-align:center;z-index:6;color:{ink}">
 <div style="font-weight:900;font-size:{l1fs}px;line-height:1.02;letter-spacing:-.035em">{l1}</div>
 <div style="display:inline-block;margin-top:10px;background:{boxbg};color:{boxfg};font-weight:900;font-size:{l2fs}px;line-height:1.08;letter-spacing:-.035em;padding:2px 30px 10px;border-radius:18px;transform:rotate(-2deg)">{l2}</div>
 <div style="font-size:28px;line-height:38px;font-weight:600;margin:30px auto 0;max-width:800px;opacity:.88">{sub}</div>
</div>
{dark_frame(img,56,510,sw,cx,cy,cw,ch,frame=ink)}
{stk}
{chips(chiplist,510+sh+28+44,ink,bg,fs=22)}
<div class="a" style="left:60px;right:60px;top:{510+sh+28+44+82}px;text-align:center;font-family:H;font-weight:700;font-size:46px;line-height:1.05;color:{ink};z-index:6;transform:rotate(-1.5deg)">{tip}</div>
{shopbar(1372,ink,bg)}''',W,H,bg)

def polar(bg,ink,acc,l1,l2,sub,img,crop,pw,badge,note,label):
    W0,H0=size(img); cx,cy,cw,ch=crop if crop else (0,0,W0,H0); ph=round(ch*pw/cw)
    return page(f'''{brand_lines(ink,acc)}
<div class="a" style="left:40px;right:40px;top:118px;text-align:center;z-index:6;color:{ink}">
 <div style="font-family:D;font-size:108px;line-height:1">{l1}</div>
 <div style="font-family:D;font-size:108px;line-height:1.02;color:{acc}">{l2}</div>
 <div style="font-size:27px;line-height:37px;font-weight:600;margin-top:22px;opacity:.85">{sub}</div>
</div>
{polaroid(img,round((W-pw)/2)-22,452,pw,cx,cy,cw,ch,rot=-2.5)}
{badge}
<div class="a" style="left:40px;right:40px;top:{452+ph+86}px;text-align:center;font-family:H;font-weight:700;font-size:56px;line-height:1.05;color:{ink};z-index:6;transform:rotate(-2deg)">{note}</div>
{shopbar(1372,ink,bg,label)}''',W,H,bg)


SWOOSH=lambda c,x=62,y=388,w=440: f'<svg class="a" style="left:{x}px;top:{y}px;z-index:5" width="{w}" height="40" viewBox="0 0 470 40"><path d="M6 28 C 120 6, 300 6, 464 22" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/></svg>'

# ---------- POSTER — Paycheck 09:00 ----------
pins['2026-12-16-pin-paycheck-lowest-point']=poster('#B9D0F5','#13264A','#13264A','#FFFFFF','ADHD PAYCHECK PLANNER',
  'Will it last','till payday?','See what’s left to spend each day of this paycheck.',
  A+'paycheck/e-forecast.png',(0,0,1026,624),
  pill_sticker(640,474,'#FFFFFF','#13264A','#13264A','SEE IT','early',rot=6,bigfs=60),
  ['Spend path','Left to spend','Payments coming'],
  'see the dip before it happens.')

# ---------- POLAROID — Goal 14:00 ----------
pins['2026-12-16-pin-goal-if-then']=polar('#DCE4F7','#14213D','#2456E0','Decide once.','Use if-then.',
  'Tie each habit to a moment you already have.',A+'goal/e-habit.png',None,500,
  circle(735,410,200,'#2456E0','#fff','PLAN IT','once','not every day',rot=12,bigfs=66),
  'your cue does the remembering.','ADHD GOAL PLANNER 2027 · SHOP')

# ---------- EDITORIAL — Pricing 20:00 ----------
pins['2026-12-16-pin-pricing-test-price']=page(f"""
<div class="a" style="left:60px;top:58px;font-family:D;font-size:36px;color:#1C1C1C;z-index:6">Method <span style="color:#1F7A6D">&amp;</span> Margin</div>
<div class="a" style="right:60px;top:70px;font-size:15px;font-weight:800;letter-spacing:.2em;color:#1F7A6D;z-index:6">ETSY PRICING CALCULATOR</div>
<div class="a" style="left:56px;top:150px;z-index:6;color:#1C1C1C">
 <div style="font-family:D;font-size:132px;line-height:.98;letter-spacing:-.02em">Test a price</div>
 <div style="font-family:D;font-size:132px;line-height:1;letter-spacing:-.02em;color:#1F7A6D">first.</div>
</div>
{SWOOSH('#1F7A6D',62,378,330)}
<div class="a" style="left:430px;top:300px;width:520px;font-size:26px;line-height:36px;font-weight:600;color:#3D3A35;z-index:6">See <b style="color:#1C1C1C">profit, margin and fees</b> at six prices before you touch your listing.</div>
{browser(A+'pricing/e-table.png',272,480,700,0,0,1040,948)}
{circle(22,640,246,'#1F7A6D','#fff','+$1.89 PRICE','+$1.71','profit per unit',rot=-10,bigfs=84)}
<div class="a" style="left:60px;right:40px;top:1232px;text-align:center;font-family:H;font-weight:700;font-size:50px;line-height:1.05;color:#1C1C1C;z-index:6;transform:rotate(-2deg)">$20.95 → $22.84 in this example.</div>
{shopbar(1390,'#1C1C1C','#F3EDE4','ETSY PRICING CALCULATOR · SHOP',fs=28)}""",W,H,'#F3EDE4')

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({k:v for k,v in pins.items() if not only or any(o in k for o in only)},W,H))
