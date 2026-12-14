import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
from batch_2026_12_11_const import *
posts={}
def head(l1,l2,ink,acc,pillbg,pillfg,label,sub='',subc='#4B5663'):
    s=f'<div style="font-size:27px;line-height:36px;font-weight:500;color:{subc};margin-top:12px">{sub}</div>' if sub else ''
    return f'''<div class="a" style="left:60px;right:60px;top:110px;text-align:center;z-index:5;color:{ink}">
 <div style="{pillsty};background:{pillbg};color:{pillfg}">{label}</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">{l1}</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{acc};letter-spacing:-.02em">{l2}</div>{s}
</div>'''
TAG=lambda txt,bg,fg,pos: f'<div class="a" style="{pos};z-index:8;background:{bg};color:{fg};border-radius:999px;padding:12px 26px;font-size:23px;font-weight:700;white-space:nowrap;transform:rotate(3deg);box-shadow:0 18px 30px -16px rgba(0,0,0,.5)">{txt}</div>'
BOX=lambda x,y,w,hh,c: f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;border:5px solid {c};border-radius:12px;z-index:6"></div>'

# ---------- 1. Pricing (Pinterest SB 09:00): count the ones you can't sell — wastage crop + price strip
s1=940/1340
posts['2026-12-15-pricing-wastage']=page(f'''<div class="a" style="inset:0;background:{PCR}"></div>
<div class="a" style="right:-200px;top:380px;width:600px;height:600px;border-radius:50%;background:#E9E1D0"></div>
{brand('#5C6670')}
{head('Some never sell.','Price them in.',PN,PT,PN,'#fff','ETSY PRICING CALCULATOR','Breakage, misprints, samples: count them as wastage.')}
{crop(PRC+'d-calculator-waste10.png',70,478,940,560,1390,1340,430,r=24,z=4)}
{BOX(70+round(676*s1),478+round(112*s1),round(600*s1),round(98*s1),PG)}
{TAG('1 in 10 can’t be sold',PN,'#fff','right:60px;top:452px')}
<div class="a" style="left:70px;right:70px;top:{478+round(430*s1)+34}px;z-index:5;background:{PN};border-radius:30px;padding:30px 40px;text-align:center;{SH}">
 <div style="font-size:21px;font-weight:700;letter-spacing:.16em;color:#AFC0CC">RECOMMENDED PRICE</div>
 <div style="display:flex;align-items:center;justify-content:center;gap:34px;margin-top:6px">
  <span style="font-family:L;font-weight:700;font-size:64px;color:#7D8C99;text-decoration:line-through;text-decoration-thickness:4px">$20.95</span>
  <span style="font-size:52px;font-weight:700;color:{PT}">→</span>
  <span style="font-family:L;font-weight:700;font-size:84px;color:{PG}">$22.95</span>
 </div>
 <div style="font-size:24px;font-weight:500;color:#C9D3DC;margin-top:4px">Same 40% margin target, with the lost units counted.</div>
</div>
<div class="a" style="left:70px;right:70px;top:1092px;text-align:center;font-size:23px;font-weight:500;color:#4B5663;z-index:5">Tip: for one month, write down how many you lose per batch.</div>
{cta(PN,'#fff','ETSY PRICING CALCULATOR · SHOP NOW')}''')

# ---------- 2. Debt (IG + Pinterest 10:00): buy now, pay later is still debt — tips left, Laptop BNPL card right
dw=490; ds=dw/713
tip=lambda n,t: f'<div style="display:flex;gap:18px;align-items:flex-start;margin-bottom:30px"><span style="flex:none;width:54px;height:54px;border-radius:50%;background:{TEAL};color:{SLD};font-size:27px;font-weight:700;display:flex;align-items:center;justify-content:center">{n}</span><div style="font-size:31px;line-height:40px;font-weight:600;color:#fff;padding-top:4px">{t}</div></div>'
posts['2026-12-15-debt-bnpl']=page(f'''<div class="a" style="inset:0;background:linear-gradient(175deg,#33436A,{SL} 45%,{SLD})"></div>
<div class="a" style="right:-220px;top:760px;width:640px;height:640px;border-radius:50%;background:rgba(140,207,194,.07)"></div>
{brand('#A9B6CF')}
{head('Buy now, pay later','is still debt.','#fff',TEAL,TEAL,SLD,'ADHD DEBT PAYOFF TRACKER','Small plans stack up fast in December. Try this:','#C9D3E6')}
<div class="a" style="left:66px;top:610px;width:440px;z-index:5">
 {tip('1','List every plan, even the small ones')}
 {tip('2','Add up what’s due this month')}
 {tip('3','Track them next to your other debts')}
</div>
{crop(DB+'d-debts.png',534,500,dw,586,859,713,799,r=26,z=4,rot=2)}
{TAG('Installments left, right there',TEAL,SLD,'right:46px;top:'+str(500+round(799*ds)-16)+'px')}
{cta(TEAL,SLD,'ADHD DEBT PAYOFF TRACKER · SHOP NOW')}''')

