import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
GO=ROOT+'/assets/goal/'; DB=ROOT+'/assets/debt/'; PRC=ROOT+'/assets/pricing/'
# new product palettes (match Etsy listing images)
GBG='#F1EADF'; GINK='#1C1C1C'; BLU='#2456E0'; RED='#D23A2E'                 # Goal Planner 2027
SL='#27344F'; SLD='#1A2438'; TEAL='#8CCFC2'; TEALD='#2F7D74'                 # Debt Payoff Tracker
PN='#0F2230'; PT='#14A39A'; PCR='#F5F0E6'; PG='#E3B65A'                      # Pricing App
pillsty='border-radius:999px;padding:10px 24px;font-size:20px;font-weight:700;letter-spacing:.16em;display:inline-block'
def crop(p,x,y,w,cx,cy,cw,ch,r=22,z=4,rot=0):
    W,H=sz(p); s=w/cw; hh=round(ch*s)
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;border-radius:{r}px;overflow:hidden;z-index:{z};transform:rotate({rot}deg);{SH};background:url(file://{p}) no-repeat;background-size:{round(W*s)}px {round(H*s)}px;background-position:-{round(cx*s)}px -{round(cy*s)}px"></div>'
posts={}

# ---------- 1. Goal Planner 2027 (IG + Pinterest): problem -> 3-step fix, screenshot strip then step cards
step=lambda n,t,s: f'<div style="flex:1;background:#fff;border-radius:26px;padding:26px 26px 24px;box-shadow:0 24px 40px -28px rgba(0,0,0,.35)"><div style="width:58px;height:58px;border-radius:50%;background:{BLU};color:#fff;font-size:30px;font-weight:700;display:flex;align-items:center;justify-content:center">{n}</div><div style="font-size:33px;line-height:40px;font-weight:700;color:{GINK};margin-top:18px">{t}</div><div style="font-size:25px;line-height:33px;font-weight:500;color:#5D5A55;margin-top:10px">{s}</div></div>'
posts['2026-12-11-goal-new-year-goals']=page(f'''<div class="a" style="inset:0;background:{GBG}"></div>
<div class="a" style="right:-200px;top:-160px;width:560px;height:560px;border-radius:50%;background:#E6DCCB"></div>
{brand('#6B655C')}
<div class="a" style="left:70px;right:70px;top:110px;z-index:5;color:{GINK}">
 <div style="{pillsty};background:{GINK};color:#fff">ADHD GOAL PLANNER 2027</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">New Year goals</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{BLU};letter-spacing:-.02em">gone by February?</div>
</div>
{crop(GO+'e-today-cards.png',70,462,940,0,0,2236,900,r=26)}
<div class="a" style="right:60px;top:408px;z-index:7;background:{RED};color:#fff;border-radius:999px;padding:12px 28px;font-size:24px;font-weight:700;transform:rotate(3deg);box-shadow:0 18px 30px -16px rgba(0,0,0,.5)">Check-ins in Jan &amp; Feb</div>
<div class="a" style="left:70px;right:70px;top:876px;z-index:5;display:flex;gap:20px">
 {step('1','Pick 3 goals','Park extra ideas on a Someday list.')}
 {step('2','One tiny step','A 2-minute version still counts.')}
 {step('3','Missed a day?','Nothing resets. Totals only grow.')}
</div>
{cta(GINK,'#fff','ADHD GOAL PLANNER 2027 · SHOP NOW')}''')

# ---------- 2. Debt Payoff Tracker (IG + Pinterest): dark slate, numbered list then plan screenshot
li=lambda n,t: f'<div style="display:flex;align-items:center;gap:22px;margin-top:24px"><span style="width:58px;height:58px;border-radius:16px;background:{TEAL};color:{SLD};font-size:28px;font-weight:700;display:inline-flex;align-items:center;justify-content:center;flex:none">{n}</span><span style="font-size:34px;line-height:42px;font-weight:500;color:#fff">{t}</span></div>'
posts['2026-12-11-debt-end-date']=page(f'''<div class="a" style="inset:0;background:linear-gradient(175deg,#33436A,{SL} 45%,{SLD})"></div>
{brand('#A9B6CF')}
<div class="a" style="left:70px;right:70px;top:110px;z-index:5;color:#fff">
 <div style="{pillsty};background:{TEAL};color:{SLD}">ADHD DEBT PAYOFF TRACKER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Debt feels endless?</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{TEAL};letter-spacing:-.02em">Give it an end date.</div>
 <div style="margin-top:16px">
  {li('1','List each debt: balance, APR, minimum.')}
  {li('2','Pick a method: Snowball or Avalanche.')}
  {li('3','Set your monthly budget. See your date.')}
 </div>
</div>
{crop(DB+'e-plan.png',70,712,940,0,0,2222,968,r=26)}
{cta(TEAL,SLD,'ADHD DEBT PAYOFF TRACKER · SHOP NOW')}''')

# ---------- 3. Pricing App (Pinterest only, business board): save-worthy 4-number list left, tall result panel right
num=lambda n,t,s: f'<div style="display:flex;gap:20px;padding:22px 0;border-top:2px solid #E2D9C6"><div style="font-family:L;font-weight:700;font-size:56px;line-height:56px;color:{PT};width:44px;flex:none">{n}</div><div><div style="font-size:31px;line-height:38px;font-weight:700;color:{PN}">{t}</div><div style="font-size:23px;line-height:31px;font-weight:500;color:#5B6470;margin-top:6px">{s}</div></div></div>'
posts['2026-12-11-pricing-4-numbers']=page(f'''<div class="a" style="inset:0;background:{PCR}"></div>
<div class="a" style="right:-140px;top:430px;width:620px;height:620px;border-radius:50%;background:#E9E1D0"></div>
{brand('#5C6670')}
<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:{PN}">
 <div style="{pillsty};background:{PN};color:#fff">ETSY PRICING CALCULATOR</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Pricing on Etsy?</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:92px;line-height:102px;color:{PT};letter-spacing:-.02em">Know these 4 numbers.</div>
</div>
<div class="a" style="left:70px;top:476px;width:500px;z-index:5">
 {num('1','True cost','Materials, packaging, labor and overhead for one unit.')}
 {num('2','Selling fees','What Etsy and payment processing take per sale.')}
 {num('3','Profit margin','Profit as a % of your selling price.')}
 {num('4','Break-even price','Below this, every sale loses money.')}
</div>
{crop(PRC+'e-result.png',600,486,410,0,0,844,1180,r=26)}
<div class="a" style="left:540px;top:1048px;z-index:7;background:{PT};color:#fff;border-radius:999px;padding:14px 26px;font-size:24px;font-weight:700;transform:rotate(-3deg);box-shadow:0 18px 30px -16px rgba(0,0,0,.5)">Etsy fees filled in with one tap</div>
{cta(PN,'#fff','ETSY PRICING CALCULATOR · SHOP NOW')}''')

# ---------- 4. Paycheck Planner (Pinterest only): navy, white checklist card + left-to-spend card overlapping
ck=lambda t,s: f'<div style="display:flex;gap:20px;align-items:flex-start;padding:14px 0"><span style="width:42px;height:42px;border-radius:12px;border:4px solid {NV};flex:none;margin-top:2px;display:inline-flex;align-items:center;justify-content:center"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#B8862F" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"/></svg></span><div><div style="font-size:31px;line-height:38px;font-weight:700;color:{NV}">{t}</div><div style="font-size:23px;line-height:31px;font-weight:500;color:#5F6675;margin-top:4px">{s}</div></div></div>'
posts['2026-12-11-paycheck-payday-routine']=page(f'''<div class="a" style="inset:0;background:linear-gradient(180deg,#1C3767,{NV} 65%)"></div>
{brand('#AFC0DD')}
<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:#fff">
 <div style="{pillsty};background:{GOLD};color:{NV}">ADHD PAYCHECK PLANNER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Broke before</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:100px;line-height:108px;color:{GOLD};letter-spacing:-.02em">next payday?</div>
</div>
<div class="a" style="left:70px;right:70px;top:430px;z-index:5;background:{CRM};border-radius:30px;padding:26px 40px 16px;box-shadow:0 30px 50px -30px rgba(0,0,0,.6)">
 <div style="font-size:20px;font-weight:700;letter-spacing:.2em;color:#9A7A3A">DO THIS EVERY PAYDAY</div>
 {ck('Set bills aside first','Everything due before the next payday.')}
 {ck('Plan the must-spends','Groceries, gas, the basics.')}
 {ck('Split the rest by days left','That’s your daily amount.')}
</div>
{img(P+'e-hero.png',250,812,580,r=28,z=6,rot=-2)}
{cta(GOLD,NV,'ADHD PAYCHECK PLANNER · SHOP NOW')}''')

# ---------- 5. Budget Planner (Pinterest only): light, 3 rows "job -> real tile"
row=lambda n,t,s,tile: f'<div style="display:flex;align-items:center;gap:30px;margin-top:44px"><div style="flex:1"><div style="display:flex;align-items:center;gap:14px"><span style="width:46px;height:46px;border-radius:50%;background:{G};color:#fff;font-size:24px;font-weight:700;display:inline-flex;align-items:center;justify-content:center">{n}</span><span style="font-size:34px;font-weight:700;color:{INK}">{t}</span></div><div style="font-size:25px;line-height:33px;font-weight:500;color:#4F5A47;margin-top:8px">{s}</div></div><img src="file://{B}e-tile-{tile}.png" style="width:470px;height:{h(B+"e-tile-"+tile+".png",470)}px;border-radius:22px;{SH};flex:none"></div>'
posts['2026-12-11-budget-every-dollar-a-job']=page(f'''<div class="a" style="inset:0;background:{BG}"></div>
<div class="a" style="left:-200px;top:520px;width:640px;height:640px;border-radius:50%;background:{LIME};opacity:.5"></div>
{brand('#4A5641')}
<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:{INK}">
 <div style="{pillsty};background:{G};color:#fff">ADHD BUDGET PLANNER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">Give every dollar</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:100px;line-height:108px;color:{G};letter-spacing:-.02em">a job.</div>
 <div style="font-size:28px;line-height:38px;font-weight:500;color:#4F5A47;margin-top:12px">Money with no plan tends to disappear. Send it here:</div>
</div>
<div class="a" style="left:70px;right:70px;top:510px;z-index:5;background:rgba(255,255,255,.55);border-radius:32px;padding:0 34px 44px">
 {row('1','Set aside first','Bills, subscriptions, sinking funds, goals, debt.','setaside')}
 {row('2','Envelopes','Groceries, eating out, getting around, fun.','envelopes')}
 {row('3','No job yet?','Add it to an envelope or keep it as a cushion.','nojob')}
</div>
{cta(GD,'#fff','ADHD BUDGET PLANNER · SHOP NOW')}''')

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({k:v for k,v in posts.items() if not only or any(o in k for o in only)}))
