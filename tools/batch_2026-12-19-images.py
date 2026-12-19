"""Saturday 19 Dec single images — Pinterest pins, style v2 (1000x1500): poster / polaroid / editorial, like the owner's Etsy listing images."""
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
JAR=(760,50,740,428); NOSPEND=(470,0,1250,1430); REWARD=(1700,2010,1110,780); HERO=(0,0,1250,665); TARGET=(0,0,844,470)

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

# 1 PAYCHECK — poster (Pinterest 09:00)
P['pin-paycheck-split-by-paycheck']=poster('#F7D9C4','#13264A','#13264A','#FFFFFF','ADHD PAYCHECK PLANNER',
  'Big buy coming?','Split it by paycheck.','Name it, pick the date, and save a little from each paycheck.',
  A+'paycheck/e-jars.png',JAR,
  pill_sticker(650,474,'#FFFFFF','#13264A','#13264A','NO','last-minute panic',rot=6,bigfs=40),
  ['Savings jars','Due dates','Amount per paycheck'],
  'gifts, trips, a new laptop.',l1fs=92,l2fs=80)

# 2 BUDGET — polaroid (IG + Pinterest 10:00)
NS_SUB='Tap the days you spent nothing. Small wins, no pressure.'
P['pin-budget-no-spend-days']=polar('#E7EDDF','#1E3A14','#B8682F','Every no-spend','day counts.',
  NS_SUB,A+'budget/d-habits.png',NOSPEND,560,
  circle(740,430,200,'#B8682F','#fff','SMALL','wins','count too',rot=12,bigfs=70),
  'no streak guilt.','ADHD BUDGET PLANNER · SHOP')
IG['ig-budget-no-spend-days']=ig_polar('#E7EDDF','#1E3A14','#B8682F','Every no-spend<br><span style="color:#B8682F">day counts.</span>',
  NS_SUB,A+'budget/d-habits.png',NOSPEND,500,
  circle(800,360,190,'#B8682F','#fff','SMALL','wins','count too',rot=12,bigfs=62),
  'no streak guilt.','ADHD BUDGET PLANNER · LINK IN BIO',y0=410)

# 3 DEBT — poster (Pinterest 14:00)
P['pin-debt-finish-line']=poster('#A8D5C9','#14213D','#14213D','#FFFFFF','ADHD DEBT PAYOFF TRACKER',
  'Know your','finish line.','One date to aim for, plus how much you’ve already paid off.',
  A+'debt/e-hero.png',HERO,
  pill_sticker(650,474,'#FFFFFF','#14213D','#14213D','ONE','clear date',rot=6,bigfs=56),
  ['Debt-free date','Progress bar','Snowball or avalanche'],
  'a date beats a vague someday.')

# 4 GOAL — editorial with polaroid (IG + Pinterest 18:00)
RW_SUB='Don’t wait for the finish line to celebrate. Plan small treats along the way.'
P['pin-goal-reward-ladder']=page(f"""
<div class="a" style="left:60px;top:58px;font-family:D;font-size:36px;color:#2B2116;z-index:6">Method <span style="color:#2456E0">&amp;</span> Margin</div>
<div class="a" style="right:60px;top:70px;font-size:15px;font-weight:800;letter-spacing:.2em;color:#2456E0;z-index:6">ADHD GOAL PLANNER 2027</div>
<div class="a" style="left:56px;top:150px;z-index:6;color:#2B2116">
 <div style="font-family:D;font-size:128px;line-height:.98;letter-spacing:-.02em">Reward the</div>
 <div style="font-family:D;font-size:128px;line-height:1;letter-spacing:-.02em;color:#2456E0">progress.</div></div>
{SWOOSH('#2456E0',62,398,420)}
<div class="a" style="left:60px;right:330px;top:460px;font-size:28px;line-height:38px;font-weight:600;color:#3D3A35;z-index:6">{RW_SUB}</div>
{polaroid(A+'goal/d-goal-detail.png',90,640,780,*REWARD,rot=-2)}
{circle(728,290,224,'#2456E0','#fff','TREAT','yourself','on the way',rot=10,bigfs=50)}
<div class="a" style="left:60px;right:320px;top:1240px;font-family:H;font-weight:700;font-size:56px;line-height:1.05;color:#2B2116;z-index:6;transform:rotate(-2deg)">progress deserves a party.</div>
{shopbar(1390,'#2B2116','#F3EDE4','ADHD GOAL PLANNER 2027 · SHOP',fs=28)}""",W,H,'#F3EDE4')
IG['ig-goal-reward-ladder']=ig_polar('#F3EDE4','#2B2116','#2456E0','Reward the <span style="color:#2456E0">progress.</span>',
  RW_SUB,A+'goal/d-goal-detail.png',REWARD,760,
  '',
  'progress deserves a party.','ADHD GOAL PLANNER 2027 · LINK IN BIO',y0=330)

# 5 PRICING — polaroid (Pinterest SB 20:00)
P['pin-pricing-margin-first']=polar('#FFF1C9','#1C1C1C','#1F7A6D','Pick your margin.','Then your price.',
  'Set a target margin and let the price follow, instead of guessing.',A+'pricing/e-result.png',TARGET,760,
  circle(760,400,200,'#1F7A6D','#fff','NO MORE','guess','pricing',rot=12,bigfs=66),
  'price on purpose.','ETSY PRICING CALCULATOR · SHOP')

if __name__=='__main__':
    print(render({'2026-12-19-'+k:v for k,v in P.items()},1000,1500))
    print(render({'2026-12-19-'+k:v for k,v in IG.items()},1080,1350))
