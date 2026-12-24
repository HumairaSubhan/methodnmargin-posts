"""Explainer reel: 4 fixes for 2027 goals (ADHD Goal Planner 2027, sample goal 'Eat fruit with lunch').
All wording checked against the app: perWeek 5, ifWhen 'it's lunchtime' / 'I eat fruit first', twoMin 'Eat one piece of fruit',
tiny 'Pack an apple tonight', weekly review 'What worked, what got in the way, one tiny step... No grades', Fresh start 'Any day can be day one.'"""
import sys, os, json, subprocess
from playwright.sync_api import sync_playwright
import explainer2 as E

FPS = 30; DUR = 35.6
A = '/home/claude/methodnmargin-posts/assets/'
NAVY = '#12203A'; BLUE = '#2456E0'
SC = [('hook', 0.0, 6.0), ('f1', 6.0, 10.75), ('f2', 10.75, 16.1), ('f3', 16.1, 20.95), ('f4', 20.95, 26.3), ('f5', 26.3, 29.0), ('out', 29.0, DUR)]
W = E.W
head = E.head

def top(lab, chip, acc):
    segs = ''.join(f'<div class="seg"><i data-a="{a},{b}" style="background:{acc}"></i></div>' for _, a, b in SC[1:6])
    return f'<div class="prog">{segs}</div><div class="lab">// {lab}</div><div class="chip" style="color:{acc};border-color:{acc}">{chip}</div>'

