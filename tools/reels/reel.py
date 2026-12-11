"""Reel renderer: HTML timeline -> stepped JPEG frames -> H.264 + silent AAC track.
usage: python3 reel.py <name> [frames t1,t2,...]"""
import sys, json, subprocess, os
from PIL import Image
from playwright.sync_api import sync_playwright
A = '/home/claude/methodnmargin-posts/assets/'
FONTS = """@font-face{font-family:L;src:local('Lora Bold'),local('Lora-Bold');font-weight:700}
@font-face{font-family:L;src:local('Lora Bold Italic'),local('Lora-BoldItalic');font-weight:700;font-style:italic}
@font-face{font-family:L;src:local('Lora SemiBold Italic'),local('Lora-SemiBoldItalic');font-weight:600;font-style:italic}"""
FPS = 30
BAG = '<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 7h12l1 13H5L6 7z"/><path d="M9 7a3 3 0 0 1 6 0"/></svg>'

def build(R):
    c = R['colors']
    scenes_js = []
    html = []
    for i, s in enumerate(R['scenes']):
        sid = f's{i}'
        if s['kind'] == 'hook':
            html.append(f'''<div id="{sid}" class="sc"><div class="hook">
              <div class="h1">{s['l1']}</div><div class="h2">{s['l2']}</div>
              <div class="hub"></div><div class="hsub">{s['sub']}</div></div></div>''')
        elif s['kind'] == 'step':
            W, H = Image.open(s['src']).size
            hl = ''.join(f'<div class="hl" data-t="{h[0]}" data-r="{",".join(map(str,h[1]))}"></div>' for h in s.get('hl', []))
            tags = ''.join(f'<div class="tag" data-t="{t[0]}" style="left:{t[2]}px;top:{t[3]}px">{t[1]}</div>' for t in s.get('tags', []))
            html.append(f'''<div id="{sid}" class="sc">
              <div class="cap"><div class="pill">{s['step']}</div><div class="c1">{s['l1']}</div><div class="c2">{s['l2']}</div></div>
              <div class="win" style="top:{s.get('wy',620)}px;height:{s.get('wh',840)}px" data-iw="{W}" data-ih="{H}" data-v="{json.dumps(s['view'])}">
                <img src="file://{s['src']}">{hl}</div>{tags}</div>''')
        else:  # end card
            chips = ''.join(f'<span class="chip">{x}</span>' for x in s['chips'])
            html.append(f'''<div id="{sid}" class="sc"><div class="end">
              <div class="pill big">{s['product']}</div>
              <div class="e1">{s['l1']}</div><div class="e2">{s['l2']}</div>
              <div class="chips">{chips}</div>
              <div class="bar"><div class="bi">{BAG}</div><div><div class="bt">LINK IN BIO · SHOP NOW</div><div class="bu">etsy.com/shop/MethodNMargins</div></div></div>
              </div></div>''')
        scenes_js.append([sid, s['t0'], s['t1'], s['kind']])
    page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:Poppins;background:{c['bg']};position:relative}}
