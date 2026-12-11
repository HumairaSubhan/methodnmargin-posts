import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
from batch_2026_12_11_const import *
posts={}

# ---------- 1. Budget (IG + Pinterest): holiday impulse buys -> afford check + cool-off, steps left, 2 real screens right
st=lambda n,t,s: f'<div style="display:flex;gap:18px;margin-bottom:34px"><span style="width:52px;height:52px;border-radius:50%;background:{G};color:#fff;font-size:26px;font-weight:700;display:inline-flex;align-items:center;justify-content:center;flex:none">{n}</span><div><div style="font-size:32px;line-height:38px;font-weight:700;color:{INK}">{t}</div><div style="font-size:24px;line-height:32px;font-weight:500;color:#4F5A47;margin-top:6px">{s}</div></div></div>'
posts['2026-12-12-budget-december-autopilot']=page(f'''<div class="a" style="inset:0;background:{BG}"></div>
<div class="a" style="right:-180px;top:380px;width:700px;height:700px;border-radius:50%;background:{LIME};opacity:.55"></div>
{brand('#4A5641')}
<div class="a" style="left:70px;right:70px;top:110px;z-index:5;color:{INK}">
 <div style="{pillsty};background:{G};color:#fff">ADHD BUDGET PLANNER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">December spending</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{G};letter-spacing:-.02em">on autopilot?</div>
</div>
<div class="a" style="left:70px;top:470px;width:420px;z-index:5">
 {st('1','Check it first','“Can I afford this?” shows if it fits today’s amount.')}
 {st('2','Not sure? Wait.','Put it on the cool-off list for 48 hours.')}
 {st('3','Still want it?','Buy it and log it. No guilt.')}
</div>
{img(B+'s-afford.png',520,430,490,r=26,z=4)}
{img(B+'s-cooloff.png',520,914,490,r=26,z=5)}
{cta(GD,'#fff','ADHD BUDGET PLANNER · SHOP NOW')}''')

# ---------- 2. Paycheck (IG + Pinterest): myth vs fact cards + laptop with Plan spending
card=lambda lab,col,ic,txt,bg,fg,op: f'<div style="flex:1;background:{bg};border-radius:28px;padding:28px 30px;opacity:{op}"><div style="display:flex;align-items:center;gap:12px;font-size:22px;font-weight:700;letter-spacing:.18em;color:{col}">{ic}{lab}</div><div style="font-family:L;font-weight:700;font-size:38px;line-height:46px;color:{fg};margin-top:14px">{txt}</div></div>'
X='<span style="width:34px;height:34px;border-radius:50%;background:#C9534A;display:inline-flex;align-items:center;justify-content:center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></span>'
posts['2026-12-12-paycheck-myth-every-cent']=page(f'''<div class="a" style="inset:0;background:linear-gradient(180deg,#1C3767,{NV} 70%)"></div>
{brand('#AFC0DD')}
<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:#fff">
 <div style="{pillsty};background:{GOLD};color:{NV}">ADHD PAYCHECK PLANNER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Budgeting isn’t</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:92px;line-height:104px;color:{GOLD};letter-spacing:-.02em">tracking every cent.</div>
</div>
<div class="a" style="left:70px;right:70px;top:432px;z-index:5;display:flex;gap:20px">
 {card('MYTH','#F1B3AC',X,'Log every cent for a whole month.','rgba(255,255,255,.08)','#C9D3E6',1)}
 {card('FACT',NV,check(NV,GOLD,34),'Plan one paycheck at a time.',GOLD,NV,1)}
</div>
{lap(P+'d-plan.png',170,672,740,z=4)}
{cta(GOLD,NV,'ADHD PAYCHECK PLANNER · SHOP NOW')}''')

# ---------- 3. Goal (Pinterest): save-worthy 4 ways list left + habit card right
gi=lambda n,t,s: f'<div style="display:flex;gap:18px;padding:30px 0;border-top:2px solid #DDD2C0"><div style="font-family:L;font-weight:700;font-size:52px;line-height:52px;color:{BLU};width:40px;flex:none">{n}</div><div><div style="font-size:33px;line-height:40px;font-weight:700;color:{GINK}">{t}</div><div style="font-size:25px;line-height:33px;font-weight:500;color:#5D5A55;margin-top:6px">{s}</div></div></div>'
posts['2026-12-12-goal-habits-stick']=page(f'''<div class="a" style="inset:0;background:{GBG}"></div>
<div class="a" style="right:-160px;top:420px;width:640px;height:640px;border-radius:50%;background:#E6DCCB"></div>
{brand('#6B655C')}
<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:{GINK}">
 <div style="{pillsty};background:{GINK};color:#fff">ADHD GOAL PLANNER 2027</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Make habits stick,</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{BLU};letter-spacing:-.02em">the ADHD way.</div>
</div>
<div class="a" style="left:70px;top:446px;width:520px;z-index:5">
 {gi('1','Shrink it','A 2-minute version still counts.')}
 {gi('2','Add an if–then','“If it’s lunchtime, then I eat fruit first.”')}
 {gi('3','Count days, not streaks','22 of the last 30 days is a win.')}
 {gi('4','Plan one tiny step','Just today’s. Nothing more.')}
</div>
{img(GO+'e-habit.png',610,470,420,r=28,z=4,extra='transform:rotate(2deg)')}
{cta(GINK,'#fff','ADHD GOAL PLANNER 2027 · SHOP NOW')}''')

