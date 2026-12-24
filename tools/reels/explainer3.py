"""Explainer reel v1 (owner's reference: '5 habits' animated explainer, no avatar).
python3 explainer.py [frames t1,t2,...]   -> out5/habits-video.mp4 or stills"""
import sys, os, json, subprocess
from playwright.sync_api import sync_playwright
FD = '/home/claude/methodnmargin-posts/tools/fonts/'; GF = '/usr/share/fonts/truetype/google-fonts/'
A = '/home/claude/methodnmargin-posts/assets/'
FPS = 30; DUR = 38.6
WARP = [(0, 0), (2.71, 2.37), (3.31, 2.8), (5.7, 4.89), (6.51, 5.53), (7.47, 6.16), (9.82, 8.21), (10.32, 8.44), (12.46, 10.29), (13.04, 10.84), (13.82, 11.4), (15.52, 12.84), (15.84, 13.03), (16.79, 13.9), (17.29, 14.23), (18.74, 15.62), (19.37, 16.24), (20.24, 16.87), (20.6, 17.23), (21.09, 17.55), (22.31, 18.68), (22.63, 18.86), (23.28, 19.49), (23.71, 19.76), (25.1, 20.89), (25.54, 21.29), (26.23, 21.93), (26.7, 22.21), (27.87, 23.15), (28.41, 23.76), (29.32, 24.37), (30.93, 25.64), (31.34, 25.96), (33.97, 28.31), (34.52, 28.86), (35.5, 29.54), (36.23, 30.3), (36.6, 30.54), (37.1, 31.02), (37.63, 31.35), (40.18, 33.48), (40.68, 33.91), (41.77, 34.88), (41.99, 35.06), (42.85, 35.88), (43.3, 36.23), (44.2, 36.99), (45.6, 38.6)]
def wp(t):
    for (a0,b0),(a1,b1) in zip(WARP, WARP[1:]):
        if t <= a1: return round(b0 + (b1-b0)*(t-a0)/(a1-a0), 3)
    return WARP[-1][1]
NAVY = '#12203A'; CREAM = '#F4F1EA'
SC = [  # name, t_in, t_out, accent
    ('hook', 0.0, 6.25, '#E2B85C'), ('h1', 6.25, 12.85, '#2F7A3E'), ('h2', 12.85, 19.15, '#E08A1E'), ('h3', 19.15, 28.15, '#D9644A'),
    ('h4', 28.15, 34.3, '#2F7D74'), ('h5', 34.3, 40.4, '#2456E0'), ('out', 40.4, 45.6, '#E2B85C')]

def W(txt, t, k=''):  # word token
    return f'<span class="w {k}" data-t="{t}">{txt}</span>'

def head(lines, color='#14181F'):
    return '<div class="hd" style="color:%s">' % color + ''.join('<div class="ln">' + ' '.join(l) + '</div>' for l in lines) + '</div>'

def top(n, chip, acc):
    segs = ''.join(f'<div class="seg"><i data-a="{s[1]},{s[2]}" style="background:{acc}"></i></div>' for s in SC[1:6])
    return f'<div class="prog">{segs}</div><div class="lab">// habit {n} of 5</div><div class="chip" style="color:{acc};border-color:{acc}">{chip}</div>'

def note(txt, t, color='#14181F', y=1500):
    return f'<div class="note ap" data-in="{t}" data-k="up" style="top:{y}px;color:{color}">{txt}</div>'

