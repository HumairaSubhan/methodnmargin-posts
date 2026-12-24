"""Explainer reel: 5 costs Etsy sellers forget (Etsy Pricing Calculator, sample 'Vanilla Soy Candle').
Checked against the app: cost fields Materials / Packaging (Boxes, labels and wrapping) / Labor (Your time or wages) /
Overhead (Rent, utilities and equipment) / Shipping to you; Wastage / unsellable units; Etsy (US) 6.5% transaction fee +
3% and $0.25 payment processing + $0.20 listing fee; batch $117.60 / 12 units = $9.80 true cost; $20.95 recommended,
fees $2.44, profit $8.71 (six-price table)."""
import sys, os, json, subprocess
from playwright.sync_api import sync_playwright
import explainer2 as E

FPS = 30; DUR = 41.0
A = '/home/claude/methodnmargin-posts/assets/'
NAVY = '#0E2A33'; TEAL = '#1F7A6D'
SC = [('hook', 0.0, 5.45), ('c1', 5.45, 9.95), ('c2', 9.95, 14.6), ('c3', 14.6, 18.95), ('c4', 18.95, 23.4), ('c5', 23.4, 27.75),
      ('res', 27.75, 35.7), ('out', 35.7, DUR)]
W = E.W
head = E.head

def top(lab, chip, acc):
    segs = ''.join(f'<div class="seg"><i data-a="{a},{b}" style="background:{acc}"></i></div>' for _, a, b in SC[1:7])
    return f'<div class="prog">{segs}</div><div class="lab">// {lab}</div><div class="chip" style="color:{acc};border-color:{acc}">{chip}</div>'

