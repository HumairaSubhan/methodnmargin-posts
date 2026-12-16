"""Friday 18 Dec single images — Pinterest pins, style v2 (1000x1500): poster / polaroid / editorial, like the owner's Etsy listing images."""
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
P={}; IG={}
SUBS=(520,40,780,520); GOALC=(750,0,730,900); WIND=(580,1500,730,1000); RES=(0,640,844,540)

# 1 PAYCHECK — editorial (Pinterest 09:00)
P['pin-paycheck-cash-flow']=page(f"""
<div class="a" style="left:60px;top:58px;font-family:D;font-size:36px;color:#13264A;z-index:6">Method <span style="color:#B8862F">&amp;</span> Margin</div>
<div class="a" style="right:60px;top:70px;font-size:15px;font-weight:800;letter-spacing:.2em;color:#B8862F;z-index:6">ADHD PAYCHECK PLANNER</div>
<div class="a" style="left:56px;top:150px;z-index:6;color:#13264A">
 <div style="font-family:D;font-size:124px;line-height:.98;letter-spacing:-.02em">Where does it</div>
 <div style="font-family:D;font-size:124px;line-height:1;letter-spacing:-.02em;color:#B8862F">all go?</div></div>
{SWOOSH('#B8862F',62,392,380)}
<div class="a" style="left:470px;top:300px;width:470px;font-size:26px;line-height:36px;font-weight:600;color:#3D3A35;z-index:6">One picture of <b style="color:#13264A">this paycheck</b>, from money in to every place it goes.</div>
{browser(A+'paycheck/e-cashflow.png',40,490,920,20,40,980,580)}
{circle(730,1040,230,'#13264A','#E2B85C','EVERY','dollar','gets a job',rot=10,bigfs=64)}
<div class="a" style="left:60px;right:300px;top:1150px;font-family:H;font-weight:700;font-size:56px;line-height:1.05;color:#13264A;z-index:6;transform:rotate(-2deg)">no more mystery money.</div>
{shopbar(1390,'#13264A','#F1E4C8','ADHD PAYCHECK PLANNER · SHOP',fs=28)}""",W,H,'#F1E4C8')

# 2 BUDGET — poster (IG + Pinterest 10:00)
P['pin-budget-subscriptions']=poster('#CFE0BE','#1E3A14','#1E3A14','#FFFFFF','ADHD BUDGET PLANNER',
  '$11.99 a month','= $143.88 a year.','Small subscriptions add up. See the yearly cost before the next renewal.',
  A+'budget/d-subs.png',SUBS,
  pill_sticker(640,474,'#FFFFFF','#1E3A14','#1E3A14','SEE THE','yearly cost',rot=6,bigfs=50),
  ['Renewal dates','Monthly + yearly cost'],
  'cancel the ones you forgot about.',l1fs=92,l2fs=84)
sw=780; sh=round(520*sw/780)
IG['ig-budget-subscriptions']=page(f"""{brand_center('#1E3A14','#1E3A14','ADHD BUDGET PLANNER')}
<div class="a" style="left:30px;right:30px;top:110px;text-align:center;z-index:6;color:#1E3A14">
 <div style="font-weight:900;font-size:88px;line-height:1.02;letter-spacing:-.035em">$11.99 a month</div>
 <div style="display:inline-block;margin-top:8px;background:#1E3A14;color:#fff;font-weight:900;font-size:80px;line-height:1.08;letter-spacing:-.035em;padding:2px 28px 10px;border-radius:18px;transform:rotate(-2deg)">= $143.88 a year.</div>
 <div style="font-size:27px;line-height:36px;font-weight:600;margin:22px auto 0;max-width:820px;opacity:.88">Small subscriptions add up. See the yearly cost before the next renewal.</div></div>
{dark_frame(A+'budget/d-subs.png',150,470,sw,*SUBS,frame='#1E3A14')}
{pill_sticker(720,430,'#FFFFFF','#1E3A14','#1E3A14','SEE THE','yearly cost',rot=6,bigfs=44)}
<div class="a" style="left:40px;right:40px;top:{470+sh+80}px;text-align:center;font-family:H;font-weight:700;font-size:52px;color:#1E3A14;z-index:6;transform:rotate(-1.5deg)">cancel the ones you forgot about.</div>
{shopbar(1236,'#1E3A14','#CFE0BE','ADHD BUDGET PLANNER · LINK IN BIO',fs=27)}""",1080,1350,'#CFE0BE')

# 3 DEBT — polaroid (Pinterest 14:00)
P['pin-debt-windfall']=polar('#DCEBEA','#1A2438','#2F7D74','Got a bonus?','Split it first.',
  'Some to debt, some to savings, some to enjoy, before it disappears.',A+'debt/d-whatif-card.png',WIND,500,
  circle(720,440,200,'#2F7D74','#fff','NO GUILT','fun','is in the plan',rot=12,bigfs=70),
  'plan it before you spend it.','ADHD DEBT PAYOFF TRACKER · SHOP')

# 4 GOAL — polaroid (IG + Pinterest 18:00)
P['pin-goal-pay-yourself-first']=polar('#F3E8D2','#2B2116','#B08A4E','Pay yourself','first.',
  'Move a little to savings on payday, before it gets spent.',A+'goal/e-today-cards.png',GOALC,470,
  circle(735,430,200,'#B08A4E','#fff','TINY','steps','still add up',rot=12,bigfs=70),
  'small. steady. on payday.','ADHD GOAL PLANNER 2027 · SHOP')
pw=430; ph=round(900*pw/730)
IG['ig-goal-pay-yourself-first']=page(f"""{brand_lines('#2B2116','#B08A4E')}
<div class="a" style="left:40px;right:40px;top:104px;text-align:center;z-index:6;color:#2B2116">
 <div style="font-family:D;font-size:100px;line-height:1">Pay yourself <span style="color:#B08A4E">first.</span></div>
 <div style="font-size:27px;line-height:37px;font-weight:600;margin-top:18px;opacity:.85">Move a little to savings on payday, before it gets spent.</div></div>
{polaroid(A+'goal/e-today-cards.png',round((1080-pw)/2)-22,300,pw,*GOALC,rot=-2.5)}
{circle(790,360,190,'#B08A4E','#fff','TINY','steps','still add up',rot=12,bigfs=64)}
<div class="a" style="left:40px;right:40px;top:{300+ph+70}px;text-align:center;font-family:H;font-weight:700;font-size:52px;color:#2B2116;z-index:6;transform:rotate(-2deg)">small. steady. on payday.</div>
{shopbar(1236,'#2B2116','#F3E8D2','ADHD GOAL PLANNER 2027 · LINK IN BIO',fs=27)}""",1080,1350,'#F3E8D2')

# 5 PRICING — poster (Pinterest SB 20:00)
P['pin-pricing-margin-vs-markup']=poster('#F4B731','#1C1C1C','#1C1C1C','#F4B731','ETSY PRICING CALCULATOR',
  'Margin isn’t','markup.','Margin = profit ÷ price. Markup = profit ÷ cost. Same candle, two very different numbers.',
  A+'pricing/e-result.png',RES,
  '',
  ['Etsy','Shopify','Amazon Handmade'],
  'quote the right one.')

if __name__=='__main__':
    print(render({'2026-12-18-'+k:v for k,v in P.items()},1000,1500))
    print(render({'2026-12-18-'+k:v for k,v in IG.items()},1080,1350))
