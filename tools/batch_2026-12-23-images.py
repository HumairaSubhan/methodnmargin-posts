"""Wednesday 23 Dec single images — Pinterest pins, style v2 (1000x1500): poster / polaroid / editorial, like the owner's Etsy listing images."""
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
RECOV=(0,0,1080,995); NOTES=(540,270,1700,1210); PLAN=(0,0,2222,968); TODAY=(580,150,2230,1480); UNITS=(1960,900,840,670)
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


# 1 BUDGET — polaroid (IG + Pinterest 10:00)
RC_SUB='Overspending rolls into January. Pick the easiest fix for each envelope, no guilt.'
P['pin-budget-overspent-december']=polar('#E7EDDF','#1E3A14','#B8682F','Overspent in','December?',
  RC_SUB,A+'budget/s-recovery.png',RECOV,560,
  circle(730,450,210,'#B8682F','#fff','DON’T','quit','your budget',rot=12,bigfs=78),
  'cover it, move it, or start fresh.','ADHD BUDGET PLANNER · SHOP')
IG['ig-budget-overspent-december']=ig_polar('#E7EDDF','#1E3A14','#B8682F','Overspent in <span style="color:#B8682F">December?</span>',
  RC_SUB,A+'budget/s-recovery.png',RECOV,520,
  circle(810,380,180,'#B8682F','#fff','DON’T','quit','your budget',rot=12,bigfs=70),
  'cover it, move it, or start fresh.','ADHD BUDGET PLANNER · LINK IN BIO',y0=410)

# 2 PAYCHECK — editorial (Pinterest 09:00)
P['pin-paycheck-quick-notes']=page(f"""
<div class="a" style="left:60px;top:58px;font-family:D;font-size:36px;color:#13264A;z-index:6">Method <span style="color:#B8862F">&amp;</span> Margin</div>
<div class="a" style="right:60px;top:70px;font-size:15px;font-weight:800;letter-spacing:.2em;color:#B8862F;z-index:6">ADHD PAYCHECK PLANNER</div>
<div class="a" style="left:56px;top:150px;z-index:6;color:#13264A">
 <div style="font-family:D;font-size:118px;line-height:.98;letter-spacing:-.02em">Jot it now.</div>
 <div style="font-family:D;font-size:118px;line-height:1;letter-spacing:-.02em;color:#B8862F">Sort it later.</div></div>
{SWOOSH('#B8862F',62,388,560)}
<div class="a" style="left:60px;right:60px;top:450px;font-size:28px;line-height:38px;font-weight:600;color:#3D3A35;z-index:6">That renewal, that gift, that bill you just remembered: get it <b style="color:#13264A">out of your head</b> before it slips.</div>
{browser(A+'paycheck/d-notes.png',40,600,920,*NOTES)}
{circle(730,1180,230,'#13264A','#E2B85C','NO MORE','3am','money thoughts',rot=10,bigfs=72)}
<div class="a" style="left:60px;right:320px;top:1300px;font-family:H;font-weight:700;font-size:54px;line-height:1.05;color:#13264A;z-index:6;transform:rotate(-2deg)">your brain is not a notepad.</div>
{shopbar(1390,'#13264A','#F1E4C8','ADHD PAYCHECK PLANNER · SHOP',fs=28)}""",W,H,'#F1E4C8')

# 3 DEBT — editorial list (Pinterest 14:00) — names + "best when" copied from the app's STRATS
METH=[('Avalanche','#557373','Highest rate first','you want to pay the least interest'),
      ('Snowball','#B08A4E','Smallest balance first','motivation is the hard part'),
      ('Quick-win hybrid','#7C6A9E','A few quick wins, then highest rate','you want early wins and low interest'),
      ('Cash flow','#4E7FA8','Frees minimums fastest','your month feels too tight'),
      ('Credit score','#A0607A','Highest card utilization first','you’re applying for a mortgage or car loan'),
      ('My order','#6F7F4A','You choose the order','you have reasons the math doesn’t know about')]
rows=''.join(f"""<div style="display:flex;gap:22px;align-items:flex-start;padding:15px 0;border-bottom:2px solid #E3EEEA">
 <i style="width:22px;height:22px;border-radius:50%;background:{c};flex:none;margin-top:12px"></i>
 <div><div style="font-weight:900;font-size:36px;color:#14213D;line-height:1.1">{n} <span style="font-weight:600;font-size:24px;color:#6A7280">· {sh}</span></div>
 <div style="font-size:25px;font-weight:600;color:#3D4A5C;margin-top:4px">Best when {b}.</div></div></div>""" for n,c,sh,b in METH)
