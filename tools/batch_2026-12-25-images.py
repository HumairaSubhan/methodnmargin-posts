"""Friday 25 Dec — 3 IG(+pin) images, 2 Pinterest-only pins, and the first-review post.
Facts:
- Goal: app copy "no streaks to lose here, only days that count"; habit card "22 of the last 30 days".
- Paycheck: Change history "Every change, newest first. Undo the latest, or go back to before any change. Ctrl+Z undoes".
- Budget: Customize Today "Pick the cards you want under your big number, and put them in the order you like".
- Pricing: sample candle, 40% margin target: Etsy $20.95, Shopify $18.95 (plan fee not included), Amazon Handmade $22.95.
- Debt: home card "What should I do right now? One at a time is plenty."
- Review: Bram, 23 Dec 2026, 5 stars, ADHD Debt Payoff Tracker (shop's first review)."""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib2 import *
P={}; IG={}

def brand_center(col,acc,label):
    return f'<div class="a" style="left:0;right:0;top:58px;text-align:center;z-index:6;color:{col}"><span style="font-family:D;font-size:32px">Method <span style="color:{acc}">&amp;</span> Margin</span><span style="font-size:15px;font-weight:800;letter-spacing:.2em;margin-left:16px;vertical-align:5px">· {label}</span></div>'
def brand_lines(col,acc):
    return f'<div class="a" style="left:0;right:0;top:58px;display:flex;align-items:center;justify-content:center;gap:22px;z-index:6;color:{col}"><i style="width:90px;height:2px;background:{col};opacity:.4;display:block"></i><span style="font-family:D;font-size:34px">Method <span style="color:{acc}">&amp;</span> Margin</span><i style="width:90px;height:2px;background:{col};opacity:.4;display:block"></i></div>'
SWOOSH=lambda c,x,y,w: f'<svg class="a" style="left:{x}px;top:{y}px;z-index:5" width="{w}" height="40" viewBox="0 0 470 40"><path d="M6 28 C 120 6, 300 6, 464 22" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/></svg>'
def ph(crop,w): return round(crop[3]*w/crop[2])

# ---------- EDITORIAL (pin 1000x1500 / IG 1080x1350) ----------
def editorial(W,H,bg,ink,acc,label,l1,l2,sub,img,crop,pw,px,py,circ,note,shoplabel,hfs,subw,bary,sfs=28):
    return page(f"""
<div class="a" style="left:60px;top:58px;font-family:D;font-size:36px;color:{ink};z-index:6">Method <span style="color:{acc}">&amp;</span> Margin</div>
<div class="a" style="right:60px;top:70px;font-size:15px;font-weight:800;letter-spacing:.2em;color:{acc};z-index:6">{label}</div>
<div class="a" style="left:56px;top:140px;z-index:6;color:{ink}">
 <div style="font-family:D;font-size:{hfs}px;line-height:.98;letter-spacing:-.02em">{l1}</div>
 <div style="font-family:D;font-size:{hfs}px;line-height:1;letter-spacing:-.02em;color:{acc}">{l2}</div></div>
{SWOOSH(acc,62,140+hfs*2+6,380)}
<div class="a" style="left:60px;width:{subw}px;top:{140+hfs*2+50}px;font-size:{sfs}px;line-height:1.36;font-weight:600;color:{ink};opacity:.85;z-index:6">{sub}</div>
{polaroid(img,px,py,pw,*crop,rot=-2)}
{circ}
<div class="a" style="left:60px;right:60px;top:{py+ph(crop,pw)+80}px;text-align:center;font-family:H;font-weight:700;font-size:54px;line-height:1.05;color:{ink};z-index:6;transform:rotate(-2deg)">{note}</div>
{shopbar(bary,ink,bg,shoplabel,fs=28)}""",W,H,bg)

# ---------- POLAROID ----------
def polar(W,H,bg,ink,acc,l1,l2,sub,img,crop,pw,py,badge,note,label,hfs,bary,subfs=27):
    return page(f'''{brand_lines(ink,acc)}
<div class="a" style="left:40px;right:40px;top:112px;text-align:center;z-index:6;color:{ink}">
 <div style="font-family:D;font-size:{hfs}px;line-height:1">{l1}</div>
 <div style="font-family:D;font-size:{hfs}px;line-height:1.02;color:{acc}">{l2}</div>
 <div style="font-size:{subfs}px;line-height:1.38;font-weight:600;margin:20px auto 0;max-width:860px;opacity:.88">{sub}</div>
</div>
{polaroid(img,round((W-pw)/2)-22,py,pw,*crop,rot=-2.5)}
{badge}
<div class="a" style="left:40px;right:40px;top:{py+ph(crop,pw)+84}px;text-align:center;font-family:H;font-weight:700;font-size:54px;line-height:1.05;color:{ink};z-index:6;transform:rotate(-2deg)">{note}</div>
{shopbar(bary,ink,bg,label,fs=28)}''',W,H,bg)