S = {}
goals = [('Eat fruit with lunch', BLUE), ('Build a $2,000 emergency fund', '#B08A4E'), ('Read 12 books', '#4E7A5A')]
gc = ''.join(f'<div class="gc ap" data-in="{3.0+i*.25:.2f}" data-k="pop"><i style="background:{c}"></i>{n}</div>' for i, (n, c) in enumerate(goals))
S['hook'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#1D3157,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9D3E6">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:500px;text-align:center;left:40px;right:40px">
 <div class="ln">{W('New',.1)} {W('year',.35)} {W('goals',.6,'i gold')}</div><div class="ln">{W('fade',1.0,'i coral')} {W('fast.',1.35)}</div></div>
<div class="ap sub1" data-in="2.4" data-k="up" style="top:820px">4 fixes that help them stick.</div>
<div class="gcw" id="gcw">{gc}</div>
<div class="ap smp" data-in="3.6" data-k="up">ADHD Goal Planner 2027 · sample goals</div>'''

days = ''.join(f'<div class="dy" id="dy{i}"><b>{d}</b></div>' for i, d in enumerate('MTWTFSS'))
S['f1'] = f'''<div class="bg" style="background:#E8EEFB"></div><div class="dots"></div>{top('fix 1 of 4','MAKE IT SMALLER',BLUE)}
{head([[W('Make',6.9),W('it',7.15)],[W('smaller.',7.4,'i bl')]])}
<div class="card ap" data-in="7.7" data-k="card" style="top:660px;height:560px"><div class="cl">HABIT · EAT FRUIT WITH LUNCH</div>
 <div class="pw"><span id="pw5">5 days a week</span><span id="pw3">3 days a week</span></div>
 <div class="dys">{days}</div>
 <div class="src">ADHD Goal Planner 2027 · sample data</div></div>
<div class="note ap" data-in="10.0" data-k="up" style="top:1290px;color:{BLUE}">same goal. easier to keep.</div>'''

S['f2'] = f'''<div class="bg" style="background:#FBF3E4"></div><div class="dots"></div>{top('fix 2 of 4','TINY STEP','#C26F0E')}
{head([[W('Shrink',11.65)],[W('the step.',12.0,'i o1')]])}
<div class="card ap" data-in="12.3" data-k="card" style="top:660px;height:330px"><div class="cl">TODAY’S TINY STEP</div><div class="big2">Pack an apple tonight</div></div>
<div class="card ap" id="tm" data-in="13.4" data-k="card" style="top:1040px;height:330px;border:5px solid #C26F0E"><div class="cl" style="color:#C26F0E">LOW DAY? 2-MINUTE VERSION</div><div class="big2">Eat one piece of fruit</div>
 <div class="stamp" id="st2">✓ still counts</div></div>
<div class="src2" style="top:1400px">ADHD Goal Planner 2027 · sample data</div>'''

S['f3'] = f'''<div class="bg" style="background:#EAF3EE"></div><div class="dots"></div>{top('fix 3 of 4','IF-THEN','#2F7D74')}
{head([[W('Decide',17.1)],[W('once.',17.5,'i t1')]])}
<div class="ift ap" data-in="18.55" data-k="card" style="top:660px"><span>IF</span><b>it’s lunchtime</b></div>
<div class="arr ap" data-in="19.3" data-k="pop">↓</div>
<div class="ift ap" data-in="19.55" data-k="card" style="top:1090px;background:#2F7D74;color:#fff"><span style="color:#BFE3DA">THEN</span><b>I eat fruit first</b></div>
<div class="note ap" data-in="20.1" data-k="up" style="top:1440px;color:#2F7D74">no daily willpower needed.</div>'''

qs = [('What worked?', 24.45), ('What got in the way?', 24.9), ('One tiny step for next week', 25.35)]
qh = ''.join(f'<div class="qr ap" data-in="{t}" data-k="up"><i>{i+1}</i>{q}</div>' for i, (q, t) in enumerate(qs))
S['f4'] = f'''<div class="bg" style="background:#EEEAF6"></div><div class="dots"></div>{top('fix 4 of 4','WEEKLY REVIEW','#6A5AA8')}
{head([[W('Review',22.05),W('it',22.4)],[W('weekly.',22.6,'i pu')]])}
<div class="card ap" data-in="22.9" data-k="card" style="top:660px;height:720px"><div class="cl">ONCE A WEEK</div>
 <div class="tmr"><svg width="210" height="210" viewBox="0 0 210 210"><circle cx="105" cy="105" r="90" fill="none" stroke="#ECE8F5" stroke-width="16"/>
 <circle id="ring4" cx="105" cy="105" r="90" fill="none" stroke="#6A5AA8" stroke-width="16" stroke-linecap="round" stroke-dasharray="565.5" stroke-dashoffset="565.5" transform="rotate(-90 105 105)"/></svg>
 <div><b>2 min</b><span>3 questions</span></div></div>{qh}
 <div class="ng ap" data-in="25.6" data-k="pop">No grades</div></div>'''

S['f5'] = f'''<div class="bg" style="background:#E7F2EF"></div><div class="dots"></div>
<div class="hd" style="top:560px;text-align:center;left:40px;right:40px;color:#14181F">
 <div class="ln">{W('Missed',26.55)} {W('a day?',26.8,'i c1')}</div></div>
<div class="fs ap" data-in="27.45" data-k="pop"><span>↺</span>Fresh start</div>
<div class="fsq ap" data-in="27.75" data-k="up">Any day can be <b>day one.</b></div>
<div class="src2" style="top:1380px;right:0;left:0;text-align:center">ADHD Goal Planner 2027</div>'''

S['out'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#1D3157,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9D3E6">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:300px;text-align:center;left:40px;right:40px"><div class="ln">{W('All',30.6)} {W('of it,',30.85)}</div><div class="ln">{W('built in.',31.9,'i gold')}</div></div>
<div class="shot ap" data-in="31.0" data-k="card"><img src="file://{A}goal/e-today-cards.png"><span>ADHD Goal Planner 2027 · Today</span></div>
<div class="ochips ap" data-in="32.4" data-k="up" style="top:1150px"><span>Make it smaller</span><span>2-min version</span><span>If-then</span><span>Weekly review</span></div>
<div class="obar ap" data-in="33.45" data-k="pop" style="top:1320px"><div><small>LINK IN BIO · SHOP ON ETSY</small><b>etsy.com/shop/MethodNMargins</b></div></div>'''

CSS = E.CSS + f'''
.bl{{color:{BLUE}}}.pu{{color:#6A5AA8}}
.gcw{{position:absolute;left:90px;right:90px;top:950px;display:flex;flex-direction:column;gap:22px;align-items:center}}
.gc{{display:flex;align-items:center;gap:18px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18);border-radius:26px;padding:22px 34px;color:#fff;font-size:42px;font-weight:800;min-width:640px}}
.gc i{{width:22px;height:22px;border-radius:50%;display:block;flex:none}}
.smp{{position:absolute;left:0;right:0;top:1420px;text-align:center;color:#8C97AD;font-size:26px;font-weight:600}}
.pw{{position:relative;height:110px;margin-top:20px}}.pw span{{position:absolute;left:0;top:0;font-weight:900;font-size:84px;letter-spacing:-.03em;color:#14181F}}
.dys{{display:flex;gap:16px;margin-top:40px}}.dy{{width:104px;height:120px;border-radius:24px;background:#EEF1F8;display:flex;align-items:center;justify-content:center;transition:none}}
.dy b{{font-size:40px;font-weight:900;color:#9AA3B5}}
.big2{{font-weight:900;font-size:66px;letter-spacing:-.03em;color:#14181F;margin-top:28px;line-height:1.05}}
.stamp{{position:absolute;right:40px;bottom:36px;background:#2F7A3E;color:#fff;font-size:34px;font-weight:900;padding:12px 26px;border-radius:999px;opacity:0}}
.src2{{position:absolute;right:70px;font-size:20px;font-weight:600;color:#A0A5AD}}
.ift{{position:absolute;left:70px;right:70px;height:300px;background:#fff;border-radius:40px;padding:46px 56px;box-shadow:0 50px 90px -40px rgba(20,24,31,.45),0 0 0 2px rgba(20,24,31,.05)}}
.ift span{{display:block;font-size:34px;font-weight:900;letter-spacing:.2em;color:#2F7D74}}.ift b{{display:block;font-size:84px;font-weight:900;letter-spacing:-.03em;line-height:1.05;margin-top:16px}}
.arr{{position:absolute;left:0;right:0;top:972px;text-align:center;font-size:84px;font-weight:900;color:#2F7D74}}
.tmr{{display:flex;align-items:center;gap:40px;margin:26px 0 20px}}.tmr b{{display:block;font-size:80px;font-weight:900;color:#14181F;line-height:1}}.tmr span{{font-size:34px;font-weight:700;color:#6A6F78}}
.qr{{display:flex;align-items:center;gap:22px;font-size:42px;font-weight:800;color:#14181F;padding:16px 0;border-top:2px solid #EFEBF6}}
.qr i{{width:58px;height:58px;border-radius:50%;background:#6A5AA8;color:#fff;font-style:normal;font-size:30px;display:flex;align-items:center;justify-content:center;flex:none}}
.ng{{position:absolute;right:40px;top:40px;background:#6A5AA8;color:#fff;font-size:30px;font-weight:900;padding:12px 26px;border-radius:999px;transform:rotate(4deg)}}
.fs{{position:absolute;left:0;right:0;margin:auto;top:820px;width:620px;text-align:center;background:#2F7D74;color:#fff;font-size:72px;font-weight:900;padding:34px 0;border-radius:999px;box-shadow:0 40px 60px -26px rgba(0,0,0,.45)}}
.fs span{{display:inline-block;margin-right:20px}}
.fsq{{position:absolute;left:0;right:0;top:1060px;text-align:center;font-size:64px;font-weight:700;color:#14181F}}.fsq b{{font-family:'DM Serif Display',D,serif;font-style:italic;color:#2F7D74;font-weight:400}}
.shot{{position:absolute;left:50px;right:50px;top:640px;background:#fff;border-radius:26px;padding:14px;box-shadow:0 50px 90px -30px rgba(0,0,0,.7)}}.shot img{{width:100%;display:block;border-radius:14px}}
.shot span{{display:block;text-align:center;font-size:24px;font-weight:800;color:#14181F;padding:12px 0 2px}}
.ochips{{flex-wrap:wrap;justify-content:center}}
'''

JS = E.JS.split('// H1')[0] + r'''
 // hook: goals fade at 4.6
 const fd=cl((t-4.4)/1.0); for(const g of $$('.gc')) g.style.filter=`opacity(${1-.65*fd}) blur(${fd*2}px)`;
 // f1: 5 -> 3 days at 9.85
 const on5=[0,1,2,3,4], on3=[0,2,4]; const sw=cl((t-9.85)/.35);
 for(let i=0;i<7;i++){ const d=$('#dy'+i); const a=on5.includes(i)?1:0, b=on3.includes(i)?1:0;
   const show5 = cl((t-8.3-i*.08)/.25)*a; const v = sw<1 ? lerpc(show5, b, sw) : b;
   d.style.background = v>.5 ? '#2456E0' : '#EEF1F8'; d.querySelector('b').style.color = v>.5 ? '#fff' : '#9AA3B5';
   d.style.transform = `scale(${1 + .12*Math.sin(Math.PI*cl((t-(sw>0&&a!==b?9.85:8.3+i*.08))/.3))})`; }
 $('#pw5').style.opacity = 1-sw; $('#pw5').style.transform=`translateY(${-30*sw}px)`;
 $('#pw3').style.opacity = sw; $('#pw3').style.transform=`translateY(${30*(1-sw)}px)`;
 // f2 stamp
 const s2=cl((t-15.25)/.2); $('#st2').style.opacity=s2; $('#st2').style.transform=`rotate(-6deg) scale(${1.4-.4*eo(s2)})`;
 // f4 ring
 const r4=eio((t-23.4)/1.6); $('#ring4').setAttribute('stroke-dashoffset', 565.5*(1-r4));
}
function lerpc(a,b,q){return a+(b-a)*q}
setT(0);'''

SFX = [
    ['airy', 0.05, -8], ['bubble', 3.0, -10], ['bubble', 3.25, -11], ['bubble', 3.5, -10], ['airy', 4.4, -10],
    ['swoosh', 5.85, -7], ['slide', 7.7, -6], ['bubble', 8.3, -12], ['bubble', 8.62, -12], ['pop', 9.85, -8],
    ['swoosh', 10.6, -7], ['slide', 12.3, -6], ['slide', 13.4, -6], ['chime', 15.25, -8],
    ['swoosh', 15.95, -7], ['slide', 18.55, -6], ['slide', 19.55, -6],
    ['swoosh', 20.8, -7], ['slide', 22.9, -6], ['airy', 23.4, -10], ['bubble', 24.45, -10], ['bubble', 24.9, -10], ['bubble', 25.35, -10], ['pop', 25.6, -8],
    ['swoosh', 26.15, -7], ['pop', 27.45, -7],
    ['swoosh', 28.85, -7], ['slide', 31.0, -6], ['confirm', 33.45, -7],
    ['music', 0, -21]]

def build():
    sc = ''.join(f'<div class="scene" data-in="{a}" data-out="{b}">{S[n]}</div>' for n, a, b in SC)
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{sc}<script>{JS}</script></body></html>'

def render(frames=None, name='goalfix'):
    os.makedirs('out7', exist_ok=True); path = os.path.abspath(f'out7/{name}.html'); open(path, 'w').write(build())
    json.dump(SFX, open(f'out7/{name}-sfx.json', 'w'))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + path); pg.wait_for_timeout(2000)
        if frames:
            for t in frames: pg.evaluate(f'setT({t})'); pg.screenshot(path=f'out7/{name}-f{t}.jpg', type='jpeg', quality=88)
            b.close(); print('errors', errs); return
        tmp = f'out7/{name}-video.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
        for i in range(round(DUR * FPS)): pg.evaluate(f'setT({i / FPS})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); rc = ff.wait(); b.close()
        if rc == 0: os.replace(tmp, f'out7/{name}-video.mp4')
        print('video rc', rc, 'errors', errs[:3])

if __name__ == '__main__':
    render([float(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None)
