"""Tuesday 15 Dec — Instagram carousels, style v2 (1080x1350, 5 slides each)."""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib2 import *
W,H=1080,1350
sl={}

def top(ink,n,tot=5,acc=None):
    acc=acc or ink
    return (f'<div class="a" style="left:64px;top:54px;font-family:D;font-size:32px;color:{ink};z-index:9">Method <span style="color:{acc}">&amp;</span> Margin</div>'
            f'<div class="a" style="right:64px;top:58px;font-size:22px;font-weight:800;letter-spacing:.12em;color:{ink};z-index:9;border:3px solid {ink};border-radius:999px;padding:4px 16px">{n}/{tot}</div>')
def swipe(bg,fg,x=820,y=1040):
    return circle(x,y,190,bg,fg,'SWIPE','→','',rot=-8,bigfs=80)
def bar(ink,bg,label): return shopbar(1232,ink,bg,label,fs=28)
def bignum(n,col,x=56,y=130,fs=330):
    return f'<div class="a" style="left:{x}px;top:{y}px;font-weight:900;font-size:{fs}px;line-height:1;color:transparent;-webkit-text-stroke:6px {col};z-index:3">{n}</div>'
def title(t1,t2,ink,acc,y=470,fs=104):
    return f'<div class="a" style="left:64px;right:64px;top:{y}px;z-index:6;color:{ink}"><div style="font-family:D;font-size:{fs}px;line-height:1">{t1}</div>' + (f'<div style="font-family:D;font-size:{fs}px;line-height:1.02;color:{acc}">{t2}</div>' if t2 else '') + '</div>'
def note(t,y,ink,fs=54,rot=-2,x=64):
    return f'<div class="a" style="left:{x}px;right:64px;top:{y}px;font-family:H;font-weight:700;font-size:{fs}px;line-height:1.05;color:{ink};z-index:7;transform:rotate({rot}deg)">{t}</div>'

# ================= DEBT: buy now, pay later is still debt =================
TEAL='#8CCFC2'; SLD='#1A2438'; CR='#F4F1EA'; TD='#2F7D74'
tag=lambda x,y,r: f'<div class="a" style="left:{x}px;top:{y}px;transform:rotate({r}deg);background:#fff;border:3px dashed {SLD};border-radius:16px;padding:14px 22px;font-weight:900;font-size:44px;color:{SLD};z-index:5;box-shadow:0 16px 24px -14px rgba(0,0,0,.45)">$25<span style="font-size:24px;font-weight:700">/mo</span></div>'
sl['2026-12-15-ig-debt-bnpl-1']=page(f'''{top(SLD,1)}
{note('“it’s only $25 a month…”',150,SLD,fs=66,rot=-3)}
<div class="a" style="left:60px;right:60px;top:250px;z-index:6;color:{SLD}">
 <div style="font-weight:900;font-size:122px;line-height:1;letter-spacing:-.04em">Buy now,<br>pay later</div>
 <div style="display:inline-block;margin-top:14px;background:{SLD};color:#fff;font-weight:900;font-size:122px;line-height:1.05;letter-spacing:-.04em;padding:0 30px 14px;border-radius:20px;transform:rotate(-2deg)">is still debt.</div>
</div>
{tag(56,800,-8)}{tag(250,780,5)}{tag(440,810,-4)}{tag(130,930,7)}{tag(330,950,-6)}
<div class="a" style="left:626px;top:860px;z-index:6;color:{SLD};font-weight:900;font-size:64px;line-height:1">=</div>
<div class="a" style="left:690px;top:820px;z-index:6;background:{SLD};color:{TEAL};border-radius:20px;padding:12px 24px;font-weight:900;font-size:58px;line-height:1;transform:rotate(3deg)">$125<div style="font-size:24px;font-weight:700;color:#fff">a month</div></div>
{swipe(SLD,TEAL,820,1030)}
{bar(SLD,TEAL,'ADHD DEBT PAYOFF TRACKER')}''',W,H,TEAL)

line=lambda t: f'<div style="display:flex;align-items:center;gap:18px;border-bottom:2px solid #D9E4EE;padding:14px 0;font-family:H;font-weight:700;font-size:52px;color:{SLD}"><span style="width:34px;height:34px;border:4px solid {SLD};border-radius:6px;flex:none"></span>{t}</div>'
sl['2026-12-15-ig-debt-bnpl-2']=page(f'''{top(SLD,2)}{bignum('1',TD)}
{title('List every plan.','Even the small ones.',SLD,TD,y=470,fs=96)}
<div class="a" style="left:110px;right:110px;top:720px;z-index:5;background:#fff;border-radius:24px;padding:26px 44px 34px;transform:rotate(-1.5deg);box-shadow:0 40px 60px -30px rgba(0,0,0,.4)">
 <div style="font-size:18px;font-weight:800;letter-spacing:.18em;color:#7A8699;margin-bottom:4px">FOR EXAMPLE</div>
 {line('headphones — $25/mo')}{line('couch — $40/mo')}{line('gifts — $25/mo')}{line('phone — $35/mo')}
</div>
{bar(SLD,CR,'ADHD DEBT PAYOFF TRACKER')}''',W,H,CR)

