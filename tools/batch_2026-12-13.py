import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
from batch_2026_12_11_const import *
posts={}

# ---------- 1. Debt (IG + Pinterest): Snowball vs Avalanche explained, 2 method cards + laptop
mcard=lambda tag,t,s,ex,bg,fg,lc: f'<div style="flex:1;background:{bg};border-radius:28px;padding:26px 28px"><div style="font-size:22px;font-weight:700;letter-spacing:.16em;color:{lc}">{tag}</div><div style="font-family:L;font-weight:700;font-size:40px;line-height:46px;color:{fg};margin-top:10px">{t}</div><div style="font-size:23px;line-height:31px;font-weight:500;color:{fg};opacity:.85;margin-top:8px">{s}</div><div style="font-size:20px;line-height:28px;font-weight:500;color:{lc};margin-top:12px">{ex}</div></div>'
posts['2026-12-13-debt-which-first']=page(f'''<div class="a" style="inset:0;background:linear-gradient(175deg,#33436A,{SL} 45%,{SLD})"></div>
{brand('#A9B6CF')}
<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:#fff">
 <div style="{pillsty};background:{TEAL};color:{SLD}">ADHD DEBT PAYOFF TRACKER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Which debt do</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{TEAL};letter-spacing:-.02em">I pay first?</div>
</div>
<div class="a" style="left:70px;right:70px;top:420px;z-index:5;display:flex;gap:20px">
 {mcard('SNOWBALL','Smallest balance first','Quick wins keep you going.','Example: $3,271 interest',TEAL,SLD,'#1E4A45')}
 {mcard('AVALANCHE','Highest interest first','You pay the least interest.','Example: $3,155 interest','rgba(255,255,255,.1)','#FFFFFF','#BFD0EA')}
</div>
<div class="a" style="left:70px;right:70px;top:722px;text-align:center;font-size:24px;font-weight:500;color:#C9D3E6;z-index:5">Not sure? “Which method suits me?” helps you pick.</div>
{lap(DB+'d-plan.png',250,772,580,z=4)}
{cta(TEAL,SLD,'ADHD DEBT PAYOFF TRACKER · SHOP NOW')}''')

# ---------- 2. Pricing (IG + Pinterest): holiday sale -> break-even discount
sc=lambda lab,val,bg,fg,lc: f'<div style="flex:1;background:{bg};border-radius:24px;padding:22px 22px;text-align:center"><div style="font-size:19px;font-weight:700;letter-spacing:.14em;color:{lc}">{lab}</div><div style="font-family:L;font-weight:700;font-size:58px;line-height:66px;color:{fg};margin-top:4px">{val}</div></div>'
PW=700; ps=PW/840
posts['2026-12-13-pricing-holiday-sale']=page(f'''<div class="a" style="inset:0;background:{PCR}"></div>
<div class="a" style="right:-160px;top:560px;width:620px;height:620px;border-radius:50%;background:#E9E1D0"></div>
{brand('#5C6670')}
<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:{PN}">
 <div style="{pillsty};background:{PN};color:#fff">ETSY PRICING CALCULATOR</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Holiday sale coming?</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{PT};letter-spacing:-.02em">Know your limit.</div>
 <div style="font-size:27px;line-height:36px;font-weight:500;color:#4B5663;margin-top:12px">Discount past this and every sale loses money.</div>
</div>
<div class="a" style="left:70px;right:70px;top:492px;z-index:5;display:flex;gap:16px">
 {sc('YOUR PRICE','$20.95','#FFFFFF',PN,'#6B7682')}
 {sc('BREAK-EVEN','$11.33','#FFFFFF',PN,'#6B7682')}
 {sc('MAX DISCOUNT','45.9%',PN,'#FFFFFF',PG)}
</div>
{crop(PRC+'d-calculator.png',190,664,PW,1960,920,840,520,r=26)}
<div class="a" style="left:{190+6}px;top:{664+round(452*ps)}px;width:{PW-12}px;height:{round(58*ps)}px;border:5px solid {PG};border-radius:12px;z-index:6"></div>
<div class="a" style="left:70px;right:70px;top:1118px;text-align:center;font-size:20px;font-weight:500;color:#6B7682;z-index:5">Example from the app: a vanilla soy candle at a 40% margin target.</div>
{cta(PN,'#fff','ETSY PRICING CALCULATOR · SHOP NOW')}''')

