import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib import *
def crop(p,x,y,w,cx,cy,cw,ch,r=26,z=4,rot=0):
    W,H=sz(p); s=w/cw; hh=round(ch*s)
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;border-radius:{r}px;overflow:hidden;z-index:{z};transform:rotate({rot}deg);{SH};background:url(file://{p}) no-repeat;background-size:{round(W*s)}px {round(H*s)}px;background-position:-{round(cx*s)}px -{round(cy*s)}px"></div>'
pillsty='border-radius:999px;padding:10px 24px;font-size:20px;font-weight:700;letter-spacing:.16em;display:inline-block'
posts={}

# 12:00 — Budget: sinking funds, dark green, two stacked straight fund cards + clay sticker
posts['2026-11-30-budget-sinking-funds']=page(f'''<div class="a" style="inset:0;background:linear-gradient(170deg,{G},{GD} 70%)"></div>
{brand('#BFD6A6')}
<div class="a" style="left:70px;top:120px;width:940px;z-index:5;color:#fff">
 <div style="{pillsty};background:{LIME};color:{GD}">ADHD BUDGET PLANNER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:26px">Big yearly bills?</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;color:{LIME};letter-spacing:-.02em">Save a bit monthly.</div>
 <div style="font-size:29px;line-height:40px;font-weight:500;color:#D9E8C8;margin-top:16px">Sinking funds split holiday gifts, car insurance and more into small monthly amounts.</div>
</div>
{img(B+'e-fund1.png',330,555,680,r=28,z=4)}
{img(B+'e-fund2.png',70,760,680,r=28,z=5)}
<div class="a" style="left:60px;top:545px;width:240px;height:240px;border-radius:50%;background:{CL};color:#fff;z-index:7;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate(-8deg);box-shadow:0 20px 34px -16px rgba(0,0,0,.6)"><div style="font-size:19px;font-weight:700;letter-spacing:.14em">NO MORE</div><div style="font-family:L;font-style:italic;font-weight:700;font-size:40px;line-height:44px">surprise<br>bills</div></div>
{cta(LIME,GD,'ADHD BUDGET PLANNER · SHOP NOW')}''')

# 14:00 — Paycheck: net worth, cream equation poster (own − owe = net worth) + net worth card
row=lambda op,lab,val,big=False: f'<div style="display:flex;align-items:baseline;justify-content:space-between;padding:26px 0;border-top:{"3px solid "+NV if big else "2px solid #E4DCC8"}"><span style="font-size:{40 if big else 32}px;font-weight:700;color:{NV}"><span style="color:#B8862F;display:inline-block;width:44px">{op}</span>{lab}</span><span style="font-family:L;font-weight:700;font-size:{52 if big else 38}px;color:{NV}">{val}</span></div>'
posts['2026-11-30-paycheck-net-worth']=page(f'''<div class="a" style="inset:0;background:{CRM}"></div>
<div class="a" style="left:-180px;top:880px;width:560px;height:560px;border-radius:50%;background:#ECE3CF"></div>
{brand('#5A5F6B')}
<div class="a" style="left:60px;right:60px;top:120px;text-align:center;z-index:5;color:#141B2D">
 <div style="{pillsty};background:{NV};color:#fff">ADHD PAYCHECK PLANNER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:26px">Know where you</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:100px;line-height:108px;color:#B8862F;letter-spacing:-.02em">really stand.</div>
</div>
<div class="a" style="left:90px;right:90px;top:465px;z-index:5;background:#fff;border-radius:30px;padding:30px 44px 22px;box-shadow:0 30px 50px -30px rgba(0,0,0,.35)">
 <div style="font-size:20px;font-weight:700;letter-spacing:.2em;color:#8A8F9C;margin-bottom:6px">NET WORTH, SIMPLY</div>
 {row('','What you own','$17,640')}
 {row('−','What you owe','$6,530')}
 {row('=','Net worth','$11,110',True)}
</div>
<div class="a" style="left:90px;right:90px;top:985px;z-index:5;display:flex;gap:22px">
 <div style="flex:1;background:{NV};color:#fff;border-radius:26px;padding:24px 28px"><div style="font-size:19px;font-weight:700;letter-spacing:.16em;color:{GOLD}">NO BANK LOGIN</div><div style="font-size:26px;line-height:35px;font-weight:500;margin-top:8px;color:#E4EAF5">You type it in. It stays on your device.</div></div>
 <div style="flex:1;background:{NV};color:#fff;border-radius:26px;padding:24px 28px"><div style="font-size:19px;font-weight:700;letter-spacing:.16em;color:{GOLD}">TREND &gt; NUMBER</div><div style="font-size:26px;line-height:35px;font-weight:500;margin-top:8px;color:#E4EAF5">Next month you’ll see the change.</div></div>
</div>
{cta(NV,'#fff','ADHD PAYCHECK PLANNER · SHOP NOW')}''')

# 17:00 — Budget: "I spent…" quick log, annotated close-up of the sheet with numbered callouts (light cream)
note=lambda x,y,n,t,rot=0: f'<div class="a" style="left:{x}px;top:{y}px;z-index:7;display:flex;align-items:center;gap:12px;background:{GD};color:#fff;border-radius:18px;padding:12px 22px 12px 12px;font-size:25px;font-weight:700;transform:rotate({rot}deg);box-shadow:0 18px 30px -16px rgba(0,0,0,.5)"><span style="width:40px;height:40px;border-radius:50%;background:{LIME};color:{GD};display:inline-flex;align-items:center;justify-content:center;font-size:22px">{n}</span>{t}</div>'
posts['2026-11-30-budget-quick-log']=page(f'''<div class="a" style="inset:0;background:{BG}"></div>
<div class="a" style="right:-160px;top:420px;width:640px;height:640px;border-radius:50%;background:{LIME};opacity:.55"></div>
{brand('#4A5641')}
<div class="a" style="left:60px;right:60px;top:120px;text-align:center;z-index:5;color:{INK}">
 <div style="{pillsty};background:{G};color:#fff">ADHD BUDGET PLANNER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:26px">Spent it? Log it.</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:100px;line-height:108px;color:{G};letter-spacing:-.02em">Then move on.</div>
</div>
{img(B+'s-logspend.png',410,450,610,r=28,z=4)}
{note(50,505,'1','How much?',-3)}
{note(50,640,'2','Which envelope?',2)}
{note(50,965,'3','Tap Save',-2)}
<div class="a" style="left:60px;right:60px;top:1085px;text-align:center;z-index:6;font-family:L;font-style:italic;font-weight:600;font-size:36px;line-height:44px;color:{GD}">The note is optional. Your envelope updates.</div>
{cta(GD,'#fff','ADHD BUDGET PLANNER · SHOP NOW')}''')

# 19:00 — Paycheck: insights, navy, centered phone with floating stat chips on both sides
chip=lambda x,y,lab,val,rot: f'<div class="a" style="left:{x}px;top:{y}px;width:250px;z-index:7;background:#fff;color:{NV};border-radius:22px;padding:18px 22px;transform:rotate({rot}deg);box-shadow:0 22px 36px -18px rgba(0,0,0,.6)"><div style="font-size:18px;font-weight:700;letter-spacing:.14em;color:#7A8296">{lab}</div><div style="font-family:L;font-style:italic;font-weight:700;font-size:36px;line-height:46px;margin-top:4px">{val}</div></div>'
posts['2026-11-30-paycheck-insights']=page(f'''<div class="a" style="inset:0;background:linear-gradient(180deg,#1C3767,{NV} 60%)"></div>
<div class="a" style="left:290px;top:470px;width:500px;height:500px;border-radius:50%;background:radial-gradient(circle,rgba(226,184,92,.28),rgba(226,184,92,0) 70%)"></div>
{brand('#AFC0DD')}
<div class="a" style="left:60px;right:60px;top:120px;text-align:center;z-index:5;color:#fff">
 <div style="{pillsty};background:{GOLD};color:{NV}">ADHD PAYCHECK PLANNER</div>
 <div style="font-family:L;font-weight:700;font-size:94px;line-height:100px;letter-spacing:-.02em;margin-top:26px">Is this paycheck</div>
 <div style="font-family:L;font-style:italic;font-weight:600;font-size:100px;line-height:108px;color:{GOLD};letter-spacing:-.02em">on track?</div>
 <div style="font-size:28px;line-height:38px;font-weight:500;color:#D5DEEE;margin-top:12px">See how it’s going. Insights never changes your plan.</div>
</div>
{phone(P+'p-insights.png',385,520,310,z=5,frame='#0A1122')}
{chip(70,610,'SPENT SO FAR','vs. planned',-4)}
{chip(70,880,'BILLS','paid &amp; unpaid',3)}
{chip(760,640,'LOWEST POINT','before payday',4)}
<div class="a" style="left:740px;top:900px;width:280px;z-index:7;background:{GOLD};color:{NV};border-radius:22px;padding:18px 22px;transform:rotate(-3deg);box-shadow:0 22px 36px -18px rgba(0,0,0,.6)"><div style="font-size:18px;font-weight:700;letter-spacing:.14em">PLUS</div><div style="font-family:L;font-style:italic;font-weight:700;font-size:32px;line-height:40px">spend path &amp; cash flow</div></div>
{cta(GOLD,NV,'ADHD PAYCHECK PLANNER · SHOP NOW')}''')

if __name__=='__main__': print(render(posts))
