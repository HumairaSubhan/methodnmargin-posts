"""Explainer reel: Snowball vs Avalanche (ADHD Debt Payoff Tracker sample data).
Numbers from the app's own simulate() (work/dsim.py) and its Strategy race screen (assets/debt/e-race.png).
python3 snowball.py [t1,t2,...]  -> out6/snow-video.mp4 or stills"""
import sys, os, json, subprocess
from playwright.sync_api import sync_playwright
import explainer2 as E   # shared fonts/CSS/word animation

FPS = 30; DUR = 38.4
A = '/home/claude/methodnmargin-posts/assets/'
NAVY = '#12203A'; BROWN = '#B08A4E'; TEAL = '#557373'
SC = [('hook', 0.0, 4.15), ('s1', 4.15, 7.75), ('s2', 7.75, 11.55), ('s3', 11.55, 16.15),
      ('s4', 16.15, 23.45), ('s5', 23.45, 28.45), ('s6', 28.45, 32.0), ('out', 32.0, DUR)]
W = E.W

def head(lines, color='#14181F'):
    return E.head(lines, color)

def top(n, lab, chip, acc):
    segs = ''.join(f'<div class="seg"><i data-a="{a},{b}" style="background:{acc}"></i></div>' for _, a, b in SC[1:7])
    return f'<div class="prog">{segs}</div><div class="lab">// {lab}</div><div class="chip" style="color:{acc};border-color:{acc}">{chip}</div>'

# sample debts: id, name, balance, apr
D = [('d0', 'Travel card', 3184.22, 24.49), ('d1', 'Store card', 1262.50, 28.99), ('d2', 'Car loan', 12184.90, 6.90),
     ('d3', 'Student loan', 22338.40, 5.05), ('d4', 'Personal loan', 3876.15, 11.90), ('d5', 'Dental bill', 650, 0),
     ('d6', 'Laptop', 600, 0), ('d7', 'Balance transfer', 2900, 22.99)]
SNOW = ['d6', 'd5', 'd1', 'd7', 'd0', 'd4', 'd2', 'd3']          # app's snowball cleared order
AVA = ['d1', 'd0', 'd7', 'd4', 'd2', 'd3', 'd5', 'd6']           # highest APR first (0% last)
money = lambda v: f'${v:,.2f}'.rstrip('0').rstrip('.') if v % 1 else f'${v:,.0f}'

def rows(kind):
    out = ''
    for i, (k, n, bal, apr) in enumerate(D):
        if kind == 'bal':
            w = (bal / 22338.4) ** .5 * 100; val = f'${bal:,.2f}'.replace('.00', ''); col = BROWN
        else:
            w = max(apr / 28.99 * 100, 2); val = f'{apr:g}%'; col = TEAL
        out += (f'<div class="row" id="{kind}{k}" data-k="{k}"><div class="rn">{n}</div><div class="rv">{val}</div>'
                f'<div class="rbar"><i style="width:{w:.1f}%;background:{col}"></i></div><span class="tg" style="background:{col}">1ST TARGET</span></div>')
    return out