# ---------- 3. Budget (Pinterest 14:00): envelope empty mid-month — big used-up window
uw=680
posts['2026-12-15-budget-envelope-empty']=page(f'''<div class="a" style="inset:0;background:{BG}"></div>
<div class="a" style="left:-240px;top:520px;width:660px;height:660px;border-radius:50%;background:{LIME};opacity:.5"></div>
{brand('#4A5641')}
{head('Envelope empty','mid-month?',INK,G,G,'#fff','ADHD BUDGET PLANNER','The planner gives you options, not guilt.','#4F5A47')}
{img(B+'s-usedup.png',200,470,uw,r=28,z=4)}
{TAG('No reset. No shame.',G,'#fff','left:110px;top:'+str(470+round(1008*uw/1080)-30)+'px;transform:rotate(-3deg)')}
{cta(GD,'#fff','ADHD BUDGET PLANNER · SHOP NOW')}''')

# ---------- 4. Paycheck (IG + Pinterest 18:00): a 5-minute money reset — window left, next steps right
rw=560
nx=lambda n,t: f'<div style="display:flex;gap:16px;align-items:center;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.14);border-radius:20px;padding:16px 20px;margin-bottom:14px"><span style="flex:none;width:44px;height:44px;border-radius:50%;background:{GOLD};color:{NV};font-size:22px;font-weight:700;display:flex;align-items:center;justify-content:center">{n}</span><span style="font-size:27px;line-height:33px;font-weight:600;color:#fff">{t}</span></div>'
posts['2026-12-15-paycheck-weekly-reset']=page(f'''<div class="a" style="inset:0;background:linear-gradient(180deg,#1C3767,{NV} 70%)"></div>
<div class="a" style="right:-220px;top:880px;width:620px;height:620px;border-radius:50%;background:rgba(226,184,92,.08)"></div>
{brand('#AFC0DD')}
{head('A 5-minute','money reset.','#fff',GOLD,GOLD,NV,'ADHD PAYCHECK PLANNER','Once a week. Skip any step you want.','#C9D3E6')}
{img(P+'s-reset.png',56,486,rw,r=26,z=4,rot=-2)}
<div class="a" style="left:650px;top:500px;width:370px;z-index:5">
 <div style="font-size:21px;font-weight:700;letter-spacing:.18em;color:{GOLD};margin-bottom:16px">THEN</div>
 {nx('2','Upcoming bills')}
 {nx('3','Safe to spend')}
 {nx('4','Planned purchases')}
 {nx('5','Anything to adjust?')}
</div>
<div class="a" style="left:70px;right:70px;top:1062px;text-align:center;font-size:23px;line-height:32px;font-weight:500;color:#AFC0DD;z-index:5">Pick a reset day and it shows up in “What should I do right now?”</div>
{cta(GOLD,NV,'ADHD PAYCHECK PLANNER · SHOP NOW')}''')

# ---------- 5. Goal (Pinterest 20:00): goals fading? review them weekly — 3 question cards + past reviews crop
q=lambda t: f'<div style="flex:1;background:#fff;border-radius:22px;padding:24px 20px;text-align:center;font-size:28px;line-height:35px;font-weight:700;color:{GINK};box-shadow:0 14px 26px -20px rgba(0,0,0,.4)">{t}</div>'
gw=940; gs=gw/2290
posts['2026-12-15-goal-weekly-review']=page(f'''<div class="a" style="inset:0;background:{GBG}"></div>
<div class="a" style="left:-220px;top:700px;width:620px;height:620px;border-radius:50%;background:#E6DCCB"></div>
{brand('#6B655C')}
{head('Goals fading?','Review them weekly.',GINK,BLU,GINK,'#fff','ADHD GOAL PLANNER 2027','Two minutes, three questions, no grades:','#5D5A55')}
<div class="a" style="left:70px;right:70px;top:470px;z-index:5;display:flex;gap:16px">
 {q('What worked?')}{q('What got in the way?')}{q('One tiny step for next week')}
</div>
{crop(GO+'d-review.png',70,668,gw,548,1135,2290,826,r=28,z=4)}
{TAG('Your answers stay here',BLU,'#fff','right:50px;top:642px')}
<div class="a" style="left:70px;right:70px;top:{668+round(826*gs)+30}px;text-align:center;font-size:23px;font-weight:500;color:#5D5A55;z-index:5">Missed a week? Any day can be day one.</div>
{cta(GINK,'#fff','ADHD GOAL PLANNER 2027 · SHOP NOW')}''')

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({k:v for k,v in posts.items() if not only or any(o in k for o in only)}))
