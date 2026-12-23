"""Thursday 24 Dec single images — Pinterest pins, style v2 (1000x1500): poster / polaroid / editorial, like the owner's Etsy listing images."""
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
AFF=(0,0,1032,1170); MOVE=(0,0,1080,896); BUY=(1350,1490,690,640); CAL=(585,770,1095,1030); HOW=(1960,1780,840,480)
def ig_polar(bg,ink,acc,head_html,sub,img,crop,pw,badge,note,label,y0=300):
    cx,cy,cw,ch=crop; ph=round(ch*pw/cw)
    return page(f"""{brand_lines(ink,acc)}
<div class="a" style="left:40px;right:40px;top:104px;text-align:center;z-index:6;color:{ink}">
 <div style="font-family:D;font-size:96px;line-height:1">{head_html}</div>
 <div style="font-size:27px;line-height:37px;font-weight:600;margin-top:18px;opacity:.85">{sub}</div></div>
{polaroid(img,round((1080-pw)/2)-22,y0,pw,*crop,rot=-2.5)}
{badge}
<div class="a" style="left:40px;right:40px;top:{y0+ph+70}px;text-align:center;font-family:H;font-weight:700;font-size:52px;color:{ink};z-index:6;transform:rotate(-2deg)">{note}</div>
{shopbar(1236,ink,bg,label,fs=27)}""",1080,1350,bg)



def editorial(bg,ink,acc,label,l1,l2,sub,img,crop,pw,circ,note,shoplabel,hfs=124):
    cx,cy,cw,ch=crop; ph=round(ch*pw/cw)
    return page(f"""
<div class="a" style="left:60px;top:58px;font-family:D;font-size:36px;color:{ink};z-index:6">Method <span style="color:{acc}">&amp;</span> Margin</div>
<div class="a" style="right:60px;top:70px;font-size:15px;font-weight:800;letter-spacing:.2em;color:{acc};z-index:6">{label}</div>
<div class="a" style="left:56px;top:150px;z-index:6;color:{ink}">
 <div style="font-family:D;font-size:{hfs}px;line-height:.98;letter-spacing:-.02em">{l1}</div>
 <div style="font-family:D;font-size:{hfs}px;line-height:1;letter-spacing:-.02em;color:{acc}">{l2}</div></div>
{SWOOSH(acc,62,150+hfs*2+8,380)}
<div class="a" style="left:60px;right:330px;top:{150+hfs*2+50}px;font-size:28px;line-height:38px;font-weight:600;color:#3D3A35;z-index:6">{sub}</div>
{polaroid(img,round((W-pw)/2)-10,640,pw,*crop,rot=-2)}
{circ}
<div class="a" style="left:60px;right:60px;top:{640+ph+90}px;text-align:center;font-family:H;font-weight:700;font-size:54px;line-height:1.05;color:{ink};z-index:6;transform:rotate(-2deg)">{note}</div>
{shopbar(1390,ink,bg,shoplabel,fs=28)}""",W,H,bg)

# 1 PAYCHECK — polaroid (IG + Pinterest 10:00)
AF_SUB='Type the price. See what’s left, what’s safe per day, and how many hours of work it costs.'
P['pin-paycheck-can-i-afford']=polar('#F1E4C8','#13264A','#B8862F','Can I afford it?','Check first.',
  AF_SUB,A+'paycheck/s-afford2.png',AFF,500,
  circle(730,470,210,'#13264A','#E2B85C','BEFORE','you','buy it',rot=12,bigfs=84),
  'nothing is saved unless you choose.','ADHD PAYCHECK PLANNER · SHOP')
IG['ig-paycheck-can-i-afford']=ig_polar('#F1E4C8','#13264A','#B8862F','Can I afford it?<br><span style="color:#B8862F">Check first.</span>',
  AF_SUB,A+'paycheck/s-afford2.png',AFF,420,
  circle(800,420,180,'#13264A','#E2B85C','BEFORE','you','buy it',rot=12,bigfs=76),
  'nothing is saved unless you choose.','ADHD PAYCHECK PLANNER · LINK IN BIO',y0=420)

# 2 BUDGET — editorial (IG + Pinterest 18:00)
MV_SUB='Plans change. Shift money between envelopes for this month only, no rebuild.'
P['pin-budget-move-money']=editorial('#E7EDDF','#1E3A14','#B8682F','ADHD BUDGET PLANNER','Plans changed?','Move the money.',
  MV_SUB,A+'budget/s-move.png',MOVE,660,
  circle(760,430,200,'#B8682F','#fff','NO','guilt','just a swap',rot=10,bigfs=78),
  'the budget bends. it doesn’t break.','ADHD BUDGET PLANNER · SHOP',hfs=104)
IG['ig-budget-move-money']=ig_polar('#E7EDDF','#1E3A14','#B8682F','Plans changed?<br><span style="color:#B8682F">Move the money.</span>',
  MV_SUB,A+'budget/s-move.png',MOVE,580,
  circle(820,400,180,'#B8682F','#fff','NO','guilt','just a swap',rot=10,bigfs=74),
  'the budget bends. it doesn’t break.','ADHD BUDGET PLANNER · LINK IN BIO',y0=430)

# 3 DEBT — polaroid (Pinterest 14:00)
P['pin-debt-real-cost']=polar('#DCEBEA','#1A2438','#2F7D74','That $120 buy?','See the real cost.',
  'Money spent now isn’t paying down debt. Check the real price before you buy.',A+'debt/d-whatif-cash.png',BUY,560,
  circle(730,470,210,'#2F7D74','#fff','TRY THE','48h','rule',rot=12,bigfs=92),
  'still want it in two days?','ADHD DEBT PAYOFF TRACKER · SHOP')

# 4 GOAL — editorial (Pinterest 09:00)
P['pin-goal-fix-a-day']=editorial('#E8EEFB','#14213D','#2456E0','ADHD GOAL PLANNER 2027','Forgot to log?','Fix it later.',
  'Missed logging a day? Tap it on the calendar. Your record stays honest without the stress.',A+'goal/d-goal-detail.png',CAL,600,
  circle(735,300,220,'#2456E0','#fff','LATE','logs','still count',rot=10,bigfs=84),
  'done is done, even if you log it late.','ADHD GOAL PLANNER 2027 · SHOP')

# 5 PRICING — poster (Pinterest SB 20:00)
P['pin-pricing-how-we-got-here']=poster('#F4B731','#1C1C1C','#1C1C1C','#F4B731','ETSY PRICING CALCULATOR',
  'Where did that','price come from?','See every step from cost to final price, in plain words.',
  A+'pricing/d-calculator.png',HOW,
  pill_sticker(640,474,'#FFFFFF','#1C1C1C','#1C1C1C','NO MORE','black box',rot=6,bigfs=50),
  ['Cost','Fees','Margin','Final price'],
  'know why, not just what.',l1fs=88,l2fs=82)

if __name__=='__main__':
    print(render({'2026-12-24-'+k:v for k,v in P.items()},1000,1500))
    print(render({'2026-12-24-'+k:v for k,v in IG.items()},1080,1350))