.bgx{{position:absolute;inset:0;background:{c['grad']}}}
.brand{{position:absolute;top:118px;left:0;right:0;text-align:center;font-size:24px;font-weight:600;letter-spacing:.42em;color:{c['muted']};z-index:9}}
.sc{{position:absolute;inset:0;opacity:0}}
.cap{{position:absolute;left:70px;right:70px;top:190px;color:#fff}}
.pill{{display:inline-block;background:{c['acc']};color:{c['accInk']};font-weight:700;font-size:26px;letter-spacing:.18em;padding:10px 26px;border-radius:999px}}
.pill.big{{font-size:28px;padding:14px 32px}}
.c1{{font-family:L;font-weight:700;font-size:96px;line-height:104px;letter-spacing:-.02em;margin-top:26px}}
.c2{{font-family:L;font-style:italic;font-weight:600;font-size:96px;line-height:104px;letter-spacing:-.02em;color:{c['acc']}}}
.win{{position:absolute;left:50px;width:980px;border-radius:30px;overflow:hidden;background:#fff;box-shadow:0 50px 90px -40px rgba(0,0,0,.75),0 0 0 2px rgba(255,255,255,.08)}}
.win img{{position:absolute;left:0;top:0;transform-origin:0 0}}
.hl{{position:absolute;border:7px solid {c['hl']};border-radius:18px;box-shadow:0 0 0 9999px rgba(10,16,28,.0),0 0 30px {c['hl']}88;opacity:0}}
.tag{{position:absolute;background:{c['hl']};color:{c['hlInk']};font-weight:700;font-size:38px;padding:16px 30px;border-radius:999px;opacity:0;box-shadow:0 20px 34px -14px rgba(0,0,0,.6);white-space:nowrap}}
.hook{{position:absolute;left:60px;right:60px;top:560px;text-align:center;color:#fff}}
.h1{{font-family:L;font-weight:700;font-size:132px;line-height:140px;letter-spacing:-.025em}}
.h2{{font-family:L;font-style:italic;font-weight:600;font-size:132px;line-height:146px;letter-spacing:-.025em;color:{c['acc']}}}
.hub{{height:10px;border-radius:10px;background:{c['acc']};margin:34px auto 0;width:0}}
.hsub{{font-size:48px;line-height:62px;font-weight:600;margin-top:40px;color:#E8EDF5}}
.end{{position:absolute;left:60px;right:60px;top:420px;text-align:center;color:#fff}}
.e1{{font-family:L;font-weight:700;font-size:124px;line-height:132px;letter-spacing:-.025em;margin-top:46px}}
.e2{{font-family:L;font-style:italic;font-weight:600;font-size:124px;line-height:138px;letter-spacing:-.025em;color:{c['acc']}}}
.chips{{display:flex;flex-direction:column;align-items:center;gap:18px;margin-top:54px}}
.chip{{background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.22);color:#fff;font-size:40px;font-weight:600;padding:14px 36px;border-radius:999px}}
.bar{{display:flex;align-items:center;justify-content:center;gap:26px;margin:64px auto 0;background:{c['acc']};color:{c['accInk']};border-radius:34px;padding:30px 40px;width:940px}}
.bt{{font-size:28px;font-weight:600;letter-spacing:.18em;text-align:left}}.bu{{font-size:48px;font-weight:700;text-align:left}}
</style></head><body><div class="bgx"></div><div class="brand">METHOD &amp; MARGIN</div>{''.join(html)}
<script>
const S={json.dumps(scenes_js)};
const cl=(x)=>Math.max(0,Math.min(1,x)), eo=(x)=>1-Math.pow(1-cl(x),3), eio=(x)=>{{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}};
function setT(t){{
 for(const [id,t0,t1,k] of S){{
  const el=document.getElementById(id), last=(id===S[S.length-1][0]);
  const fi=cl((t-t0)/.35), fo=last?1:1-cl((t-(t1-.3))/.3); el.style.opacity=Math.min(fi,fo);
  if(t<t0-.1||t>t1+.1) continue;
  const p=(t-t0);
  if(k==='hook'){{const h1=el.querySelector('.h1'),h2=el.querySelector('.h2');
    h1.style.transform=`translateY(${{(1-eo(p/.45))*60}}px)`; h1.style.opacity=eo(p/.45);
    h2.style.transform=`translateY(${{(1-eo((p-.25)/.45))*60}}px)`; h2.style.opacity=eo((p-.25)/.45);
    el.querySelector('.hub').style.width=(eo((p-.6)/.6)*360)+'px';
    const sb=el.querySelector('.hsub'); sb.style.opacity=eo((p-.9)/.4);}}
  if(k==='step'){{const cap=el.querySelector('.cap'); cap.style.transform=`translateY(${{(1-eo(p/.5))*50}}px)`; cap.style.opacity=eo(p/.5);
    const w=el.querySelector('.win'), V=JSON.parse(w.dataset.v), img=w.querySelector('img'), WW=980, WH=w.offsetHeight;
    const a=eio((p-.25)/(t1-t0-.6)); const v=[0,1,2].map(i=>V[0][i]+(V[1][i]-V[0][i])*a); const sc=WW/v[2];
    img.style.transform=`translate(${{-v[0]*sc}}px,${{-v[1]*sc}}px) scale(${{sc}})`;
    const ws=.94+.06*eo(p/.55); w.style.transform=`scale(${{ws}})`; w.style.opacity=eo(p/.4);
    for(const h of w.querySelectorAll('.hl')){{const r=h.dataset.r.split(',').map(Number), q=eo((t-+h.dataset.t)/.3);
      h.style.left=((r[0]-v[0])*sc)+'px'; h.style.top=((r[1]-v[1])*sc)+'px'; h.style.width=(r[2]*sc)+'px'; h.style.height=(r[3]*sc)+'px';
      h.style.opacity=q; h.style.transform=`scale(${{1.12-.12*q}})`;}}
    for(const g of el.querySelectorAll('.tag')){{const q=eo((t-+g.dataset.t)/.35); g.style.opacity=q; g.style.transform=`translateY(${{(1-q)*30}}px) rotate(-2deg)`;}}}}
  if(k==='end'){{const e=el.querySelector('.end'); const kids=e.children;
    for(let i=0;i<kids.length;i++){{const q=eo((p-.12*i)/.45); kids[i].style.opacity=q; kids[i].style.transform=`translateY(${{(1-q)*40}}px)`;}}}}
 }}
}}
setT(0);
</script></body></html>'''
    return page

def render(name, R, frames=None):
    os.makedirs('out', exist_ok=True)
    path = os.path.abspath(f'out/{name}.html'); open(path, 'w').write(build(R))
    dur = R['scenes'][-1]['t1']
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + path); pg.wait_for_timeout(1500)
        if frames:
            for t in frames:
                pg.evaluate(f'setT({t})'); pg.screenshot(path=f'out/{name}-f{t}.jpg', type='jpeg', quality=92)
            b.close(); return
        tmp = f'out/{name}.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                               '-map', '0:v', '-map', '1:a', '-shortest', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                               '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        n = round(dur * FPS)
        for i in range(n):
            pg.evaluate(f'setT({i / FPS})')
            ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); rc = ff.wait(); b.close()
        if rc == 0: os.replace(tmp, f'out/{name}.mp4')
        print(name, 'rc', rc)

PRICE = dict(colors=dict(bg='#0F2230', grad='radial-gradient(1200px 900px at 80% 10%,#17384A 0%,#0F2230 55%,#0A1824 100%)', muted='#8FA6B5',
                         acc='#3CC3B8', accInk='#06201E', hl='#E3B65A', hlInk='#1B1405'),
  scenes=[
    dict(kind='hook', t0=0, t1=2.8, l1='Underpricing', l2='on Etsy?', sub='Check these 3 numbers.'),
    dict(kind='step', t0=2.8, t1=7.0, step='STEP 1', l1='Add up your', l2='true cost.', src=A+'pricing/d-calculator.png',
         view=[[560, 600, 1336], [576, 1000, 1300]], hl=[[5.0, [600, 1622, 1256, 116]]]),
    dict(kind='step', t0=7.0, t1=11.2, step='STEP 2', l1='Tap Etsy.', l2='The fees fill in.', src=A+'pricing/d-calculator.png',
         view=[[560, 1840, 1400], [600, 1990, 1240]], hl=[[8.0, [608, 2096, 148, 104]], [9.2, [606, 2192, 1228, 104]]]),
    dict(kind='step', t0=11.2, t1=16.2, step='STEP 3', l1='Pick a margin.', l2='Get your price.', src=A+'pricing/d-calculator.png',
         view=[[1960, 250, 840], [1960, 640, 840]], hl=[[12.1, [2006, 376, 430, 186]], [14.0, [1984, 1234, 796, 100]]],
         tags=[[14.3, 'Never sell below break-even', 150, 1480]]),
    dict(kind='end', t0=16.2, t1=20.2, product='ETSY PRICING CALCULATOR', l1='Stop guessing.', l2='Price it right.',
         chips=['No subscription', 'Works offline', 'Etsy fees in one tap']),
  ])

DEBT = dict(colors=dict(bg='#1A2438', grad='linear-gradient(175deg,#34456C 0%,#27344F 45%,#18213A 100%)', muted='#A9B6CF',
                        acc='#8CCFC2', accInk='#12202A', hl='#F2C46B', hlInk='#1B1405'),
  scenes=[
    dict(kind='hook', t0=0, t1=2.8, l1='Debt with', l2='no end in sight?', sub='Give it a date in 3 steps.'),
    dict(kind='step', t0=2.8, t1=6.8, step='STEP 1', l1='List every', l2='debt you owe.', src=A+'debt/d-debts.png',
         view=[[570, 390, 1700], [580, 840, 1180]], hl=[[5.0, [594, 1088, 704, 232]]]),
    dict(kind='step', t0=6.8, t1=10.6, step='STEP 2', l1='Pick Snowball', l2='or Avalanche.', src=A+'debt/d-plan.png',
         wy=660, wh=520, view=[[600, 440, 1360], [600, 470, 1300]], hl=[[7.7, [862, 552, 232, 88]], [8.9, [612, 644, 1292, 170]]]),
    dict(kind='step', t0=10.6, t1=14.2, step='STEP 3', l1='Set what you', l2='can pay monthly.', src=A+'debt/d-plan.png',
         wy=660, wh=520, view=[[1600, 820, 1200], [1712, 850, 1092]], hl=[[11.5, [1988, 864, 324, 110]]]),
    dict(kind='step', t0=14.2, t1=17.8, step='YOUR RESULT', l1='There’s your', l2='debt-free date.', src=A+'debt/d-home.png',
         view=[[580, 330, 1560], [600, 340, 1300]], hl=[[15.1, [618, 448, 1014, 184]]]),
    dict(kind='end', t0=17.8, t1=21.8, product='ADHD DEBT PAYOFF TRACKER', l1='Get debt free.', l2='The ADHD way.',
         chips=['Pay once, no subscription', 'Works offline', 'Try the free demo']),
  ])

if __name__ == '__main__':
    R = {'pricing': PRICE, 'debt': DEBT}[sys.argv[1]]
    fr = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
    render(sys.argv[1], R, fr)