row=lambda a,b: f'<div style="display:flex;justify-content:space-between;font-size:38px;font-weight:600;color:#3C4660;padding:5px 0"><span>{a}</span><b style="color:{SLD}">{b}</b></div>'
sl['2026-12-15-ig-debt-bnpl-3']=page(f'''{top(SLD,3)}{bignum('2',TD)}
{title('Add up','this month.',SLD,TD,y=470,fs=104)}
<div class="a" style="left:150px;right:150px;top:712px;z-index:5;background:#fff;border-radius:28px;padding:22px 50px;box-shadow:0 40px 60px -30px rgba(0,0,0,.4)">
 {row('headphones','$25')}{row('couch','$40')}{row('gifts','$25')}{row('phone','$35')}
 <div style="height:4px;background:{SLD};margin:12px 0 10px;border-radius:4px"></div>
 <div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:34px;font-weight:700;color:{SLD}">this month</span><span style="font-weight:900;font-size:74px;color:{TD}">$125</span></div>
</div>
{note('that’s a bill. treat it like one.',1162,SLD,fs=50,rot=-2,x=150)}
{bar(SLD,CR,'ADHD DEBT PAYOFF TRACKER')}''',W,H,CR)

sl['2026-12-15-ig-debt-bnpl-4']=page(f'''{top('#fff',4,acc=TEAL)}{bignum('3',TEAL)}
{title('Track them with','your other debts.','#fff',TEAL,y=460,fs=92)}
{polaroid(A+'debt/d-debts.png',420,680,420,586,859,713,799,rot=3)}
{pill_sticker(80,820,TEAL,SLD,SLD,'BNPL CARD','6 left',rot=-7,bigfs=60)}
{note('installments left,<br>right there.',1010,'#fff',fs=48,rot=-3,x=70)}
{bar(TEAL,SLD,'ADHD DEBT PAYOFF TRACKER')}''',W,H,SLD)

sl['2026-12-15-ig-debt-bnpl-5']=page(f'''{top(SLD,5)}
<div class="a" style="left:40px;right:40px;top:150px;text-align:center;z-index:6;color:{SLD}">
 <div style="font-weight:900;font-size:118px;line-height:1;letter-spacing:-.04em">Every debt.</div>
 <div style="display:inline-block;margin-top:10px;background:{SLD};color:#fff;font-weight:900;font-size:118px;line-height:1.05;letter-spacing:-.04em;padding:0 30px 12px;border-radius:20px;transform:rotate(-2deg)">One place.</div>
 <div style="font-size:30px;font-weight:700;margin-top:26px">ADHD Debt Payoff Tracker</div>
</div>
{browser(A+'debt/d-debts.png',90,540,900,560,130,2290,1100)}
{chips(['Pay once','Works offline','Free demo'],1060,SLD,TEAL,fs=26)}
<div class="a" style="left:0;right:0;top:1140px;text-align:center;font-family:H;font-weight:700;font-size:50px;color:{SLD};z-index:7">🛒 link in bio</div>
{bar(SLD,TEAL,'ADHD DEBT PAYOFF TRACKER')}''',W,H,TEAL)

# ================= PAYCHECK: a 5-minute money reset =================
GOLD='#E2B85C'; NV='#13264A'; PCR='#F6F1E6'; BRN='#B8862F'
sl['2026-12-15-ig-paycheck-reset-1']=page(f'''{top(NV,1)}
{note('money check-ins don’t need an hour.',150,NV,fs=60,rot=-3)}
<div class="a" style="left:60px;right:60px;top:250px;z-index:6;color:{NV}">
 <div style="font-weight:900;font-size:128px;line-height:1;letter-spacing:-.04em">A 5-minute</div>
 <div style="display:inline-block;margin-top:14px;background:{NV};color:#fff;font-weight:900;font-size:128px;line-height:1.05;letter-spacing:-.04em;padding:0 30px 14px;border-radius:20px;transform:rotate(-2deg)">money reset.</div>
</div>
<div class="a" style="left:120px;top:640px;width:430px;height:430px;border-radius:50%;border:26px solid {NV};z-index:5;display:flex;align-items:center;justify-content:center;background:#F1CF83">
 <div style="text-align:center;color:{NV}"><div style="font-weight:900;font-size:120px;line-height:1">5:00</div><div style="font-size:26px;font-weight:800;letter-spacing:.2em">ONCE A WEEK</div></div></div>
<div class="a" style="left:310px;top:604px;width:50px;height:46px;background:{NV};border-radius:8px;z-index:4"></div>
{swipe(NV,GOLD,780,860)}
{bar(NV,GOLD,'ADHD PAYCHECK PLANNER')}''',W,H,GOLD)