# ---------- POSTER ----------
def poster(W,H,bg,ink,boxbg,boxfg,label,l1,l2,sub,mid,tip,tipy,bary,lfs=92,top=120):
    return page(f'''{brand_center(ink,ink,label)}
<div class="a" style="left:30px;right:30px;top:{top}px;text-align:center;z-index:6;color:{ink}">
 <div style="font-weight:900;font-size:{lfs}px;line-height:1.02;letter-spacing:-.035em">{l1}</div>
 <div style="display:inline-block;margin-top:10px;background:{boxbg};color:{boxfg};font-weight:900;font-size:{lfs}px;line-height:1.08;letter-spacing:-.035em;padding:2px 30px 10px;border-radius:18px;transform:rotate(-2deg)">{l2}</div>
 <div style="font-size:28px;line-height:38px;font-weight:600;margin:28px auto 0;max-width:820px;opacity:.88">{sub}</div>
</div>
{mid}
<div class="a" style="left:60px;right:60px;top:{tipy}px;text-align:center;font-family:H;font-weight:700;font-size:48px;line-height:1.05;color:{ink};z-index:6;transform:rotate(-1.5deg)">{tip}</div>
{shopbar(bary,ink,bg)}''',W,H,bg)

HAB=(0,0,717,879); CHG=(34,500,1454,764); CUS=(0,0,1080,1000); NXT=(0,0,1704,696); SELL=(0,0,1228,170); HERO=(0,0,2234,665)

# 1 GOAL — editorial (IG + Pinterest)
G=dict(bg='#EFE9F7',ink='#2E2347',acc='#6B4FD8')
G_SUB='Missing one day doesn’t undo a habit. The planner counts the days you did it, not a streak.'
G_C=lambda x,y,d,fs: circle(x,y,d,'#6B4FD8','#fff','NEVER','zero','after a miss',rot=10,bigfs=fs)
P['pin-goal-no-streak']=editorial(1000,1500,**G,label='ADHD GOAL PLANNER 2027',l1='Missed a day?',l2='No streak to lose.',
  sub=G_SUB,img=A+'goal/e-habit.png',crop=HAB,pw=480,px=300,py=640,circ=G_C(90,900,200,74),
  note='only days that count.',shoplabel='ADHD GOAL PLANNER 2027 · SHOP',hfs=104,subw=860,bary=1390)
IG['ig-goal-no-streak']=editorial(1080,1350,**G,label='ADHD GOAL PLANNER 2027',l1='Missed a day?',l2='No streak to lose.',
  sub=G_SUB,img=A+'goal/e-habit.png',crop=HAB,pw=400,px=400,py=556,circ=G_C(110,760,200,74),
  note='only days that count.',shoplabel='ADHD GOAL PLANNER 2027 · LINK IN BIO',hfs=100,subw=940,bary=1236,sfs=27)

# 2 PAYCHECK — polaroid on navy (IG + Pinterest)
C=dict(bg='#13264A',ink='#F4EBD9',acc='#E2B85C')
C_SUB='Every change is listed, newest first. Undo the latest, or go back to before any change.'
C_B=lambda x,y,d: circle(x,y,d,'#E2B85C','#13264A','OR PRESS','Ctrl+Z','',rot=10,bigfs=round(d*.24))
P['pin-paycheck-undo']=polar(1000,1500,**C,l1='Made a mistake?',l2='Undo it.',sub=C_SUB,img=A+'paycheck/s-changes.png',crop=CHG,pw=800,py=540,
  badge=C_B(760,440,200),note='no need to start over.',label='ADHD PAYCHECK PLANNER · SHOP',hfs=110,bary=1372)
IG['ig-paycheck-undo']=polar(1080,1350,**C,l1='Made a mistake?',l2='Undo it.',sub=C_SUB,img=A+'paycheck/s-changes.png',crop=CHG,pw=860,py=520,
  badge=C_B(840,420,190),note='no need to start over.',label='ADHD PAYCHECK PLANNER · LINK IN BIO',hfs=100,bary=1236)

# 3 BUDGET — poster (IG + Pinterest)
B=dict(bg='#DCEAD3',ink='#1E3A14',boxbg='#1E3A14',boxfg='#DCEAD3')
B_SUB='Pick the cards you want under your big number, in the order you like. Hide the rest.'
def b_mid(y,w,stx,sty):
    return dark_frame(A+'budget/s-customize.png',round((W0-w)/2)-14,y,w,*CUS,frame='#1E3A14')+pill_sticker(stx,sty,'#FFFFFF','#1E3A14','#1E3A14','LESS','clutter',rot=6,bigfs=50)
W0=1000; P['pin-budget-customize']=poster(1000,1500,**B,label='ADHD BUDGET PLANNER',l1='Too much on screen?',l2='Keep what helps.',sub=B_SUB,
  mid=b_mid(500,700,740,470),tip='your screen, your way.',tipy=500+ph(CUS,700)+28+44,bary=1372,lfs=84)
W0=1080; IG['ig-budget-customize']=poster(1080,1350,**B,label='ADHD BUDGET PLANNER',l1='Too much on screen?',l2='Keep what helps.',sub=B_SUB,
  mid=b_mid(486,560,760,450),tip='your screen, your way.',tipy=486+ph(CUS,560)+28+30,bary=1236,lfs=80,top=110)

