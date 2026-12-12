import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
from batch_2026_12_11_const import *
posts={}
HL=lambda x,y,w,hh,c,r=12: f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;border:5px solid {c};border-radius:{r}px;z-index:7"></div>'
def head(l1,l2,ink,acc,pillbg,pillfg,label,sub='',subc='#4B5663',align='center'):
    s=f'<div style="font-size:27px;line-height:36px;font-weight:500;color:{subc};margin-top:12px">{sub}</div>' if sub else ''
    return f'''<div class="a" style="left:60px;right:60px;top:110px;text-align:{align};z-index:5;color:{ink}">
 <div style="{pillsty};background:{pillbg};color:{pillfg}">{label}</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:24px">{l1}</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{acc};letter-spacing:-.02em">{l2}</div>{s}
</div>'''

# ---------- 1. Paycheck (Pinterest 09:00): small amounts add up — result card left, Growth calculator inputs right
gw=490; gs=gw/1032
posts['2026-12-14-paycheck-small-amounts']=page(f'''<div class="a" style="inset:0;background:linear-gradient(180deg,#1C3767,{NV} 70%)"></div>
<div class="a" style="left:-220px;top:900px;width:640px;height:640px;border-radius:50%;background:rgba(226,184,92,.08)"></div>
{brand('#AFC0DD')}
{head('Small amounts','add up.','#fff',GOLD,GOLD,NV,'ADHD PAYCHECK PLANNER','What $25 from every paycheck can grow into:','#C9D3E6')}
<div class="a" style="left:60px;top:575px;width:450px;z-index:5;background:{CRM};border-radius:30px;padding:34px 34px 30px;{SH}">
 <div style="font-size:20px;font-weight:700;letter-spacing:.16em;color:#6B7590">IN 10 YEARS, ABOUT</div>
 <div style="font-family:L;font-weight:700;font-size:92px;line-height:100px;color:{NV};margin-top:6px">$18,809</div>
 <div style="height:2px;background:#E3DACA;margin:22px 0 18px"></div>
 <div style="display:flex;justify-content:space-between;font-size:25px;line-height:34px;font-weight:500;color:#3C4660"><span>You put in</span><b style="color:{NV}">$13,000</b></div>
 <div style="display:flex;justify-content:space-between;font-size:25px;line-height:34px;font-weight:500;color:#3C4660;margin-top:10px"><span>Growth adds</span><b style="color:#B8862B">about $5,809</b></div>
</div>
{crop(P+'s-growth.png',540,478,gw,0,0,1032,1085,r=26,z=4,rot=2)}
<div class="a" style="left:70px;right:70px;top:1062px;text-align:center;font-size:22px;line-height:31px;font-weight:500;color:#AFC0DD;z-index:5">Weekly paychecks at 7% a year, from the planner’s Growth calculator.<br>An example only: real returns go up and down.</div>
{cta(GOLD,NV,'ADHD PAYCHECK PLANNER · SHOP NOW')}''')

# ---------- 2. Goal (IG + Pinterest 10:00): swap stop goals for start goals — 3 pairs + goal header crop
pair=lambda a,b: f'<div style="display:flex;align-items:center;gap:18px;background:#fff;border-radius:22px;padding:18px 26px;margin-bottom:14px;box-shadow:0 14px 26px -20px rgba(0,0,0,.4)"><div style="flex:1;font-size:26px;line-height:32px;font-weight:500;color:#8A847B;text-decoration:line-through;text-decoration-color:{RED};text-decoration-thickness:3px">{a}</div><div style="font-size:34px;font-weight:700;color:{RED}">→</div><div style="flex:1.15;font-size:28px;line-height:34px;font-weight:700;color:{GINK}">{b}</div></div>'
posts['2026-12-14-goal-start-goals']=page(f'''<div class="a" style="inset:0;background:{GBG}"></div>
<div class="a" style="right:-200px;top:330px;width:620px;height:620px;border-radius:50%;background:#E6DCCB"></div>
{brand('#6B655C')}
{head('Swap “stop” goals','for start goals.',GINK,BLU,GINK,'#fff','ADHD GOAL PLANNER 2027','In a study of 1,066 people, start goals worked more often.','#5D5A55')}
<div class="a" style="left:70px;right:70px;top:462px;z-index:5">
 {pair('Stop scrolling in bed','Read 2 pages in bed')}
 {pair('Stop being late','Leave 10 minutes earlier')}
 {pair('Stop skipping workouts','Walk 10 minutes after dinner')}
</div>
{crop(GO+'d-goal-detail.png',70,808,940,600,262,1350,470,r=28,z=4)}
<div class="a" style="right:50px;top:782px;z-index:8;background:{RED};color:#fff;border-radius:999px;padding:12px 26px;font-size:23px;font-weight:700;white-space:nowrap;transform:rotate(3deg);box-shadow:0 18px 30px -16px rgba(0,0,0,.5)">The planner offers to rewrite them</div>
{cta(GINK,'#fff','ADHD GOAL PLANNER 2027 · SHOP NOW')}''')