step=lambda n,t,d: f'<div style="display:flex;gap:28px;align-items:flex-start;background:#fff;border-radius:30px;padding:46px 40px;margin-bottom:34px;box-shadow:0 30px 50px -30px rgba(0,0,0,.35)"><span style="flex:none;width:110px;height:110px;border-radius:50%;background:{NV};color:{GOLD};font-weight:900;font-size:60px;display:flex;align-items:center;justify-content:center">{n}</span><div><div style="font-family:D;font-size:72px;line-height:1.05;color:{NV}">{t}</div><div style="font-size:34px;line-height:44px;font-weight:500;color:#4A5570;margin-top:8px">{d}</div></div></div>'
sl['2026-12-15-ig-paycheck-reset-2']=page(f'''{top(NV,2)}
{title('Start here:','',NV,BRN,y=170,fs=92)}
<div class="a" style="left:64px;right:64px;top:330px;z-index:5">{step('1','Recent spending','Anything missing? A rough total is fine.')}{step('2','Upcoming bills','What’s due before your next payday?')}</div>
{note('no receipts needed.',1010,BRN,fs=62,rot=-2,x=120)}{pill_sticker(640,960,GOLD,NV,NV,'5 STEPS','5 min',rot=6,bigfs=60)}
{bar(NV,PCR,'ADHD PAYCHECK PLANNER')}''',W,H,PCR)

sl['2026-12-15-ig-paycheck-reset-3']=page(f'''{top(NV,3)}
{title('Then:','',NV,BRN,y=170,fs=92)}
<div class="a" style="left:64px;right:64px;top:330px;z-index:5">{step('3','Safe to spend','What’s left for the days until payday.')}{step('4','Planned purchases','Anything coming up you’re saving for?')}</div>
{note('that’s most of it. really.',1010,BRN,fs=62,rot=-2,x=120)}{pill_sticker(700,960,GOLD,NV,NV,'ALMOST','done',rot=6,bigfs=60)}
{bar(NV,PCR,'ADHD PAYCHECK PLANNER')}''',W,H,PCR)

sl['2026-12-15-ig-paycheck-reset-4']=page(f'''{top('#fff',4,acc=GOLD)}{bignum('5',GOLD,fs=300)}
{title('Anything','to adjust?','#fff',GOLD,y=420,fs=100)}
{polaroid(A+'paycheck/s-reset.png',470,672,460,rot=3)}
{pill_sticker(70,720,GOLD,NV,NV,'TOO TIRED?','Skip it',rot=-7,bigfs=56)}
{note('every step<br>is skippable.',960,'#fff',fs=52,rot=-3,x=70)}
{bar(GOLD,NV,'ADHD PAYCHECK PLANNER')}''',W,H,NV)

sl['2026-12-15-ig-paycheck-reset-5']=page(f'''{top(NV,5)}
<div class="a" style="left:40px;right:40px;top:150px;text-align:center;z-index:6;color:{NV}">
 <div style="font-weight:900;font-size:118px;line-height:1;letter-spacing:-.04em">Pick a day.</div>
 <div style="display:inline-block;margin-top:10px;background:{NV};color:#fff;font-weight:900;font-size:118px;line-height:1.05;letter-spacing:-.04em;padding:0 30px 12px;border-radius:20px;transform:rotate(-2deg)">Set the timer.</div>
 <div style="font-size:30px;font-weight:700;margin-top:26px">ADHD Paycheck Planner · Weekly reset</div>
</div>
{browser(A+'paycheck/d-home.png',90,540,900,0,0,2880,1350)}
{chips(['Pay once','Works offline','Free demo'],1060,NV,GOLD,fs=26)}
<div class="a" style="left:0;right:0;top:1140px;text-align:center;font-family:H;font-weight:700;font-size:50px;color:{NV};z-index:7">🛒 link in bio</div>
{bar(NV,GOLD,'ADHD PAYCHECK PLANNER')}''',W,H,GOLD)

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({k:v for k,v in sl.items() if not only or any(o in k for o in only)},W,H))