# ---------- 4. Debt (Pinterest): minimums only vs plan, 2 stat cards + strategy race with highlights
RW=940; rs=RW/2222
hlr=lambda y,col: f'<div class="a" style="left:{70+8}px;top:{730+round(y*rs)}px;width:{RW-16}px;height:{round(96*rs)}px;border:5px solid {col};border-radius:14px;z-index:6"></div>'
stat=lambda lab,val,bg,fg,lc: f'<div style="flex:1;background:{bg};border-radius:28px;padding:26px 30px"><div style="font-size:22px;font-weight:700;letter-spacing:.16em;color:{lc}">{lab}</div><div style="font-family:L;font-weight:700;font-size:78px;line-height:88px;color:{fg};margin-top:6px">{val}</div></div>'
posts['2026-12-12-debt-minimums-only']=page(f'''<div class="a" style="inset:0;background:linear-gradient(175deg,#33436A,{SL} 45%,{SLD})"></div>
{brand('#A9B6CF')}
<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:#fff">
 <div style="{pillsty};background:{TEAL};color:{SLD}">ADHD DEBT PAYOFF TRACKER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Paying only</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:100px;line-height:108px;color:{TEAL};letter-spacing:-.02em">the minimum?</div>
 <div style="font-size:28px;line-height:36px;font-weight:500;color:#C9D3E6;margin-top:10px">Same debts. Two very different end dates:</div>
</div>
<div class="a" style="left:70px;right:70px;top:500px;z-index:5;display:flex;gap:20px">
 {stat('MINIMUMS ONLY','Oct 2039','rgba(255,255,255,.08)','#F1B3AC','#F1B3AC')}
 {stat('SNOWBALL PLAN','Dec 2028',TEAL,SLD,'#1E4A45')}
</div>
{crop(DB+'e-race.png',70,730,RW,0,0,2222,912,r=24)}
{hlr(268,'#E9B44C')}{hlr(770,'#E06B5F')}
<div class="a" style="left:70px;right:70px;top:1128px;text-align:center;font-size:20px;font-weight:500;color:#A9B6CF;z-index:5">Example from the app’s sample data, $1,850 a month on Snowball.</div>
{cta(TEAL,SLD,'ADHD DEBT PAYOFF TRACKER · SHOP NOW')}''')

# ---------- 5. Pricing (Pinterest): 3 mistakes list + price comparison table
mk=lambda n,t,s: f'<div style="display:flex;gap:20px;align-items:flex-start;margin-bottom:26px"><span style="width:52px;height:52px;border-radius:16px;background:#C9534A;color:#fff;font-size:26px;font-weight:700;display:inline-flex;align-items:center;justify-content:center;flex:none">{n}</span><div><div style="font-size:32px;line-height:38px;font-weight:700;color:{PN}">{t}</div><div style="font-size:24px;line-height:32px;font-weight:500;color:#5B6470;margin-top:4px">{s}</div></div></div>'
posts['2026-12-12-pricing-3-mistakes']=page(f'''<div class="a" style="inset:0;background:{PCR}"></div>
<div class="a" style="left:-200px;top:330px;width:620px;height:620px;border-radius:50%;background:#E9E1D0"></div>
{brand('#5C6670')}
<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:{PN}">
 <div style="{pillsty};background:{PN};color:#fff">ETSY PRICING CALCULATOR</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">3 pricing mistakes</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{PT};letter-spacing:-.02em">Etsy sellers make.</div>
</div>
<div class="a" style="left:90px;right:90px;top:440px;z-index:5">
 {mk('1','Not paying yourself','Your time is a cost. Add labor to every unit.')}
 {mk('2','Forgetting the fees','Etsy takes a cut of every sale. Price it in.')}
 {mk('3','No break-even number','Know the lowest price before you lose money.')}
</div>
{crop(PRC+'e-table.png',90,800,900,0,0,2240,948,r=24)}
<div class="a" style="left:640px;top:772px;z-index:7;background:{PT};color:#fff;border-radius:999px;padding:12px 24px;font-size:22px;font-weight:700;transform:rotate(2deg);box-shadow:0 18px 30px -16px rgba(0,0,0,.5)">Compare 6 prices side by side</div>
{cta(PN,'#fff','ETSY PRICING CALCULATOR · SHOP NOW')}''')

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({k:v for k,v in posts.items() if not only or any(o in k for o in only)}))