S = {}
# ---------- HOOK ----------
chips = ''.join(f'<div class="dc ap" data-in="{2.35+i*.13:.2f}" data-k="pop"><b>{n}</b><span>${bal:,.0f}</span></div>' for i, (k, n, bal, apr) in enumerate(D))
S['hook'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#1D3157,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9D3E6">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:400px;text-align:center;left:40px;right:40px">
 <div class="ln">{W('Snowball',.1,'i gold')}</div><div class="ln">{W('or',.85)} {W('avalanche?',1.0,'i coral')}</div></div>
<div class="ap sub1" data-in="2.1" data-k="up" style="top:700px">Same 8 debts. Two plans.</div>
<div class="dcw">{chips}</div>
<div class="ap smp" data-in="3.0" data-k="up">ADHD Debt Payoff Tracker · sample data</div>'''
# ---------- S1 snowball ----------
S['s1'] = f'''<div class="bg" style="background:#F6EFE3"></div><div class="dots"></div>{top(1,'method 1 of 2','SNOWBALL',BROWN)}
{head([[W('Smallest',4.4),W('balance',4.9)],[W('first.',5.5,'i br')]])}
<div class="card ap" data-in="4.6" data-k="card" style="top:640px;height:900px"><div class="cl">SAME 8 DEBTS · BY BALANCE</div><div class="rows">{rows('bal')}</div>
<div class="src">ADHD Debt Payoff Tracker · sample data</div></div>
<div class="note ap" data-in="6.85" data-k="up" style="top:1600px;color:{BROWN}">quick wins.</div>'''
# ---------- S2 avalanche ----------
S['s2'] = f'''<div class="bg" style="background:#E6EFEF"></div><div class="dots"></div>{top(2,'method 2 of 2','AVALANCHE',TEAL)}
{head([[W('Highest',8.0),W('interest',8.45)],[W('first.',9.3,'i tq')]])}
<div class="card ap" data-in="8.1" data-k="card" style="top:640px;height:900px"><div class="cl">SAME 8 DEBTS · BY INTEREST RATE</div><div class="rows">{rows('apr')}</div>
<div class="src">ADHD Debt Payoff Tracker · sample data</div></div>
<div class="note ap" data-in="10.35" data-k="up" style="top:1600px;color:{TEAL}">the cheapest way out.</div>'''
# ---------- S3 three months in ----------
def ck(t, n, m, on=True):
    return f'<div class="ck ap" data-in="{t}" data-k="pop" style="{"" if on else "opacity:0;filter:grayscale(1)"}"><i>{"✓" if on else "…"}</i><div><b>{n}</b><span>{m}</span></div></div>'
S['s3'] = f'''<div class="bg" style="background:#FBF3E4"></div><div class="dots"></div>{top(3,'the race','3 MONTHS IN','#C26F0E')}
{head([[W('3',11.85),W('months',12.0),W('in.',12.3,'i o1')]])}
<div class="col ap" data-in="12.4" data-k="card" style="left:70px"><div class="ch" style="color:{BROWN}">SNOWBALL</div><div class="cnt" id="c3a" style="color:{BROWN}">0</div><div class="cs">debts cleared</div>
 {ck(12.9,'Laptop','Dec 2026')}{ck(13.35,'Dental bill','Jan 2027')}{ck(13.8,'Store card','Feb 2027')}</div>
<div class="col ap" data-in="14.6" data-k="card" style="left:555px"><div class="ch" style="color:{TEAL}">AVALANCHE</div><div class="cnt" id="c3b" style="color:{TEAL}">0</div><div class="cs">debt cleared</div>
 {ck(15.45,'Store card','Jan 2027')}<div class="nx ap" data-in="15.75" data-k="up">next: Travel card · Apr 2027</div></div>
<div class="src2">ADHD Debt Payoff Tracker · sample data</div>'''
# ---------- S4 finish line + interest ----------
S['s4'] = f'''<div class="bg" style="background:#E7F2EF"></div><div class="dots"></div>{top(4,'the finish line','SAME MONTH','#2F7D74')}
{head([[W('Same',16.45),W('finish',16.75)],[W('line.',17.1,'i t1')]])}
<div class="card ap" data-in="16.6" data-k="card" style="top:620px;height:400px"><div class="cl">DEBT-FREE DATE</div>
 <div class="tl">Snowball</div><div class="trk"><div class="tf" id="f4a" style="background:{BROWN}"></div><span class="fl" id="fl4a">Dec 2028</span></div>
 <div class="tl">Avalanche</div><div class="trk"><div class="tf" id="f4b" style="background:{TEAL}"></div><span class="fl" id="fl4b">Dec 2028</span></div></div>
<div class="card ap" data-in="20.4" data-k="card" style="top:1070px;height:470px"><div class="cl">TOTAL INTEREST PAID</div>
 <div class="ir"><span>Avalanche</span><b id="i4b">$0</b></div><div class="trk sm"><div class="tf" id="g4b" style="background:{TEAL}"></div></div>
 <div class="ir"><span>Snowball</span><b id="i4a">$0</b></div><div class="trk sm"><div class="tf" id="g4a" style="background:{BROWN}"></div></div>
 <div class="src">ADHD Debt Payoff Tracker · sample data</div></div>
<div class="pill ap" data-in="21.9" data-k="pop">Avalanche saves $116</div>'''
# ---------- S5 verdict ----------
S['s5'] = f'''<div class="bg" style="background:#EEEAF6"></div><div class="dots"></div>{top(5,'so which one?','YOUR PICK','#6A5AA8')}
{head([[W('Pick',23.75),W('the',24.0),W('one',24.15)],[W("you'll",24.4),W('stick with.',24.8,'i pu')]])}
<div class="opt2 ap" id="o5a" data-in="25.2" data-k="card" style="top:700px;border-color:{BROWN}"><div class="oh" style="color:{BROWN}">SNOWBALL</div><b>Quick wins first</b>
 <span>3 debts gone by month 3 · $116 more interest</span><div class="star ap" data-in="27.55" data-k="pop">Recommended for ADHD brains in the app</div></div>
<div class="opt2 ap" data-in="25.45" data-k="card" style="top:1080px;border-color:{TEAL}"><div class="oh" style="color:{TEAL}">AVALANCHE</div><b>Least interest</b>
 <span>1 debt gone by month 3 · $116 less interest</span></div>'''
# ---------- S6 minimums ----------
yr = lambda y: (y - 2026) / (2040 - 2026) * 100
S['s6'] = f'''<div class="bg" style="background:#FBEDE8"></div><div class="dots"></div>{top(6,'no plan at all?','MINIMUMS ONLY','#D9644A')}
{head([[W('Minimums',28.75)],[W('only?',29.3,'i c1')]])}
<div class="card ap" data-in="29.0" data-k="card" style="top:640px;height:620px"><div class="cl">DEBT-FREE DATE · SAME 8 DEBTS</div>
 <div class="tl">Snowball or avalanche</div><div class="trk"><div class="tf" id="f6a" data-w="{yr(2028.92):.1f}" style="background:#2F7D74"></div><span class="fl" id="fl6a">Dec 2028</span></div>
 <div class="tl">Minimums only</div><div class="trk"><div class="tf" id="f6b" data-w="{yr(2039.75):.1f}" style="background:#D9644A"></div><span class="fl" id="fl6b">Oct 2039</span></div>
 <div class="axis"><span>2026</span><span>2030</span><span>2035</span><span>2040</span></div>
 <div class="ap mi" data-in="31.0" data-k="up">$14,939 in interest on minimums only</div>
 <div class="src">ADHD Debt Payoff Tracker · sample data</div></div>'''
# ---------- OUTRO ----------
S['out'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#1D3157,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9D3E6">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:300px;text-align:center;left:40px;right:40px"><div class="ln">{W('Race',32.9)} {W('your',33.2)}</div><div class="ln">{W('own debts.',33.7,'i gold')}</div></div>
<div class="shot ap" data-in="34.0" data-k="card"><img src="file://{A}debt/e-race.png"><span>ADHD Debt Payoff Tracker · Strategy race</span></div>
<div class="ochips ap" data-in="35.0" data-k="up" style="top:1180px"><span>Pay once</span><span>No subscription</span><span>Works offline</span></div>
<div class="obar ap" data-in="36.0" data-k="pop" style="top:1320px"><div><small>LINK IN BIO · SHOP ON ETSY</small><b>etsy.com/shop/MethodNMargins</b></div></div>'''

CSS = E.CSS + f'''
.br{{color:{BROWN}}}.tq{{color:{TEAL}}}.pu{{color:#6A5AA8}}
.dcw{{position:absolute;left:70px;right:70px;top:800px;display:flex;flex-wrap:wrap;justify-content:center;gap:18px}}
.dc{{display:flex;flex-direction:column;align-items:center;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18);border-radius:26px;padding:16px 26px;min-width:290px}}
.dc b{{color:#fff;font-size:36px;font-weight:800}}.dc span{{color:#E2B85C;font-size:32px;font-weight:700}}
.smp{{position:absolute;left:0;right:0;top:1310px;text-align:center;color:#8C97AD;font-size:26px;font-weight:600}}
.rows{{position:relative;height:740px;margin-top:20px}}
.row{{position:absolute;left:0;right:0;height:84px}}.rn{{position:absolute;left:0;top:2px;font-size:38px;font-weight:800;color:#14181F}}
.rv{{position:absolute;right:0;top:2px;font-size:38px;font-weight:900;color:#14181F}}
.rbar{{position:absolute;left:0;right:0;top:58px;height:12px;border-radius:6px;background:#F1EEE7}}.rbar i{{display:block;height:100%;border-radius:6px}}
.tg{{position:absolute;left:250px;top:8px;color:#fff;font-size:18px;font-weight:900;letter-spacing:.12em;padding:4px 12px;border-radius:8px;opacity:0}}
.col{{position:absolute;top:560px;width:455px;height:700px;background:#fff;border-radius:40px;padding:40px 36px;box-shadow:0 50px 90px -40px rgba(20,24,31,.45),0 0 0 2px rgba(20,24,31,.05)}}
.ch{{font-size:30px;font-weight:900;letter-spacing:.14em}}.cnt{{font-weight:900;font-size:200px;line-height:1;margin-top:10px}}.cs{{font-size:32px;font-weight:700;color:#6A6F78;margin-bottom:28px}}
.ck{{display:flex;align-items:center;gap:18px;margin-top:22px}}.ck i{{width:64px;height:64px;border-radius:50%;background:#2F7A3E;color:#fff;font-style:normal;font-weight:900;font-size:36px;display:flex;align-items:center;justify-content:center;flex:none}}
.ck b{{display:block;font-size:36px;font-weight:800;color:#14181F;line-height:1.1}}.ck span{{font-size:26px;font-weight:600;color:#6A6F78}}
.nx{{margin-top:30px;font-size:28px;font-weight:700;color:#9AA0A8;border-top:2px dashed #E4E1DA;padding-top:22px}}
.src2{{position:absolute;right:70px;top:1290px;font-size:20px;font-weight:600;color:#A0A5AD}}
.tl{{font-size:34px;font-weight:800;color:#14181F;margin-top:26px}}.trk{{position:relative;height:64px;margin-top:12px;background:#EEF3F2;border-radius:16px}}.trk.sm{{height:40px}}
.tf{{height:100%;width:0;border-radius:16px}}.fl{{position:absolute;right:20px;top:50%;transform:translateY(-50%);font-size:36px;font-weight:900;color:#fff;opacity:0}}
.ir{{display:flex;justify-content:space-between;align-items:baseline;margin-top:30px;font-size:36px;font-weight:800;color:#14181F}}.ir b{{font-size:56px;font-weight:900}}
.pill{{position:absolute;left:0;right:0;margin:auto;width:640px;top:1590px;text-align:center;background:#2F7D74;color:#fff;font-size:46px;font-weight:900;padding:22px;border-radius:999px;box-shadow:0 30px 50px -24px rgba(0,0,0,.45)}}
.opt2{{position:absolute;left:70px;right:70px;height:330px;background:#fff;border:5px solid;border-radius:40px;padding:40px 46px;box-shadow:0 50px 90px -40px rgba(20,24,31,.45)}}
.oh{{font-size:28px;font-weight:900;letter-spacing:.14em}}.opt2 b{{display:block;font-size:72px;font-weight:900;color:#14181F;letter-spacing:-.02em;margin-top:6px}}.opt2 span{{font-size:32px;font-weight:600;color:#6A6F78}}
.star{{position:absolute;right:30px;top:-34px;background:{BROWN};color:#fff;font-size:26px;font-weight:800;padding:12px 24px;border-radius:999px}}
.mi{{margin-top:30px;font-size:34px;font-weight:800;color:#B24A31}}
.shot{{position:absolute;left:60px;right:60px;top:640px;background:#fff;border-radius:26px;padding:14px;box-shadow:0 50px 90px -30px rgba(0,0,0,.7)}}.shot img{{width:100%;display:block;border-radius:14px}}
.shot span{{display:block;text-align:center;font-size:24px;font-weight:800;color:#14181F;padding:12px 0 2px}}
'''

JS = E.JS.split('// H1')[0] + r'''
 const SNOW=__SNOW__, AVA=__AVA__, ORIG=__ORIG__;
 const lerp=(a,b,q)=>a+(b-a)*q;
 // S1: original order -> snowball order at 5.2 ; S2: snowball order -> avalanche order at 8.9
 for(const r of $$('.row')){ const k=r.dataset.k, bal=r.id.startsWith('bal');
   const a=ORIG.indexOf(k)*92, b=SNOW.indexOf(k)*92, c=AVA.indexOf(k)*92;
   const qq = bal ? cl((t-5.2)/1.0) : cl((t-8.9)/1.0), from = bal ? a : b, to = bal ? b : c;
   if(qq<.3){ const p=qq/.3; r.style.top=from+'px'; r.style.opacity=1-p; r.style.left=(-50*eio(p))+'px'; r.style.right=(50*eio(p))+'px'; }
   else { const p=cl(((qq-.3)/.7 - (to/92)*.07)/.45); r.style.top=to+'px'; r.style.opacity=p; r.style.left=((1-eo(p))*60)+'px'; r.style.right=(-(1-eo(p))*60)+'px'; }
   const first = bal ? SNOW[0]===k : AVA[0]===k; const tt = bal ? 6.85 : 10.0;
   const tg=r.querySelector('.tg'); tg.style.opacity=first?cl((t-tt)/.15):0; tg.style.transform=`scale(${first?.6+.4*back((t-tt)/.4):1})`;
   if(first) r.style.transform=`scale(${1+.04*Math.sin(Math.PI*cl((t-tt)/.5))})`; }
 // S3 counters
 $('#c3a').textContent = t>=13.8?3:t>=13.35?2:t>=12.9?1:0; $('#c3b').textContent = t>=15.45?1:0;
 // S4 finish + interest
 const fa=eio((t-16.9)/1.7), fb=eio((t-16.9)/1.7); $('#f4a').style.width=(fa*100)+'%'; $('#f4b').style.width=(fb*100)+'%';
 $('#fl4a').style.opacity=cl((t-18.7)/.2); $('#fl4b').style.opacity=cl((t-18.7)/.2);
 const ip=1-Math.pow(1-cl((t-20.8)/1.1),2.4); $('#i4b').textContent='$'+Math.round(3155*ip).toLocaleString('en-US'); $('#i4a').textContent='$'+Math.round(3271*ip).toLocaleString('en-US');
 $('#g4b').style.width=(ip*3155/3271*100)+'%'; $('#g4a').style.width=(ip*100)+'%';
 // S5 highlight snowball
 const h5=cl((t-27.55)/.3); $('#o5a').style.boxShadow=`0 0 0 ${h5*14}px rgba(176,138,78,.22),0 50px 90px -40px rgba(20,24,31,.45)`;
 // S6 timeline
 const q6a=eio((t-29.6)/.9), q6b=eio((t-30.4)/1.4); $('#f6a').style.width=(q6a*$('#f6a').dataset.w)+'%'; $('#f6b').style.width=(q6b*$('#f6b').dataset.w)+'%';
 $('#fl6a').style.opacity=cl((t-30.3)/.2); $('#fl6b').style.opacity=cl((t-31.7)/.2);
 $('#fl6a').style.right='auto'; $('#fl6a').style.left=`calc(${q6a*$('#f6a').dataset.w}% + 16px)`; $('#fl6a').style.color='#14181F';
}
setT(0);'''.replace('__SNOW__', json.dumps(SNOW)).replace('__AVA__', json.dumps(AVA)).replace('__ORIG__', json.dumps([d[0] for d in D]))

SFX = [  # key, t, gain (dB rel. own peak); mixed very light under VO
    ['airy', 0.05, -8], ['bubble', 2.35, -10], ['bubble', 2.61, -11], ['bubble', 2.87, -11], ['bubble', 3.13, -10], ['bubble', 3.39, -11],
    ['swoosh', 4.0, -7], ['slide', 4.6, -6], ['airy', 5.2, -9], ['pop', 6.85, -8],
    ['swoosh', 7.6, -7], ['slide', 8.1, -6], ['airy', 8.9, -9], ['pop', 10.0, -8],
    ['swoosh', 11.4, -7], ['slide', 12.4, -6], ['bubble', 12.9, -9], ['bubble', 13.35, -9], ['bubble', 13.8, -9], ['slide', 14.6, -6], ['bubble', 15.45, -9],
    ['swoosh', 16.0, -7], ['slide', 16.6, -6], ['airy', 16.9, -9], ['chime', 18.7, -8], ['slide', 20.4, -6], ['pop', 21.9, -7],
    ['swoosh', 23.3, -7], ['slide', 25.2, -6], ['chime', 27.55, -8],
    ['swoosh', 28.3, -7], ['slide', 29.0, -6], ['airy', 30.4, -9], ['pop', 31.7, -8],
    ['swoosh', 31.85, -7], ['slide', 34.0, -6], ['confirm', 36.0, -7],
    ['music', 0, -21]]

def build():
    sc = ''.join(f'<div class="scene" data-in="{a}" data-out="{b}">{S[n]}</div>' for n, a, b in SC)
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{sc}<script>{JS}</script></body></html>'

def render(frames=None):
    os.makedirs('out6', exist_ok=True); path = os.path.abspath('out6/snow.html'); open(path, 'w').write(build())
    json.dump(SFX, open('out6/snow-sfx.json', 'w'))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.goto('file://' + path); pg.wait_for_timeout(2000)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        if frames:
            for t in frames: pg.evaluate(f'setT({t})'); pg.screenshot(path=f'out6/snow-f{t}.jpg', type='jpeg', quality=88)
            b.close(); print('errors', errs); return
        tmp = 'out6/snow-video.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
        for i in range(round(DUR * FPS)): pg.evaluate(f'setT({i / FPS})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); rc = ff.wait(); b.close()
        if rc == 0: os.replace(tmp, 'out6/snow-video.mp4')
        print('video rc', rc, 'errors', errs[:3])

if __name__ == '__main__':
    render([float(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None)