# ---------- 3. Debt (Pinterest 14:00): what is your debt costing per day — formula card + interest clock crop
dw=720; ds=dw/920
posts['2026-12-14-debt-cost-per-day']=page(f'''<div class="a" style="inset:0;background:linear-gradient(175deg,#33436A,{SL} 45%,{SLD})"></div>
<div class="a" style="left:-200px;top:820px;width:600px;height:600px;border-radius:50%;background:rgba(140,207,194,.07)"></div>
{brand('#A9B6CF')}
{head('What is your debt','costing you daily?','#fff',TEAL,TEAL,SLD,'ADHD DEBT PAYOFF TRACKER')}
<div class="a" style="left:70px;right:70px;top:428px;z-index:5;background:#fff;border-radius:30px;padding:30px 40px;text-align:center;{SH}">
 <div style="font-size:20px;font-weight:700;letter-spacing:.16em;color:{TEALD}">QUICK MATH FOR ONE DEBT</div>
 <div style="font-family:L;font-weight:700;font-size:58px;line-height:68px;color:{SLD};margin-top:8px">Balance × APR ÷ 365</div>
 <div style="font-size:26px;line-height:36px;font-weight:500;color:#4A5570;margin-top:10px">$5,000 at 24% APR ≈ <b style="color:{SLD}">$3.29 a day</b>, about $100 a month.</div>
</div>
{crop(DB+'d-home.png',180,728,dw,1880,430,920,470,r=26,z=4)}
<div class="a" style="left:180px;top:728px;width:{dw}px;height:{round(470*ds)}px;border:2px solid rgba(255,255,255,.18);border-radius:26px;z-index:5"></div>
<div class="a" style="left:{180+dw-330}px;top:700px;z-index:8;background:{TEAL};color:{SLD};border-radius:999px;padding:12px 26px;font-size:23px;font-weight:700;white-space:nowrap;transform:rotate(3deg);box-shadow:0 18px 30px -16px rgba(0,0,0,.5)">The tracker counts it for you</div>
<div class="a" style="left:70px;right:70px;top:{728+round(470*ds)+30}px;text-align:center;font-size:24px;line-height:32px;font-weight:500;color:#C9D3E6;z-index:5">Tip: add up all your debts to see your total daily cost.</div>
{cta(TEAL,SLD,'ADHD DEBT PAYOFF TRACKER · SHOP NOW')}''')

# ---------- 4. Pricing (Pinterest 20:00): selling wholesale? retail vs wholesale profit cards + true cost crop
wc=lambda lab,price,prof,bg,fg,lc,pc: f'<div style="flex:1;background:{bg};border-radius:28px;padding:26px 28px;text-align:center;box-shadow:0 20px 34px -24px rgba(0,0,0,.5)"><div style="font-size:21px;font-weight:700;letter-spacing:.16em;color:{lc}">{lab}</div><div style="font-family:L;font-weight:700;font-size:66px;line-height:74px;color:{fg};margin-top:6px">{price}</div><div style="height:2px;background:{lc};opacity:.3;margin:14px 0"></div><div style="font-size:23px;font-weight:500;color:{lc}">You keep</div><div style="font-family:L;font-weight:700;font-size:50px;line-height:58px;color:{pc}">{prof}<span style="font-family:P;font-size:22px;font-weight:500"> / unit</span></div></div>'
cw=880; cs=cw/1290
posts['2026-12-14-pricing-wholesale']=page(f'''<div class="a" style="inset:0;background:{PCR}"></div>
<div class="a" style="left:-180px;top:640px;width:600px;height:600px;border-radius:50%;background:#E9E1D0"></div>
{brand('#5C6670')}
{head('Selling wholesale?','Check this first.',PN,PT,PN,'#fff','ETSY PRICING CALCULATOR','Wholesale is often half your price. Your profit can shrink much more.')}
<div class="a" style="left:70px;right:70px;top:480px;z-index:5;display:flex;gap:20px">
 {wc('RETAIL','$20.95','$8.71','#FFFFFF',PN,'#6B7682',PT)}
 {wc('WHOLESALE','$10.48','$0.67',PN,'#FFFFFF','#AFC0CC',PG)}
</div>
{crop(PRC+'d-calculator.png',100,812,cw,590,1430,1290,400,r=24,z=4)}
<div class="a" style="left:{100+12}px;top:{812+round(232*cs)}px;width:{cw-24}px;height:{round(122*cs)}px;border:5px solid {PG};border-radius:12px;z-index:6"></div>
<div class="a" style="left:70px;right:70px;top:{812+round(400*cs)+24}px;text-align:center;font-size:24px;line-height:32px;font-weight:500;color:#4B5663;z-index:5">Your cost stays the same. Price retail so half still pays you.</div>
{cta(PN,'#fff','ETSY PRICING CALCULATOR · SHOP NOW')}''')

# ---------- 5. Budget (IG + Pinterest 18:00): plan January before it starts — wide plan-ahead crop + 3 step cards
st=lambda n,t: f'<div style="flex:1;background:#fff;border-radius:24px;padding:22px 22px;box-shadow:0 16px 28px -22px rgba(0,0,0,.45)"><span style="width:48px;height:48px;border-radius:50%;background:{G};color:#fff;font-size:24px;font-weight:700;display:inline-flex;align-items:center;justify-content:center">{n}</span><div style="font-size:27px;line-height:34px;font-weight:700;color:{INK};margin-top:14px">{t}</div></div>'
bw=940
posts['2026-12-14-budget-plan-january']=page(f'''<div class="a" style="inset:0;background:{BG}"></div>
<div class="a" style="right:-220px;top:-120px;width:640px;height:640px;border-radius:50%;background:{LIME};opacity:.5"></div>
{brand('#4A5641')}
{head('Plan January','before it starts.',INK,G,G,'#fff','ADHD BUDGET PLANNER','Do it now, while December is still going.','#4F5A47')}
{crop(B+'d-budget-jan.png',70,478,bw,515,150,2320,912,r=26,z=4)}
<div class="a" style="left:70px;right:70px;top:{478+round(912*bw/2320)+60}px;z-index:5;display:flex;gap:18px">
 {st('1','Start from this month’s plan')}
 {st('2','Add January’s one-off bills')}
 {st('3','Give every dollar a job')}
</div>
{cta(GD,'#fff','ADHD BUDGET PLANNER · SHOP NOW')}''')

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({k:v for k,v in posts.items() if not only or any(o in k for o in only)}))
