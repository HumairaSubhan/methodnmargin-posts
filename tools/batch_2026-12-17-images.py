"""Single images (no carousels) — owner 16 Dec evening — Pinterest pins, style v2 (1000x1500): poster / polaroid / editorial, like the owner's Etsy listing images."""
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
SNOW=(2080,1500,740,650)   # Weekly snowflakes card in What if lab
DL='https://www.etsy.com/listing/4630424586/adhd-debt-payoff-tracker-app-snowball'
P={}; IG={}
# ---------------- DEBT: $15 a week (polaroid look) ----------------
P['pin-debt-snowflakes']=polar('#DCEBEA','#1A2438','#2F7D74','$15 a week','still counts.',
  'Small weekly extras pay your debt off sooner.',A+'debt/d-whatif-card.png',SNOW,700,
  pill_sticker(610,418,'#2F7D74','#fff','#1A2438','IN THE','What if lab',rot=7,bigfs=50),
  'tiny amounts. real dates.','ADHD DEBT PAYOFF TRACKER · SHOP')
pw=560; ph=round(650*pw/740)
IG['ig-debt-snowflakes']=page(f"""{brand_lines('#1A2438','#2F7D74')}
<div class="a" style="left:40px;right:40px;top:108px;text-align:center;z-index:6;color:#1A2438">
 <div style="font-family:D;font-size:104px;line-height:1">$15 a week</div>
 <div style="font-family:D;font-size:104px;line-height:1.02;color:#2F7D74">still counts.</div>
 <div style="font-size:27px;line-height:37px;font-weight:600;margin-top:18px;opacity:.85">Small weekly extras pay your debt off sooner.</div></div>
{polaroid(A+'debt/d-whatif-card.png',round((1080-pw)/2)-22,425,pw,*SNOW,rot=-2.5)}
{pill_sticker(700,392,'#2F7D74','#fff','#1A2438','IN THE','What if lab',rot=8,bigfs=46)}
<div class="a" style="left:40px;right:40px;top:{425+ph+70}px;text-align:center;font-family:H;font-weight:700;font-size:54px;color:#1A2438;z-index:6;transform:rotate(-2deg)">tiny amounts. real dates.</div>
{shopbar(1236,'#1A2438','#DCEBEA','ADHD DEBT PAYOFF TRACKER · LINK IN BIO',fs=27)}""",1080,1350,'#DCEBEA')

# ---------------- BUDGET: yearly bills (editorial look) ----------------
BG='#E9EEE1'; INK='#1E3A14'; RU='#B8682F'
def budget(w,h,top_img,img_w,circ,note_y,bar_y,label,hfs):
    return page(f"""
<div class="a" style="left:60px;top:58px;font-family:D;font-size:36px;color:{INK};z-index:6">Method <span style="color:{RU}">&amp;</span> Margin</div>
<div class="a" style="right:60px;top:70px;font-size:15px;font-weight:800;letter-spacing:.2em;color:{RU};z-index:6">ADHD BUDGET PLANNER</div>
<div class="a" style="left:56px;top:140px;z-index:6;color:{INK}">
 <div style="font-family:D;font-size:{hfs}px;line-height:.98;letter-spacing:-.02em">Yearly bills</div>
 <div style="font-family:D;font-size:{hfs}px;line-height:1;letter-spacing:-.02em;color:{RU}">aren’t surprises.</div></div>
<div class="a" style="left:60px;right:60px;top:{140+hfs*2+40}px;font-size:28px;line-height:38px;font-weight:600;color:#3D4436;z-index:6">Set a little aside each month, so the big bill is <b style="color:{INK}">already covered</b> when it’s due.</div>
{polaroid(A+'budget/e-fund1.png',round((w-img_w)/2)+30,top_img,img_w,rot=2)}
{circ}
<div class="a" style="left:60px;right:60px;top:{note_y}px;text-align:center;font-family:H;font-weight:700;font-size:54px;color:{INK};z-index:6;transform:rotate(-2deg)">small bites. no july panic.</div>
{shopbar(bar_y,INK,BG,label,fs=27)}""",w,h,BG)
P['pin-budget-yearly-bills']=budget(1000,1500,560,800,circle(26,980,230,RU,'#fff','SPLIT IT','monthly','',rot=-10,bigfs=58),1192,1372,'ADHD BUDGET PLANNER · SHOP',112)
IG['ig-budget-yearly-bills']=budget(1080,1350,500,680,circle(46,800,220,RU,'#fff','SPLIT IT','monthly','',rot=-10,bigfs=56),1046,1236,'ADHD BUDGET PLANNER · LINK IN BIO',104)

if __name__=='__main__':
    import sys
    print(render({'2026-12-17-'+k:v for k,v in P.items()},1000,1500))
    print(render({'2026-12-17-'+k:v for k,v in IG.items()},1080,1350))
