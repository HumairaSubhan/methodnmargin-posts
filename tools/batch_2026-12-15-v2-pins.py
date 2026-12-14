"""Tuesday 15 Dec — Pinterest pins, style v2 (1000x1500): poster / polaroid / editorial, like the owner's Etsy listing images."""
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

pins['2026-12-15-pin-pricing-wastage']=poster('#F4B731','#141414','#141414','#FFFFFF','ETSY PRICING CALCULATOR',
  'Some never sell.','Price them in.','Breakage, misprints, samples: count them as wastage.',
  A+'pricing/d-calculator-waste10.png',(560,822,1340,1000),
  pill_sticker(610,470,'#FFF7E0','#141414','#141414','10% WASTAGE COUNTED','$22.95',rot=6),
  ['Wastage field','True cost per unit','Etsy fees in 1 tap'],
  'it was $20.95. same margin target, lost units counted.')

# ---------- POSTER variant — Debt 10:00 (Pinterest copy of the IG post) ----------
pins['2026-12-15-pin-debt-bnpl']=poster('#8CCFC2','#1A2438','#1A2438','#FFFFFF','ADHD DEBT PAYOFF TRACKER',
  'Buy now, pay later','is still debt.','Small plans stack up fast in December. Put them all in one place.',
  A+'debt/d-debts.png',(560,130,2290,1560),
  pill_sticker(640,468,'#FFFFFF','#1A2438','#1A2438','TRACKED TOO','BNPL',rot=6,bigfs=60),
  ['List every plan','Add up this month','Track it with your debts'],
  'the $25 ones add up the fastest.', l1fs=84)

# ---------- POLAROID (ref 3) — Budget 14:00 ----------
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

pins['2026-12-15-pin-budget-envelope-empty']=polar('#D3DDC6','#1E3A14','#B8682F','Envelope empty','mid-month?',
  'Ran out of grocery money? Here’s what the planner offers.',A+'budget/s-usedup.png',None,700,
  circle(760,400,190,'#B8682F','#fff','NO','guilt.','just options',rot=12,bigfs=58),
  'the budget bends. it doesn’t break.','ADHD BUDGET PLANNER · SHOP')

pins['2026-12-15-pin-paycheck-weekly-reset']=polar('#F1E4C8','#13264A','#B8862F','A 5-minute','money reset.',
  'Once a week: spending, bills, safe to spend, plans, tweaks.',A+'paycheck/s-reset.png',None,700,
  circle(770,404,186,'#13264A','#E2B85C','SKIP','Any step','it’s your reset',rot=12,bigfs=44),
  'pick a day. start the timer. done.','ADHD PAYCHECK PLANNER · SHOP')

# ---------- EDITORIAL (ref 1) — Goal 20:00 ----------
SWOOSH=lambda c: f'<svg class="a" style="left:62px;top:388px;z-index:5" width="440" height="40" viewBox="0 0 470 40"><path d="M6 28 C 120 6, 300 6, 464 22" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/></svg>'
pins['2026-12-15-pin-goal-weekly-review']=page(f'''
<div class="a" style="left:60px;top:58px;font-family:D;font-size:36px;color:#1C1C1C;z-index:6">Method <span style="color:#2456E0">&amp;</span> Margin</div>
<div class="a" style="right:60px;top:70px;font-size:15px;font-weight:800;letter-spacing:.2em;color:#2456E0;z-index:6">ADHD GOAL PLANNER 2027</div>
<div class="a" style="left:56px;top:150px;z-index:6;color:#1C1C1C">
 <div style="font-family:D;font-size:140px;line-height:.98;letter-spacing:-.02em">Review it</div>
 <div style="font-family:D;font-size:140px;line-height:1;letter-spacing:-.02em;color:#2456E0">weekly.</div>
</div>
{SWOOSH('#2456E0')}
<div class="a" style="left:560px;top:318px;width:390px;font-size:26px;line-height:36px;font-weight:600;color:#3D3A35;z-index:6">Goals fading? A <b style="color:#1C1C1C">2-minute</b> look back each week. No grades.</div>
{browser(A+'goal/d-review.png',300,520,880,560,160,2290,1840)}
{circle(48,1010,270,'#2456E0','#fff','ONLY','2 min','once a week',rot=-10,bigfs=86)}
<div class="a" style="left:60px;top:1310px;font-family:H;font-weight:700;font-size:50px;color:#1C1C1C;z-index:6;transform:rotate(-2deg)">missed a week? any day can be day one.</div>
{shopbar(1390,'#1C1C1C','#F3EDE4','ADHD GOAL PLANNER 2027 · SHOP',fs=28)}''',W,H,'#F3EDE4')

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({k:v for k,v in pins.items() if not only or any(o in k for o in only)},W,H))