S = {}
pills = ['Packaging', 'Your time', 'Overhead', 'Etsy’s cut', 'Unsellable units']
ph = ''.join(f'<div class="dc ap" data-in="{3.0+i*.22:.2f}" data-k="pop"><b>{i+1}</b>{p}</div>' for i, p in enumerate(pills))
S['hook'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#164452,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9DCE0">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:420px;text-align:center;left:40px;right:40px">
 <div class="ln">{W('Your',.1)} {W('Etsy',.35,'i gold')} {W('price',.7)}</div><div class="ln">{W('might be',1.0)}</div><div class="ln">{W('losing money.',1.35,'i coral')}</div></div>
<div class="ap sub1" data-in="2.7" data-k="up" style="top:860px">5 costs sellers forget:</div>
<div class="dcw">{ph}</div>'''

def field(icon, name, desc, t):
    return f'<div class="fr ap" data-in="{t}" data-k="up"><i>{icon}</i><div><b>{name}</b><span>{desc}</span></div></div>'

items = [('📦', 'Boxes', 7.35), ('🏷️', 'Labels', 7.95), ('🎁', 'Wrapping', 8.55)]
S['c1'] = f'''<div class="bg" style="background:#F6EFE3"></div><div class="dots"></div>{top('cost 1 of 5','PACKAGING','#B08A4E')}
{head([[W('Packaging.',6.25,'i br')]])}
<div class="row3">{''.join(f'<div class="ic ap" data-in="{t}" data-k="pop"><span>{e}</span><b>{n}</b></div>' for e, n, t in items)}</div>
<div class="note ap" data-in="9.0" data-k="up" style="top:900px;color:#B08A4E;text-align:center;left:0;right:0">…they add up.</div>
<div class="card ap" data-in="9.1" data-k="card" style="top:1060px;height:230px">{field('▣','Packaging','Boxes, labels and wrapping.',9.1)}<div class="src">Etsy Pricing Calculator · cost field</div></div>'''

S['c2'] = f'''<div class="bg" style="background:#EAF0FB"></div><div class="dots"></div>{top('cost 2 of 5','YOUR TIME','#2456E0')}
{head([[W('Your',10.95),W('time.',11.2,'i bl')]])}
<div class="hr ap" data-in="12.1" data-k="card"><b id="hr0">$0</b><span>/ hour</span><i id="hrx"></i></div>
<div class="note ap" data-in="13.3" data-k="up" style="top:1060px;color:#D9644A;text-align:center;left:0;right:0">= working for free.</div>
<div class="card ap" data-in="13.6" data-k="card" style="top:1220px;height:230px">{field('◷','Labor','Your time or wages.',13.6)}<div class="src">Etsy Pricing Calculator · cost field</div></div>'''

ov = [('🏠', 'Rent', 16.45), ('⚡', 'Power', 17.15), ('🛠️', 'Tools', 17.75)]
S['c3'] = f'''<div class="bg" style="background:#EAF3EE"></div><div class="dots"></div>{top('cost 3 of 5','OVERHEAD','#2F7D74')}
{head([[W('Overhead.',15.55,'i t1')]])}
<div class="row3">{''.join(f'<div class="ic ap" data-in="{t}" data-k="pop"><span>{e}</span><b>{n}</b></div>' for e, n, t in ov)}</div>
<div class="card ap" data-in="18.1" data-k="card" style="top:1060px;height:230px">{field('⌂','Overhead','Rent, utilities and equipment.',18.1)}<div class="src">Etsy Pricing Calculator · cost field</div></div>'''

fees = [('6.5%', 'transaction fee', 21.1), ('3% + $0.25', 'payment processing', 21.65), ('$0.20', 'listing fee', 22.2)]
S['c4'] = f'''<div class="bg" style="background:#FBEDE8"></div><div class="dots"></div>{top('cost 4 of 5','ETSY’S CUT','#D9644A')}
{head([[W('Etsy’s',19.9),W('cut.',20.3,'i c1')]])}
<div class="card ap" data-in="20.6" data-k="card" style="top:640px;height:720px"><div class="cl">EVERY SALE · ETSY (US)</div>
 {''.join(f'<div class="fe ap" data-in="{t}" data-k="up"><b>{a}</b><span>{b}</span></div>' for a, b, t in fees)}
 <div class="fn">Fees vary by country, so check yours.</div><div class="src">Etsy Pricing Calculator · marketplace presets</div></div>'''

cands = ''.join(f'<div class="cd" id="cd{i}"><div class="fl"></div><div class="jar"></div></div>' for i in range(12))
S['c5'] = f'''<div class="bg" style="background:#EEEAF6"></div><div class="dots"></div>{top('cost 5 of 5','NEVER SELL','#6A5AA8')}
{head([[W('The ones that',24.4)],[W('never sell.',25.0,'i pu')]])}
<div class="card ap" data-in="24.7" data-k="card" style="top:660px;height:640px"><div class="cl">ONE BATCH · 12 CANDLES</div><div class="cg">{cands}</div>
 <div class="wt ap" data-in="26.25" data-k="pop">breakage · misprints</div><div class="src">Etsy Pricing Calculator · wastage / unsellable units</div></div>'''

rows = [('True cost per unit', 'v1', 29.7, '#14181F'), ('Selling price', 'v2', 31.95, '#14181F'), ('Etsy fees', 'v3', 32.9, '#D9644A')]
S['res'] = f'''<div class="bg" style="background:#F3EDE4"></div><div class="dots"></div>{top('the real math','CANDLE EXAMPLE',TEAL)}
{head([[W('Price it',28.1),W('right.',28.5,'i tq')]])}
<div class="card ap" data-in="28.6" data-k="card" style="top:620px;height:820px"><div class="cl">VANILLA SOY CANDLE · SAMPLE</div>
 {''.join(f'<div class="rr ap" data-in="{t}" data-k="up"><span>{n}</span><b id="{i}" style="color:{c}">$0</b></div>' for n, i, t, c in rows)}
 <div class="keep ap" data-in="33.9" data-k="pop"><span>You keep</span><b id="v4">$0</b></div>
 <div class="src">Etsy Pricing Calculator · sample data</div></div>'''

S['out'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#164452,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9DCE0">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:270px;text-align:center;left:40px;right:40px"><div class="ln">{W('Counts',37.0)} {W('all',37.4)}</div><div class="ln">{W('of it.',37.7,'i gold')}</div></div>
<div class="shot ap" data-in="36.2" data-k="card"><img src="file://{A}pricing/e-result.png"><span>Etsy Pricing Calculator</span></div>
<div class="obar ap" data-in="39.0" data-k="pop" style="top:1500px"><div><small>LINK IN BIO · SHOP ON ETSY</small><b>etsy.com/shop/MethodNMargins</b></div></div>'''

CSS = E.CSS + f'''
.br{{color:#B08A4E}}.bl{{color:#2456E0}}.pu{{color:#6A5AA8}}.tq{{color:{TEAL}}}
.dcw{{position:absolute;left:90px;right:90px;top:980px;display:flex;flex-direction:column;gap:18px;align-items:center}}
.dc{{display:flex;align-items:center;gap:20px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18);border-radius:26px;padding:16px 34px;color:#fff;font-size:42px;font-weight:800;min-width:560px}}
.dc b{{width:54px;height:54px;border-radius:50%;background:#E2B85C;color:{NAVY};font-size:30px;display:flex;align-items:center;justify-content:center;flex:none}}
.row3{{position:absolute;left:70px;right:70px;top:600px;display:flex;gap:30px;justify-content:center}}
.ic{{width:280px;height:270px;background:#fff;border-radius:36px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;box-shadow:0 40px 70px -36px rgba(20,24,31,.45)}}
.ic span{{font-size:110px;line-height:1}}.ic b{{font-size:44px;font-weight:900;color:#14181F}}
.fr{{display:flex;align-items:center;gap:26px;margin-top:6px}}.fr i{{width:84px;height:84px;border-radius:22px;background:#EEF3F2;color:{TEAL};font-style:normal;font-size:46px;display:flex;align-items:center;justify-content:center;flex:none}}
.fr b{{display:block;font-size:46px;font-weight:900;color:#14181F}}.fr span{{font-size:32px;font-weight:600;color:#6A6F78}}
.hr{{position:absolute;left:0;right:0;margin:auto;top:640px;width:720px;height:300px;background:#fff;border-radius:40px;display:flex;align-items:baseline;justify-content:center;gap:16px;padding-top:70px;box-shadow:0 50px 90px -40px rgba(20,24,31,.45)}}
.hr b{{font-size:170px;font-weight:900;color:#14181F;line-height:1;letter-spacing:-.04em}}.hr span{{font-size:56px;font-weight:800;color:#6A6F78}}
.hr i{{position:absolute;left:120px;top:142px;height:16px;border-radius:8px;background:#D9644A;width:0;transform:rotate(-8deg);transform-origin:left center}}
.fe{{display:flex;align-items:baseline;gap:26px;padding:26px 0;border-bottom:2px solid #F2E9E4}}.fe b{{font-size:76px;font-weight:900;color:#D9644A;letter-spacing:-.03em;min-width:380px}}.fe span{{font-size:40px;font-weight:700;color:#14181F}}
.fn{{margin-top:26px;font-size:28px;font-weight:600;color:#8A8F98}}
.cg{{display:grid;grid-template-columns:repeat(6,1fr);gap:26px;margin-top:40px}}
.cd{{position:relative;height:150px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end}}
.cd .jar{{width:96px;height:110px;border-radius:18px 18px 22px 22px;background:#E9DDC6;border:4px solid #CDBB98}}
.cd .fl{{width:22px;height:34px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#F2A93B;margin-bottom:6px}}
.wt{{display:inline-block;margin-top:36px;background:#6A5AA8;color:#fff;font-size:36px;font-weight:900;padding:14px 30px;border-radius:999px}}
.rr{{display:flex;justify-content:space-between;align-items:baseline;padding:24px 0;border-bottom:2px solid #EFE8DC;font-size:42px;font-weight:700;color:#3D3A35}}.rr b{{font-size:64px;font-weight:900}}
.keep{{margin-top:34px;background:{TEAL};border-radius:30px;padding:30px 40px;display:flex;justify-content:space-between;align-items:center;color:#fff}}
.keep span{{font-size:48px;font-weight:800}}.keep b{{font-size:110px;font-weight:900;letter-spacing:-.04em;line-height:1}}
.shot{{position:absolute;left:0;right:0;margin:auto;top:600px;width:560px;background:#fff;border-radius:26px;padding:14px;box-shadow:0 50px 90px -30px rgba(0,0,0,.7)}}.shot img{{width:100%;display:block;border-radius:14px}}
.shot span{{display:block;text-align:center;font-size:24px;font-weight:800;color:#14181F;padding:12px 0 2px}}
'''

JS = E.JS.split('// H1')[0] + r'''
 // c2: strike $0/hour
 $('#hrx').style.width = (eio((t-13.3)/.35)*480)+'px';
 // c5: grey out 1 candle at 26.25
 const g=cl((t-26.25)/.3); const c=$('#cd7'); c.style.opacity=1-.75*g; c.style.transform=`rotate(${-18*g}deg) translateY(${10*g}px)`; c.style.filter=`grayscale(${g})`;
 for(let i=0;i<12;i++){ const e=$('#cd'+i), q=cl((t-25.0-i*.05)/.3); if(i!==7){ e.style.opacity=q; } else if(g===0){ e.style.opacity=q; } e.style.transform=(i===7&&g>0)?e.style.transform:`scale(${.6+.4*back(q)})`; }
 // res counters
 const fmt=v=>'$'+v.toFixed(2);
 const k1=eo(cl((t-29.9)/1.0)); $('#v1').textContent=fmt(9.80*k1);
 const k2=eo(cl((t-32.0)/.7)); $('#v2').textContent=fmt(20.95*k2);
 const k3=eo(cl((t-32.95)/.6)); $('#v3').textContent='−'+fmt(2.44*k3);
 const k4=eo(cl((t-34.0)/.9)); $('#v4').textContent=fmt(8.71*k4);
}
setT(0);'''

SFX = [
    ['airy', 0.05, -8], ['bubble', 3.0, -10], ['bubble', 3.22, -11], ['bubble', 3.44, -11], ['bubble', 3.66, -11], ['bubble', 3.88, -10],
    ['swoosh', 5.3, -7], ['pop', 7.35, -8], ['pop', 7.95, -8], ['pop', 8.55, -8], ['slide', 9.1, -7],
    ['swoosh', 9.8, -7], ['slide', 12.1, -6], ['airy', 13.3, -10],
    ['swoosh', 14.45, -7], ['pop', 16.45, -8], ['pop', 17.15, -8], ['pop', 17.75, -8], ['slide', 18.1, -7],
    ['swoosh', 18.8, -7], ['slide', 20.6, -6], ['bubble', 21.1, -10], ['bubble', 21.65, -10], ['bubble', 22.2, -10],
    ['swoosh', 23.25, -7], ['slide', 24.7, -6], ['pop', 26.25, -8],
    ['swoosh', 27.6, -7], ['slide', 28.6, -6], ['bubble', 29.7, -10], ['bubble', 31.95, -10], ['bubble', 32.9, -10], ['chime', 33.9, -8],
    ['swoosh', 35.55, -7], ['slide', 36.2, -6], ['confirm', 39.0, -7],
    ['music', 0, -21]]

def build():
    sc = ''.join(f'<div class="scene" data-in="{a}" data-out="{b}">{S[n]}</div>' for n, a, b in SC)
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{sc}<script>{JS}</script></body></html>'

def render(frames=None, name='price5'):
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