SCENES = {}
# ---------------- HOOK (navy) ----------------
pills = ['Bills first', 'One number', '48 hours', 'Debt date', 'Shrink it']
cols = ['#5FB36D', '#F0A93B', '#E97A5F', '#4FB3A5', '#6E8FF0']
pr = ''.join(f'<div class="hp ap" data-in="{4.0+i*.2}" data-k="pop"><b style="background:{cols[i]}">{i+1}</b>{p}</div>' for i, p in enumerate(pills))
SCENES['hook'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#1D3157,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9D3E6">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:440px;text-align:center;left:40px;right:40px">
 <div class="ln">{W('Nobody',.1)} {W('teaches',.6)}</div><div class="ln">{W('ADHD',1.1,'i gold')} {W('brains',1.65)}</div><div class="ln">{W('money.',2.15,'i coral')}</div></div>
<div class="ap sub1" data-in="3.3" data-k="up">5 habits that actually stick:</div>
<div class="hpw">{pr}</div>'''
# ---------------- H1 bills first ----------------
SCENES['h1'] = f'''<div class="bg" style="background:{CREAM}"></div><div class="dots"></div>{top(1,'BILLS FIRST','#2F7A3E')}
{head([[W('Set',7.45),W('bills',7.8),W('aside',8.2)],[W('before',8.7,'i g1'),W('you',9.1),W('spend.',9.35)]])}
<div class="card ap" data-in="9.5" data-k="card" style="top:820px;height:600px">
 <div class="cl">PAYDAY · MONEY IN</div><div class="big">$4,200</div>
 <div class="barbox"><div class="sg" id="s1a" style="background:#2F7A3E"></div><div class="sg" id="s1b" style="background:#8CC79A"></div><div class="sg dash" id="s1c"></div></div>
 <div class="legs"><div class="lg ap" data-in="10.1" data-k="up"><i style="background:#2F7A3E"></i><b>$1,781.99</b><span>set aside first</span></div>
  <div class="lg ap" data-in="10.65" data-k="up"><i style="background:#8CC79A"></i><b>$1,010</b><span>envelopes</span></div>
  <div class="lg ap" data-in="11.15" data-k="up"><i class="dash"></i><b>$1,408.01</b><span>no job yet</span></div></div>
 <div class="src">ADHD Budget Planner · sample data</div></div>
{note('the day you get paid. not after.',10.35,'#2F7A3E',1500)}'''
# ---------------- H2 one number ----------------
cats = ['Groceries', 'Eating out', 'Getting around', 'Fun money', 'Bills', 'Subscriptions', 'Sinking funds', 'Gifts']
cpos = [(90, 860), (520, 830), (150, 1000), (610, 980), (90, 1140), (470, 1150), (230, 1290), (650, 1300)]
cc = ''.join(f'<div class="cat" id="cat{i}" data-x="{x}" data-y="{y}" data-t="{14.2+i*.11}">{c}</div>' for i, (c, (x, y)) in enumerate(zip(cats, cpos)))
SCENES['h2'] = f'''<div class="bg" style="background:#FBF3E4"></div><div class="dots"></div>{top(2,'ONE NUMBER','#E08A1E')}
{head([[W('Skip',13.85),W('20',14.2),W('categories.',14.5)],[W('Get',15.85),W('one number.',16.15,'i o1')]])}
{cc}
<div class="card ap" data-in="16.85" data-k="card" style="top:860px;height:520px;text-align:center">
 <div class="cl" style="text-align:center">SAFE TO SPEND TODAY</div><div class="huge" id="cnt2">$0.00</div>
 <div class="ap subc" data-in="18.0" data-k="up">daily amount $36.88 · $8.40 spent so far</div>
 <div class="src">ADHD Budget Planner · sample data</div></div>
'''
# ---------------- H3 48 hours ----------------
SCENES['h3'] = f'''<div class="bg" style="background:#FBEDE8"></div><div class="dots"></div>{top(3,'48-HOUR RULE','#D9644A')}
{head([[W('Want',20.25),W('it?',20.45)],[W('Wait',21.1),W('48 hours.',21.45,'i c1')]])}
<div class="card ap" data-in="21.9" data-k="card" style="top:780px;height:360px">
 <div class="cl">COOL-OFF LIST</div><div class="item"><span>Wireless headphones</span><b>$160</b></div>
 <div class="ring"><svg width="200" height="200" viewBox="0 0 200 200"><circle cx="100" cy="100" r="84" fill="none" stroke="#F1D6CE" stroke-width="18"/><circle id="arc3" cx="100" cy="100" r="84" fill="none" stroke="#D9644A" stroke-width="18" stroke-linecap="round" stroke-dasharray="528" stroke-dashoffset="0" transform="rotate(-90 100 100)"/></svg><div id="hrs3">48h</div></div>
 <div class="src">ADHD Budget Planner · sample data</div></div>
<div class="opt ap" data-in="22.65" data-k="pop" style="top:1200px;left:70px;background:#fff"><small>STILL WANT IT?</small>Buy it. No guilt.</div>
<div class="opt ap" data-in="25.55" data-k="pop" style="top:1200px;left:560px;background:#D9644A;color:#fff"><small style="color:#FFE3DA">FORGOT ABOUT IT?</small>$160 stays put.</div>
'''
# ---------------- H4 debt date ----------------
SCENES['h4'] = f'''<div class="bg" style="background:#E7F2EF"></div><div class="dots"></div>{top(4,'DEBT DATE','#2F7D74')}
{head([[W('Give',29.35),W('your',29.6),W('debt',29.8)],[W('an end date.',30.15,'i t1')]])}
<div class="card ap" data-in="30.6" data-k="card" style="top:820px;height:600px">
 <div class="cl">SAME DEBTS, TWO PLANS</div>
 <div class="rl">Minimums only</div><div class="track"><div class="rb" id="rb1" style="background:#D9644A"></div><span class="rd" id="rd1">Oct 2039</span></div>
 <div class="rl" style="margin-top:34px">Snowball plan</div><div class="track"><div class="rb" id="rb2" style="background:#2F7D74"></div><span class="rd" id="rd2">Dec 2028</span></div>
 <div class="axis"><span>2026</span><span>2030</span><span>2035</span><span>2040</span></div>
 <div class="src">ADHD Debt Payoff Tracker · sample data</div></div>
{note('same debts. almost 11 years sooner.',32.2,'#2F7D74',1500)}'''
# ---------------- H5 shrink it ----------------
days = ''.join(f'<div class="dw"><div class="dot" id="d{i}"></div><span>{d}</span></div>' for i, d in enumerate('MTWTFSS'))
SCENES['h5'] = f'''<div class="bg" style="background:#EBF0FC"></div><div class="dots"></div>{top(5,'SHRINK IT','#2456E0')}
{head([[W('Goal',35.5),W('too',35.75),W('big?',35.95)],[W('Shrink it.',36.6,'i b1')]])}
<div class="card ap" data-in="36.85" data-k="card" style="top:820px;height:560px">
 <div class="cl">HABIT · <span id="dw5">5 DAYS A WEEK</span></div><div class="big" style="font-size:64px">Eat fruit with lunch</div>
 <div class="days">{days}</div>
 <div class="ap mini" data-in="37.75" data-k="pop"><b>2-minute version</b> one piece of fruit</div>
 <div class="src">ADHD Goal Planner 2027 · sample data</div></div>
<div class="quote ap" data-in="38.0" data-k="up">“Small and steady beats big and stopped.”</div>'''
# ---------------- OUTRO (navy) ----------------
th = [(A + 'budget/b1-today.png', 'ADHD Budget Planner', -6), (A + 'debt/d-home.png', 'ADHD Debt Payoff Tracker', 0), (A + 'goal/g1-detail.png', 'ADHD Goal Planner 2027', 6)]
ths = ''.join(f'<div class="th ap" data-in="{42.4+i*.2}" data-k="pop" style="left:{40+i*340}px;transform-origin:50% 100%"><div class="tw" style="transform:rotate({r}deg)"><img src="file://{p}"><span>{l}</span></div></div>' for i, (p, l, r) in enumerate(th))
SCENES['out'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#1D3157,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9D3E6">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:360px;text-align:center;left:40px;right:40px"><div class="ln">{W('Small',40.7)} {W('systems.',41.1)}</div><div class="ln">{W('Not willpower.',42.0,'i gold')}</div></div>
{ths}
<div class="ochips ap" data-in="43.0" data-k="up"><span>Pay once</span><span>No subscription</span><span>Works offline</span></div>
<div class="obar ap" data-in="43.3" data-k="pop"><div><small>LINK IN BIO · SHOP ON ETSY</small><b>etsy.com/shop/MethodNMargins</b></div></div>'''

CSS = f'''@font-face{{font-family:D;src:url(file://{FD}DMSerifDisplay-Regular.ttf)}}@font-face{{font-family:D;font-style:italic;src:url(file://{FD}DMSerifDisplay-Italic.ttf)}}
@font-face{{font-family:H;src:url(file://{FD}Caveat.ttf);font-weight:400 700}}
@font-face{{font-family:P;src:url(file://{GF}Poppins-Medium.ttf);font-weight:500}}@font-face{{font-family:P;src:url(file://{FD}Poppins-SemiBold.ttf);font-weight:600}}
@font-face{{font-family:P;src:url(file://{GF}Poppins-Bold.ttf);font-weight:700}}@font-face{{font-family:P;src:url(file://{FD}Poppins-ExtraBold.ttf);font-weight:800}}@font-face{{font-family:P;src:url(file://{FD}Poppins-Black.ttf);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:P;background:{NAVY}}}
.scene{{position:absolute;inset:0;overflow:hidden}}.bg,.dots{{position:absolute;inset:0}}
.dots{{background-image:radial-gradient(rgba(20,24,31,.16) 2px,transparent 2.4px);background-size:34px 34px;opacity:.55}}
.brand{{position:absolute;left:0;right:0;top:120px;text-align:center;font-family:D;font-size:40px}}
.prog{{position:absolute;left:70px;right:70px;top:96px;display:flex;gap:10px}}.seg{{flex:1;height:9px;border-radius:9px;background:rgba(20,24,31,.12);overflow:hidden}}.seg i{{display:block;height:100%;width:0}}
.lab{{position:absolute;left:72px;top:138px;font-family:'DejaVu Sans Mono';font-size:26px;color:#6A6F78}}
.chip{{position:absolute;right:70px;top:128px;border:3px solid;border-radius:999px;padding:6px 20px;font-size:22px;font-weight:800;letter-spacing:.12em;background:rgba(255,255,255,.7)}}
.hd{{position:absolute;left:70px;right:60px;top:300px}}.ln{{font-weight:900;font-size:108px;line-height:1.08;letter-spacing:-.035em}}
.w{{display:inline-block;opacity:0;transform-origin:50% 80%}}.w.i{{font-family:D;font-style:italic;font-weight:400;letter-spacing:-.01em;font-size:1.08em}}
.gold{{color:#E2B85C}}.coral{{color:#F08B6F}}.g1{{color:#2F7A3E}}.o1{{color:#E08A1E}}.c1{{color:#D9644A}}.t1{{color:#2F7D74}}.b1{{color:#2456E0}}
.ap{{opacity:0}}
.sub1{{position:absolute;left:0;right:0;top:830px;text-align:center;color:#C9D3E6;font-size:40px;font-weight:600}}
.hpw{{position:absolute;left:60px;right:60px;top:940px;display:flex;flex-direction:column;align-items:center;gap:26px}}
.hp{{display:flex;align-items:center;gap:22px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.16);color:#fff;font-size:52px;font-weight:700;padding:18px 44px 18px 20px;border-radius:999px;min-width:640px}}
.hp b{{width:80px;height:80px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:{NAVY};font-weight:900;font-size:38px}}
.card{{position:absolute;left:70px;right:70px;background:#fff;border-radius:40px;padding:44px 50px;box-shadow:0 50px 90px -40px rgba(20,24,31,.45),0 0 0 2px rgba(20,24,31,.05)}}
.cl{{font-size:24px;font-weight:800;letter-spacing:.16em;color:#7A808A}}.big{{font-weight:900;font-size:104px;letter-spacing:-.03em;color:#14181F;margin-top:6px}}
.huge{{font-weight:900;font-size:200px;letter-spacing:-.04em;color:#14181F;line-height:1.1;margin-top:10px}}.subc{{font-size:30px;font-weight:600;color:#6A6F78}}
.src{{position:absolute;right:40px;bottom:26px;font-size:20px;font-weight:600;color:#A0A5AD}}
.barbox{{display:flex;height:84px;border-radius:20px;overflow:hidden;background:#F1EEE7;margin-top:26px}}.sg{{height:100%;width:0}}.sg.dash,.lg i.dash{{background:repeating-linear-gradient(45deg,#E4DFD4 0 12px,#F4F1EA 12px 24px)}}
.legs{{display:flex;justify-content:space-between;margin-top:30px}}.lg{{display:flex;flex-direction:column;gap:4px}}.lg i{{display:block;width:40px;height:14px;border-radius:7px}}.lg b{{font-size:44px;font-weight:900;color:#14181F}}.lg span{{font-size:26px;font-weight:600;color:#6A6F78}}
.note{{position:absolute;left:70px;right:70px;text-align:center;font-family:H;font-weight:700;font-size:72px;transform:rotate(-2deg)}}
.cat{{position:absolute;background:#fff;border:3px solid #EDD9B9;border-radius:999px;padding:14px 30px;font-size:36px;font-weight:700;color:#5B4A2E;opacity:0;box-shadow:0 16px 30px -18px rgba(0,0,0,.4)}}
.item{{display:flex;justify-content:space-between;align-items:baseline;margin-top:20px;font-size:50px;font-weight:800;color:#14181F;padding-right:220px}}.item b{{font-weight:900;color:#D9644A}}
.ring{{position:absolute;right:46px;top:60px;width:200px;height:200px}}.ring div{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:52px;color:#14181F}}
.opt{{position:absolute;width:450px;border-radius:32px;padding:30px 34px;font-size:46px;font-weight:900;line-height:1.1;color:#14181F;box-shadow:0 34px 60px -30px rgba(0,0,0,.45)}}.opt small{{display:block;font-size:22px;font-weight:800;letter-spacing:.14em;color:#B24A31;margin-bottom:8px}}
.rl{{font-size:34px;font-weight:800;color:#14181F;margin-top:30px}}.track{{position:relative;height:70px;margin-top:12px;background:#EEF3F2;border-radius:16px}}.rb{{height:100%;width:0;border-radius:16px}}
.rd{{position:absolute;top:50%;transform:translate(14px,-50%);font-size:40px;font-weight:900;color:#14181F;opacity:0;white-space:nowrap}}
.axis{{display:flex;justify-content:space-between;margin-top:26px;font-family:'DejaVu Sans Mono';font-size:24px;color:#9AA0A8}}
.days{{display:flex;justify-content:space-between;margin-top:40px}}.dw{{display:flex;flex-direction:column;align-items:center;gap:10px;font-size:26px;font-weight:700;color:#7A808A}}
.dot{{width:92px;height:92px;border-radius:26px;background:#E6EBF7}}.mini{{display:inline-block;margin-top:40px;background:#EBF0FC;border-radius:999px;padding:14px 30px;font-size:34px;color:#2456E0;font-weight:600}}.mini b{{font-weight:900;margin-right:10px}}
.quote{{position:absolute;left:70px;right:70px;top:1460px;text-align:center;font-family:D;font-style:italic;font-size:70px;line-height:1.1;color:#14181F}}
.th{{position:absolute;top:700px;width:320px}}.tw{{background:#fff;border-radius:22px;padding:12px;box-shadow:0 40px 70px -30px rgba(0,0,0,.7)}}.tw img{{width:100%;height:190px;object-fit:cover;object-position:top left;border-radius:12px;display:block;height:230px}}.tw span{{display:block;font-size:22px;font-weight:800;color:#14181F;text-align:center;padding:12px 0 4px}}
.ochips{{position:absolute;left:0;right:0;top:1160px;display:flex;justify-content:center;gap:16px}}.ochips span{{background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.25);color:#fff;font-size:32px;font-weight:700;padding:10px 26px;border-radius:999px}}
.obar{{position:absolute;left:90px;right:90px;top:1300px;background:#E2B85C;color:{NAVY};border-radius:36px;padding:30px;text-align:center}}.obar small{{display:block;font-size:24px;font-weight:800;letter-spacing:.18em}}.obar b{{font-size:50px;font-weight:900;letter-spacing:-.01em}}
'''
JS = '''
const WARP=[[0, 0], [2.71, 2.37], [3.31, 2.8], [5.7, 4.89], [6.51, 5.53], [7.47, 6.16], [9.82, 8.21], [10.32, 8.44], [12.46, 10.29], [13.04, 10.84], [13.82, 11.4], [15.52, 12.84], [15.84, 13.03], [16.79, 13.9], [17.29, 14.23], [18.74, 15.62], [19.37, 16.24], [20.24, 16.87], [20.6, 17.23], [21.09, 17.55], [22.31, 18.68], [22.63, 18.86], [23.28, 19.49], [23.71, 19.76], [25.1, 20.89], [25.54, 21.29], [26.23, 21.93], [26.7, 22.21], [27.87, 23.15], [28.41, 23.76], [29.32, 24.37], [30.93, 25.64], [31.34, 25.96], [33.97, 28.31], [34.52, 28.86], [35.5, 29.54], [36.23, 30.3], [36.6, 30.54], [37.1, 31.02], [37.63, 31.35], [40.18, 33.48], [40.68, 33.91], [41.77, 34.88], [41.99, 35.06], [42.85, 35.88], [43.3, 36.23], [44.2, 36.99], [45.6, 38.6]]; const wp=t=>{for(let i=1;i<WARP.length;i++){const [a0,b0]=WARP[i-1],[a1,b1]=WARP[i]; if(t<=a1) return b0+(b1-b0)*(t-a0)/(a1-a0);} return WARP[WARP.length-1][1];};
for(const e of document.querySelectorAll('[data-in],[data-out],[data-t]')){for(const k of ['in','out','t']) if(e.dataset[k]!==undefined) e.dataset[k]=wp(+e.dataset[k]);}
for(const e of document.querySelectorAll('[data-a]')){e.dataset.a=e.dataset.a.split(',').map(v=>wp(+v)).join(',');}
const cl=x=>Math.max(0,Math.min(1,x)), eo=x=>1-Math.pow(1-cl(x),3), eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const back=x=>{x=cl(x);const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const money=v=>'$'+v.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});
function setT(t){
 for(const s of $$('.scene')){const a=+s.dataset.in,b=+s.dataset.out; const vis=t>=a-.01&&t<b+.45; s.style.display=vis?'block':'none'; if(!vis)continue;
   const qi=eo((t-a)/.45), qo=eio((t-b)/.45); s.style.zIndex=t<b?2:1;
   s.style.transform=(a>0?`translateY(${(1-qi)*120}px)`:'')+` translateY(${-qo*160}px) scale(${1-qo*.04})`; s.style.opacity=(a>0?cl((t-a)/.3):1)*(1-qo);}
 for(const w of $$('.w')){const a=+w.dataset.t,q=back((t-a)/.38); w.style.opacity=cl((t-a)/.12); w.style.transform=`translateY(${(1-q)*50}px) scale(${.7+.3*q})`; w.style.filter=`blur(${(1-cl((t-a)/.2))*8}px)`;}
 for(const e of $$('.ap')){const a=+e.dataset.in,k=e.dataset.k; const o=cl((t-a)/.18);
   if(k==='pop'){const q=back((t-a)/.45); e.style.transform=`scale(${.6+.4*q})`;}
   else if(k==='card'){const q=back((t-a)/.55); e.style.transform=`translateY(${(1-q)*140}px) rotate(${(1-cl(q))*-3}deg)`;}
   else {const q=eo((t-a)/.4); e.style.transform=(e.classList.contains('note')?'rotate(-2deg) ':'')+`translateY(${(1-q)*40}px)`;}
   e.style.opacity=o;}
 for(const i of $$('.seg i')){const [a,b]=i.dataset.a.split(',').map(Number); i.style.width=(cl((t-a)/(b-a))*100)+'%';}
 // H1 payday bar
 const W1=[1781.99,1010,1408.01], T1=[9.9,10.45,10.95].map(wp); ['s1a','s1b','s1c'].forEach((id,i)=>{$('#'+id).style.width=(eio((t-T1[i])/.7)*W1[i]/4200*100)+'%';});
 // H2 categories collapse + counter
 for(const c of $$('.cat')){const a=+c.dataset.t,x=+c.dataset.x,y=+c.dataset.y; const q=back((t-a)/.4), g=eio((t-wp(16.25))/.55);
   c.style.opacity=cl((t-a)/.12)*(1-cl((t-wp(16.7))/.15)); c.style.left=(x+(380-x)*g)+'px'; c.style.top=(y+(1080-y)*g)+'px'; c.style.transform=`scale(${(.6+.4*q)*(1-.6*g)}) rotate(${(1-g)*((x%7)-3)}deg)`;}
 const p2=cl((t-wp(17.3))/.9); $('#cnt2').textContent=money(28.48*(1-Math.pow(1-p2,2.4)));
 // H3 timer ring
 const p3=eio((t-wp(22.3))/2.0); $('#arc3').setAttribute('stroke-dashoffset',528*p3); $('#hrs3').textContent=Math.round(48*(1-p3))+'h';
 // H4 race
 const r1=eio((t-wp(31.0))/1.3), r2=eio((t-wp(32.4))/.8); $('#rb1').style.width=(r1*72)+'%'; $('#rb2').style.width=(r2*17)+'%';
 $('#rd1').style.left=(r1*72)+'%'; $('#rd1').style.opacity=cl((t-wp(32.2))/.2); $('#rd2').style.left=(r2*17)+'%'; $('#rd2').style.opacity=cl((t-wp(33.1))/.2);
 // H5 days 5 -> 3
 const on5=[1,1,1,1,1,0,0], on3=[1,0,1,0,1,0,0]; const s5=t>=wp(37.2);
 for(let i=0;i<7;i++){const d=$('#d'+i); const v=s5?on3[i]:on5[i]; const ch=on5[i]!==on3[i]; const q=ch?back((t-wp(37.2)-i*.05)/.4):1;
   d.style.background=v?'#2456E0':'#E6EBF7'; d.style.transform=`scale(${ch&&t>=wp(37.2)?(.7+.3*q):1})`;}
 $('#dw5').textContent=s5?'3 DAYS A WEEK':'5 DAYS A WEEK';
}
setT(0);'''

def build():
    sc = ''.join(f'<div class="scene" data-in="{a}" data-out="{b}">{SCENES[n]}</div>' for n, a, b, _ in SC)
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{sc}<script>{JS}</script></body></html>'

SFX = [  # key, t, gain(dB rel. own peak) -- v2: under voiceover, very light
    ['airy', 0.05, -8], ['bubble', 4.0, -10], ['bubble', 4.2, -11], ['bubble', 4.4, -11], ['bubble', 4.6, -11], ['bubble', 4.8, -10],
    ['swoosh', 6.1, -7], ['slide', 9.5, -6], ['pop', 9.9, -9], ['pop', 10.45, -9], ['pop', 10.95, -9],
    ['swoosh', 12.7, -7], ['bubble', 14.2, -12], ['bubble', 14.53, -12], ['bubble', 14.86, -12], ['airy', 16.25, -8], ['slide', 16.85, -6], ['counter', 17.3, -8],
    ['swoosh', 19.0, -7], ['slide', 21.9, -6], ['tick', 22.3, -9], ['pop', 22.65, -8], ['kaching', 25.55, -8],
    ['swoosh', 28.0, -7], ['slide', 30.6, -6], ['airy', 31.0, -10], ['chime', 33.1, -8],
    ['swoosh', 34.15, -7], ['slide', 36.85, -6], ['click', 37.2, 0], ['pop', 37.75, -8],
    ['swoosh', 40.25, -7], ['bubble', 42.4, -10], ['bubble', 42.6, -10], ['bubble', 42.8, -10], ['confirm', 43.3, -7],
    ['music', 0, -21]]

def render(frames=None):
    os.makedirs('out5', exist_ok=True); path = os.path.abspath('out5/habits.html'); open(path, 'w').write(build())
    json.dump([[k, wp(t), g] for k, t, g in SFX], open('out5/habits-sfx.json', 'w'))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.goto('file://' + path); pg.wait_for_timeout(2000)
        if frames:
            for t in frames: pg.evaluate(f'setT({t})'); pg.screenshot(path=f'out5/habits-f{t}.jpg', type='jpeg', quality=88)
            b.close(); return
        tmp = 'out5/habits-video.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
        for i in range(round(DUR * FPS)): pg.evaluate(f'setT({i / FPS})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); rc = ff.wait(); b.close()
        if rc == 0: os.replace(tmp, 'out5/habits-video.mp4')
        print('video rc', rc)

if __name__ == '__main__':
    render([float(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None)