P['pin-debt-6-methods']=page(f"""
<div class="a" style="left:60px;top:58px;font-family:D;font-size:36px;color:#14213D;z-index:6">Method <span style="color:#2F7D74">&amp;</span> Margin</div>
<div class="a" style="right:60px;top:70px;font-size:15px;font-weight:800;letter-spacing:.2em;color:#2F7D74;z-index:6">ADHD DEBT PAYOFF TRACKER</div>
<div class="a" style="left:56px;top:140px;z-index:6;color:#14213D">
 <div style="font-family:D;font-size:118px;line-height:.98;letter-spacing:-.02em">6 ways to pay</div>
 <div style="font-family:D;font-size:118px;line-height:1;letter-spacing:-.02em;color:#2F7D74">off debt.</div></div>
{SWOOSH('#2F7D74',62,372,340)}
<div class="a" style="left:60px;right:60px;top:430px;font-size:28px;line-height:38px;font-weight:600;color:#3D3A35;z-index:6">Snowball and avalanche aren’t the only options. Pick the one that fits <b style="color:#14213D">your</b> month.</div>
<div class="a" style="left:50px;right:50px;top:560px;background:#fff;border-radius:30px;padding:16px 40px 20px;z-index:5;box-shadow:0 40px 70px -36px rgba(0,0,0,.4)">{rows}</div>
{shopbar(1390,'#14213D','#DCEBEA','ADHD DEBT PAYOFF TRACKER · SHOP',fs=28)}""",W,H,'#DCEBEA')

# 4 GOAL — poster (IG + Pinterest 18:00)
P['pin-goal-go-tiny']=poster('#C9D6F5','#14213D','#2456E0','#FFFFFF','ADHD GOAL PLANNER 2027',
  'Too many goals?','Go tiny.','Start 2027 small: one step per goal, no perfect plan needed.',
  A+'goal/d-today.png',TODAY,
  pill_sticker(650,474,'#FFFFFF','#2456E0','#14213D','ANY DAY','is day one',rot=6,bigfs=46),
  ['Tiny steps','2-minute versions','Fresh start'],
  'small steps still count.')
sw=760; sh=round(1330*sw/2230)
IG['ig-goal-go-tiny']=page(f"""{brand_center('#14213D','#14213D','ADHD GOAL PLANNER 2027')}
<div class="a" style="left:30px;right:30px;top:120px;text-align:center;z-index:6;color:#14213D">
 <div style="font-weight:900;font-size:100px;line-height:1.02;letter-spacing:-.035em">Too many goals?</div>
 <div style="display:inline-block;margin-top:10px;background:#2456E0;color:#fff;font-weight:900;font-size:100px;line-height:1.08;letter-spacing:-.035em;padding:2px 30px 12px;border-radius:18px;transform:rotate(-2deg)">Go tiny.</div>
 <div style="font-size:28px;line-height:38px;font-weight:600;margin:26px auto 0;max-width:840px;opacity:.88">Start 2027 small: one step per goal, no perfect plan needed.</div></div>
{dark_frame(A+'goal/d-today.png',160,500,sw,*TODAY,frame='#14213D')}
{pill_sticker(740,470,'#FFFFFF','#2456E0','#14213D','ANY DAY','is day one',rot=6,bigfs=42)}
<div class="a" style="left:40px;right:40px;top:{500+sh+80}px;text-align:center;font-family:H;font-weight:700;font-size:54px;color:#14213D;z-index:6;transform:rotate(-1.5deg)">small steps still count.</div>
{shopbar(1236,'#14213D','#C9D6F5','ADHD GOAL PLANNER 2027 · LINK IN BIO',fs=27)}""",1080,1350,'#C9D6F5')

# 5 PRICING — polaroid (Pinterest SB 20:00)
P['pin-pricing-units-to-cover']=polar('#FFF1C9','#1C1C1C','#1F7A6D','How many sales','pay your bills?',
  'Know how many units cover your monthly shop costs before the month starts.',A+'pricing/d-calculator.png',UNITS,700,
  circle(30,1040,220,'#1F7A6D','#fff','IN THIS','23','sales a month',rot=-10,bigfs=96),
  '<span style="padding-left:240px">plan the month, not just the price.</span>','ETSY PRICING CALCULATOR · SHOP')

if __name__=='__main__':
    print(render({'2026-12-23-'+k:v for k,v in P.items()},1000,1500))
    print(render({'2026-12-23-'+k:v for k,v in IG.items()},1080,1350))
