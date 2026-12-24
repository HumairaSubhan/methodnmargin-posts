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
    return f'<div class="a" style="left:0;right:0;top:58px;text-align:center;z-index:6;color:{col}"><span style="font-family:D;font-size:32px">Method <span style="color:{acc}">&amp;</span> Margins</span><span style="font-size:15px;font-weight:800;letter-spacing:.2em;margin-left:16px;vertical-align:5px">· {label}</span></div>'
def brand_lines(col,acc):
    return f'<div class="a" style="left:0;right:0;top:58px;display:flex;align-items:center;justify-content:center;gap:22px;z-index:6;color:{col}"><i style="width:90px;height:2px;background:{col};opacity:.4;display:block"></i><span style="font-family:D;font-size:34px">Method <span style="color:{acc}">&amp;</span> Margins</span><i style="width:90px;height:2px;background:{col};opacity:.4;display:block"></i></div>'
SWOOSH=lambda c,x,y,w: f'<svg class="a" style="left:{x}px;top:{y}px;z-index:5" width="{w}" height="40" viewBox="0 0 470 40"><path d="M6 28 C 120 6, 300 6, 464 22" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/></svg>'
def ph(crop,w): return round(crop[3]*w/crop[2])

# ---------- EDITORIAL (pin 1000x1500 / IG 1080x1350) ----------
def editorial(W,H,bg,ink,acc,label,l1,l2,sub,img,crop,pw,px,py,circ,note,shoplabel,hfs,subw,bary,sfs=28):
    return page(f"""
<div class="a" style="left:60px;top:58px;font-family:D;font-size:36px;color:{ink};z-index:6">Method <span style="color:{acc}">&amp;</span> Margins</div>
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

# 6 REVIEW — IG + Pinterest (v2: real Etsy review screenshot, customer photo replaced by an initial, 2 highlights)
import random
def confetti(W,H,seed,zones):
    r=random.Random(seed); out=''
    cols=['#E9B949','#2F7D74','#E8735A','#6B4FD8','#1A2438']
    for (x0,y0,x1,y1,n) in zones:
        for _ in range(n):
            x=r.randint(x0,x1); y=r.randint(y0,y1); c=r.choice(cols); rot=r.randint(0,180)
            if r.random()<.5: out+=f'<i class="a" style="left:{x}px;top:{y}px;width:{r.randint(12,20)}px;height:{r.randint(26,40)}px;background:{c};border-radius:4px;transform:rotate({rot}deg);z-index:2;opacity:.85"></i>'
            else: out+=f'<i class="a" style="left:{x}px;top:{y}px;width:{r.randint(14,20)}px;height:{r.randint(14,20)}px;background:{c};border-radius:50%;z-index:2;opacity:.8"></i>'
    return out
REV=A+'debt/review-bram.png'
def review(W,H,hfs,suby,cy,cw,bary,label,stx,sty,conf):
    chh=round(700*cw/1030)
    return page(f"""{confetti(W,H,7,conf)}
{brand_lines('#1A2438','#2F7D74')}
<div class="a" style="left:40px;right:40px;top:108px;text-align:center;z-index:6;color:#1A2438">
 <div style="font-family:D;font-size:{hfs}px;line-height:1">Our first review</div>
 <div style="font-family:D;font-size:{hfs}px;line-height:1.04;color:#2F7D74">is in!</div></div>
<div class="a" style="left:60px;right:60px;top:{suby}px;text-align:center;font-size:29px;line-height:1.35;font-weight:600;color:#1A2438;opacity:.85;z-index:6">Thank you, Bram, for trying the ADHD Debt Payoff Tracker.</div>
<div class="a" style="left:{round((W-cw)/2)-26}px;top:{cy}px;z-index:5;transform:rotate(-1.5deg);background:#FAF8F5;border-radius:30px;padding:26px;box-shadow:0 50px 80px -34px rgba(26,36,56,.55),0 0 0 3px #fff">
 <div style="width:{cw}px;height:{chh}px;background:url(file://{REV}) center/cover;border-radius:12px"></div></div>
<div class="a" style="left:{round((W-cw)/2)-10}px;top:{cy-26}px;z-index:7;transform:rotate(-4deg);background:#1A2438;color:#fff;font-size:18px;font-weight:800;letter-spacing:.18em;padding:10px 20px;border-radius:999px">REAL ETSY REVIEW</div>
<div class="a" style="left:{stx}px;top:{sty}px;width:150px;height:150px;border-radius:50%;background:#E9B949;z-index:8;transform:rotate(12deg);display:flex;align-items:center;justify-content:center;box-shadow:0 26px 40px -18px rgba(0,0,0,.5)"><svg width="76" height="76" viewBox="0 0 24 24"><path fill="#1A2438" d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.1 0 3.6 1.2 4.3 2.4h2c.7-1.2 2.2-2.4 4.3-2.4 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z"/></svg></div>
<div class="a" style="left:40px;right:40px;top:{cy+chh+52+46}px;text-align:center;font-family:H;font-weight:700;font-size:54px;color:#1A2438;z-index:6;transform:rotate(-2deg)">notes like this make our day.</div>
{shopbar(bary,'#1A2438','#FFF4E4',label,fs=28)}""",W,H,'#FFF4E4')
P['pin-debt-first-review']=review(1000,1500,112,372,520,840,1372,'ADHD DEBT PAYOFF TRACKER · SHOP',820,1040,
  [(20,24,150,90,3),(850,24,980,90,3),(30,230,300,330,6),(700,230,970,330,6),(20,1190,140,1340,4),(860,1190,980,1340,4)])
IG['ig-debt-first-review']=review(1080,1350,100,340,470,820,1236,'ADHD DEBT PAYOFF TRACKER · LINK IN BIO',890,920,
  [(20,22,170,80,3),(910,22,1060,80,3),(30,215,300,300,6),(780,215,1050,300,6),(20,1090,170,1210,3),(910,1090,1060,1210,3)])

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({'2026-12-25-'+k:v for k,v in P.items() if not only or k in only},1000,1500))
    print(render({'2026-12-25-'+k:v for k,v in IG.items() if not only or k in only},1080,1350))