# 4 PRICING — poster (Pinterest SB)
R=dict(bg='#F6CDBD',ink='#2A1A14',boxbg='#2A1A14',boxfg='#F6CDBD')
def tile(name,price,star=''):
    return f'<div style="flex:1;background:#fff;border-radius:22px;padding:26px 10px 24px;text-align:center;box-shadow:0 24px 40px -22px rgba(0,0,0,.45)"><div style="font-size:24px;font-weight:800;color:#6A5A52;letter-spacing:.02em">{name}</div><div style="font-weight:900;font-size:66px;letter-spacing:-.03em;color:#2A1A14;line-height:1.1;margin-top:6px">{price}<span style="font-size:40px;vertical-align:22px">{star}</span></div></div>'
R_MID=f'''{browser(A+'pricing/e-sell.png',80,500,840,*SELL)}
<div class="a" style="left:80px;right:80px;top:{500+42+ph(SELL,840)+50}px;z-index:6">
 <div style="text-align:center;font-size:20px;font-weight:800;letter-spacing:.16em;color:#2A1A14;margin-bottom:18px">SAMPLE CANDLE · SAME 40% MARGIN TARGET</div>
 <div style="display:flex;gap:18px">{tile('Etsy','$20.95')}{tile('Shopify','$18.95','*')}{tile('Amazon Handmade','$22.95')}</div>
 <div style="text-align:center;font-size:20px;font-weight:600;color:#2A1A14;opacity:.75;margin-top:16px">*Shopify plan fee not included. US fees, so check yours.</div></div>'''
P['pin-pricing-three-shops']=poster(1000,1500,**R,label='ETSY PRICING CALCULATOR',l1='Same candle.',l2='Three prices.',
  sub='Each marketplace takes different fees. Pick where you sell and the price updates.',mid=R_MID,tip='price for where you sell.',tipy=1180,bary=1372,lfs=96)

# 5 DEBT — polaroid (Pinterest)
D=dict(bg='#F2E4D4',ink='#1A2438',acc='#2F7D74')
P['pin-debt-next-one']=polar(1000,1500,**D,l1='Too many debts?',l2='Do the next one.',
  sub='The home screen shows what to do right now, with how long each step takes.',img=A+'debt/s-next.png',crop=NXT,pw=880,py=640,
  badge=circle(790,560,190,'#2F7D74','#fff','START','here','',rot=12,bigfs=64),note='tick one off. then the next.',label='ADHD DEBT PAYOFF TRACKER · SHOP',hfs=112,bary=1372,subfs=30)

# 6 REVIEW — IG + Pinterest
REVIEW='A-MAZE-ING. Very well done. Even got a message to make sure I understood how to use it. Will be getting the budget software as well. GREAT product!!'
STAR='<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path fill="#E9B949" d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6L2.5 9.4l6.6-.8z"/></svg>'
def review(W,H,top,qfs,shy,shw,bary,label):
    stars=''.join(STAR.format(s=64) for _ in range(5))
    return page(f'''{brand_lines('#F4EBD9','#E9B949')}
<div class="a" style="left:0;right:0;top:{top}px;text-align:center;z-index:6">
 <div style="font-size:20px;font-weight:800;letter-spacing:.24em;color:#E9B949">OUR FIRST REVIEW</div>
 <div style="display:flex;justify-content:center;gap:8px;margin-top:16px">{stars}</div></div>
<div class="a" style="left:70px;right:70px;top:{top+130}px;z-index:6;color:#F4EBD9;text-align:center">
 <div style="font-family:D;font-size:150px;line-height:.6;color:#E9B949;height:60px">“</div>
 <div style="font-family:D;font-size:{qfs}px;line-height:1.18">{REVIEW}</div>
 <div style="font-size:26px;font-weight:700;margin-top:26px;opacity:.85">Bram · 23 Dec 2026 · bought the ADHD Debt Payoff Tracker</div></div>
{browser(A+'debt/e-hero.png',round((W-shw)/2),shy,shw,*HERO,rot=-1.5)}
<div class="a" style="left:0;right:0;top:{shy+42+ph(HERO,shw)+50}px;text-align:center;font-family:H;font-weight:700;font-size:50px;color:#F4EBD9;z-index:6;transform:rotate(-1.5deg)">thank you, Bram!</div>
{shopbar(bary,'#F4EBD9','#1F3B3A',label,fs=28)}''',W,H,'#1F3B3A')
P['pin-debt-first-review']=review(1000,1500,140,52,800,840,1372,'ADHD DEBT PAYOFF TRACKER · SHOP')
IG['ig-debt-first-review']=review(1080,1350,118,46,700,800,1236,'ADHD DEBT PAYOFF TRACKER · LINK IN BIO')

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({'2026-12-25-'+k:v for k,v in P.items() if not only or k in only},1000,1500))
    print(render({'2026-12-25-'+k:v for k,v in IG.items() if not only or k in only},1080,1350))