# ---------- 3. Goal (Pinterest): pick a word for 2027 — word chips + hero crop
WORDS=['Steady','Gentle','Enough','Begin','Simple','Focus','Rest','Grow','Brave','Kind','Ready','Light']
chips=''.join(f'<span style="display:inline-block;margin:8px;padding:14px 30px;border-radius:999px;font-family:L;font-weight:700;font-size:40px;{"background:"+BLU+";color:#fff" if w=="Steady" else "background:#fff;color:"+GINK+";border:2px solid #DDD2C0"}">{w}</span>' for w in WORDS)
posts['2026-12-13-goal-word-of-year']=page(f'''<div class="a" style="inset:0;background:{GBG}"></div>
<div class="a" style="left:-180px;top:380px;width:600px;height:600px;border-radius:50%;background:#E6DCCB"></div>
{brand('#6B655C')}
<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:{GINK}">
 <div style="{pillsty};background:{GINK};color:#fff">ADHD GOAL PLANNER 2027</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Pick one word</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{BLU};letter-spacing:-.02em">for 2027.</div>
 <div style="font-size:27px;line-height:36px;font-weight:500;color:#5D5A55;margin-top:12px">Easier to remember than 10 resolutions. Save one:</div>
</div>
<div class="a" style="left:70px;right:70px;top:480px;text-align:center;z-index:5">{chips}</div>
{crop(GO+'d-today.png',90,884,900,588,155,2217,545,r=28)}
<div class="a" style="left:650px;top:850px;z-index:7;background:{RED};color:#fff;border-radius:999px;padding:12px 26px;font-size:23px;font-weight:700;transform:rotate(3deg);box-shadow:0 18px 30px -16px rgba(0,0,0,.5)">It greets you every day</div>
{cta(GINK,'#fff','ADHD GOAL PLANNER 2027 · SHOP NOW')}''')

# ---------- 4. Budget (Pinterest): hate logging? bank CSV import
bs=lambda n,t,s: f'<div style="display:flex;gap:18px;margin-bottom:30px"><span style="width:50px;height:50px;border-radius:50%;background:{G};color:#fff;font-size:25px;font-weight:700;display:inline-flex;align-items:center;justify-content:center;flex:none">{n}</span><div><div style="font-size:31px;line-height:37px;font-weight:700;color:{INK}">{t}</div><div style="font-size:23px;line-height:31px;font-weight:500;color:#4F5A47;margin-top:6px">{s}</div></div></div>'
posts['2026-12-13-budget-import-csv']=page(f'''<div class="a" style="inset:0;background:{BG}"></div>
<div class="a" style="right:-200px;top:420px;width:700px;height:700px;border-radius:50%;background:{LIME};opacity:.55"></div>
{brand('#4A5641')}
<div class="a" style="left:70px;right:70px;top:110px;z-index:5;color:{INK}">
 <div style="{pillsty};background:{G};color:#fff">ADHD BUDGET PLANNER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Hate logging</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{G};letter-spacing:-.02em">every purchase?</div>
 <div style="font-size:28px;line-height:36px;font-weight:500;color:#4F5A47;margin-top:12px">Import them from your bank instead:</div>
</div>
<div class="a" style="left:70px;top:520px;width:380px;z-index:5">
 {bs('1','Get your bank CSV','Download it from your online banking.')}
 {bs('2','Match columns once','Date, description, amount.')}
 {bs('3','Pick envelopes, import','Already-logged ones are skipped.')}
</div>
{img(B+'s-importbank.png',465,490,560,r=26,z=4)}
{cta(GD,'#fff','ADHD BUDGET PLANNER · SHOP NOW')}''')

# ---------- 5. Paycheck (Pinterest): free trials -> one big trial card with numbered parts (no laptop, nothing repeated)
CW=940; cs=CW/1032
badge=lambda n,x,y: f'<div class="a" style="left:{x}px;top:{y}px;width:60px;height:60px;border-radius:50%;background:{GOLD};color:{NV};font-size:30px;font-weight:700;display:flex;align-items:center;justify-content:center;z-index:8;box-shadow:0 10px 20px -8px rgba(0,0,0,.6)">{n}</div>'
leg=lambda n,t,s: f'<div style="flex:1;display:flex;gap:14px;align-items:flex-start"><span style="width:44px;height:44px;border-radius:50%;background:{GOLD};color:{NV};font-size:23px;font-weight:700;display:inline-flex;align-items:center;justify-content:center;flex:none">{n}</span><div><div style="font-size:30px;line-height:36px;font-weight:700;color:#fff">{t}</div><div style="font-size:23px;line-height:30px;font-weight:500;color:#C9D3E6;margin-top:4px">{s}</div></div></div>'
posts['2026-12-13-paycheck-free-trials-v2']=page(f'''<div class="a" style="inset:0;background:linear-gradient(180deg,#1C3767,{NV} 70%)"></div>
{brand('#AFC0DD')}
<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:#fff">
 <div style="{pillsty};background:{GOLD};color:{NV}">ADHD PAYCHECK PLANNER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Free trials that</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{GOLD};letter-spacing:-.02em">turn into charges?</div>
</div>
{img(P+'s-subdecide.png',70,478,CW,r=30,z=5)}
{badge('1',30,610)}
{badge('2',30,701)}
{badge('3',30,842)}
<div class="a" style="left:70px;right:70px;top:{478+round(508*cs)+64}px;z-index:5;display:flex;gap:22px">
 {leg('1','End date','So it can’t sneak up.')}
 {leg('2','How to cancel','Saved right there.')}
 {leg('3','Cancel or keep','Kept ones become bills.')}
</div>
{cta(GOLD,NV,'ADHD PAYCHECK PLANNER · SHOP NOW')}''')

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({k:v for k,v in posts.items() if not only or any(o in k for o in only)}))
