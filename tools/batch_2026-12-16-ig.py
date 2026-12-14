"""Wednesday 16 Dec — Instagram carousels, style v2 (1080x1350, 5 slides each)."""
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


# ================= BUDGET: yearly bills -> sinking funds =================
SAGE='#D3DDC6'; GR='#1E3A14'; RUST='#B8682F'; CRM='#F4F1EA'; LBL='ADHD BUDGET PLANNER'
stk=lambda x,y,r,t,b: f'<div class="a" style="left:{x}px;top:{y}px;transform:rotate({r}deg);background:#fff;border:3px dashed {GR};border-radius:16px;padding:12px 22px;z-index:5;box-shadow:0 16px 24px -14px rgba(0,0,0,.45);color:{GR}"><div style="font-size:20px;font-weight:800;letter-spacing:.12em;opacity:.7">{t}</div><div style="font-weight:900;font-size:44px;line-height:1.05">{b}</div></div>'
sl['2026-12-16-ig-budget-sinking-1']=page(f"""{top(GR,1,acc=RUST)}
{note('“wait, car insurance is due NOW?”',150,GR,fs=60,rot=-3)}
<div class="a" style="left:60px;right:60px;top:250px;z-index:6;color:{GR}">
 <div style="font-weight:900;font-size:124px;line-height:1;letter-spacing:-.04em">Yearly bills</div>
 <div style="display:inline-block;margin-top:14px;background:{GR};color:#fff;font-weight:900;font-size:110px;line-height:1.05;letter-spacing:-.04em;padding:0 30px 14px;border-radius:20px;transform:rotate(-2deg)">aren’t surprises.</div>
</div>
{stk(64,640,-6,'EVERY JULY','Car insurance')}{stk(470,700,5,'EVERY JANUARY','Holiday gifts')}{stk(120,850,4,'ONCE A YEAR','Renewals')}
{note('they just feel like it.',1010,GR,fs=58,rot=-2)}
{swipe(GR,SAGE,820,1010)}
{bar(GR,SAGE,LBL)}""",W,H,SAGE)

line=lambda t,v: f'<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #E4E1D6;padding:14px 0;font-family:H;font-weight:700;font-size:52px;color:{GR}"><span>{t}</span><b style="font-family:P;font-size:40px">{v}</b></div>'
sl['2026-12-16-ig-budget-sinking-2']=page(f"""{top(GR,2,acc=RUST)}{bignum('1',RUST)}
{title('List the costs','that come once a year.',GR,RUST,y=470,fs=90)}
<div class="a" style="left:110px;right:110px;top:720px;z-index:5;background:#fff;border-radius:24px;padding:26px 44px 34px;transform:rotate(-1.5deg);box-shadow:0 40px 60px -30px rgba(0,0,0,.4)">
 <div style="font-size:18px;font-weight:800;letter-spacing:.18em;color:#7A8270;margin-bottom:4px">FOR EXAMPLE</div>
 {line('car insurance','$900')}{line('holiday gifts','$300')}{line('your own…','$ ?')}
</div>
{bar(GR,CRM,LBL)}""",W,H,CRM)

row=lambda a,b,c=GR: f'<div style="display:flex;justify-content:space-between;font-size:40px;font-weight:600;color:#4A5244;padding:6px 0"><span>{a}</span><b style="color:{c}">{b}</b></div>'
sl['2026-12-16-ig-budget-sinking-3']=page(f"""{top(GR,3,acc=RUST)}{bignum('2',RUST)}
{title('Split what’s left','by the months left.',GR,RUST,y=470,fs=90)}
<div class="a" style="left:150px;right:150px;top:712px;z-index:5;background:#fff;border-radius:28px;padding:24px 50px;box-shadow:0 40px 60px -30px rgba(0,0,0,.4)">
 {row('car insurance','$900')}{row('already saved','− $323')}{row('months to go','÷ 8')}
 <div style="height:4px;background:{GR};margin:12px 0 10px;border-radius:4px"></div>
 <div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:34px;font-weight:700;color:{GR}">each month</span><span style="font-weight:900;font-size:76px;color:{RUST}">≈ $73</span></div>
</div>
{note('small bites. no july panic.',1150,GR,fs=54,rot=-2,x=150)}
{bar(GR,CRM,LBL)}""",W,H,CRM)

sl['2026-12-16-ig-budget-sinking-4']=page(f"""{top('#fff',4,acc=SAGE)}{bignum('3',SAGE)}
{title('Set it aside.','Pay it when it’s due.','#fff',SAGE,y=420,fs=92)}
{polaroid(A+'budget/e-fund1.png',178,660,680,rot=-2)}
{note('the money’s already waiting.',1138,'#fff',fs=50,rot=-2,x=170)}
{bar('#fff',GR,LBL)}""",W,H,GR)

sl['2026-12-16-ig-budget-sinking-5']=page(f"""{top(GR,5,acc=RUST)}
{title('Every yearly bill,','one place.',GR,RUST,y=150,fs=100)}
{browser(A+'budget/d-funds.png',70,450,940,430,0,1720,700)}
{chips(['Sinking funds','Bills calendar','Subscriptions'],1000,GR,SAGE,fs=28)}
<div class="a" style="left:0;right:0;top:1090px;text-align:center;font-family:H;font-weight:700;font-size:58px;color:{GR};z-index:6;transform:rotate(-2deg)">🛒 link in bio</div>
{bar(GR,SAGE,LBL)}""",W,H,SAGE)

if __name__=='__main__':
    only=sys.argv[1:]
    print(render({k:v for k,v in sl.items() if not only or any(o in k for o in only)},W,H))
