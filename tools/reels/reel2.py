"""Reel v2: laptop mockup + camera zooms + cursor/typing + pop-out callouts + kinetic text.
usage: python3 reel2.py <pricing|debt> [frames t1,t2,...]"""
import sys, json, subprocess, os, html as H_
J=lambda x: H_.escape(json.dumps(x))
from PIL import Image
from playwright.sync_api import sync_playwright
A = '/home/claude/methodnmargin-posts/assets/'
FPS = 30
K = 900 / 2880          # source px -> screen px
SL, ST = 90, 700        # screen left/top on stage (z=1)
FY = 990                # video y where the camera focus lands

def F(sx, sy, scroll, z):
    """camera keyframe values focusing source point (sx,sy) on a screen scrolled by `scroll`."""
    return [scroll, SL + sx * K, ST + (sy - scroll) * K, z]
FULL = [0, 540, FY, 1]

FONTS = """@font-face{font-family:L;src:local('Lora Bold'),local('Lora-Bold');font-weight:700}
@font-face{font-family:L;src:local('Lora SemiBold Italic'),local('Lora-SemiBoldItalic');font-weight:600;font-style:italic}"""
BAG = '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 7h12l1 13H5L6 7z"/><path d="M9 7a3 3 0 0 1 6 0"/></svg>'
CURSOR = '<svg width="76" height="76" viewBox="0 0 24 24"><path d="M4 2.5l15 9.2-6.6 1.3 3.9 7.4-2.9 1.5-3.9-7.5L4 19z" fill="#fff" stroke="#111" stroke-width="1.4" stroke-linejoin="round"/></svg>'

def build(R):
    c = R['colors']
    imgs = ''.join(f'<img class="scr" src="file://{p}" style="position:absolute;left:0;top:0;width:2880px">' for p in R['screens'])
    hls = ''.join(f'<div class="hl" data-a="{J(h)}"></div>' for h in R.get('hl', []))
    typ = ''.join(f'<div class="typ" data-a="{J(t)}" style="left:{t[2]}px;top:{t[3]}px;width:{t[4]}px;height:{t[5]}px;font-size:{t[7]}px;font-weight:{t[8]};justify-content:{"flex-end" if t[9]=="r" else "flex-start"};padding:0 {t[10]}px"><span class="tt"></span><span class="caret"></span></div>' for t in R.get('typing', []))
    caps = ''.join(f'<div class="cap" data-a="{J(x[:2])}"><div class="pill">{x[2]}</div><div class="c1">{x[3]}</div><div class="c2">{x[4]}</div></div>' for x in R['captions'])
    cos = ''.join(f'<div class="co" data-a="{J(x)}"><div class="col">{x[2]}</div><div class="cov" style="font-size:{x[5]}px">{x[3]}</div>' + (f'<div class="cos">{x[4]}</div>' if x[4] else '') + '</div>' for x in R['callouts'])
    segs = ''.join('<div class="seg"><i></i></div>' for _ in R['progress'])
    E = R['end']
    chips = ''.join(f'<span class="chip">{x}</span>' for x in E['chips'])
    H = R['hook']
    cfg = {k: R[k] for k in ['cam', 'laptop_in', 'screens_t', 'cursor', 'clicks', 'progress', 'shake']}
    cfg.update(hook_out=H['out'], end_in=E['t'], dur=R['dur'])
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:Poppins;background:{c['bg']};position:relative}}
#bg{{position:absolute;inset:0;overflow:hidden}}
.blob{{position:absolute;border-radius:50%;filter:blur(90px);opacity:.55}}
#stage{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}}
#lap{{position:absolute;inset:0;transform-origin:540px 1300px}}
.lid{{position:absolute;left:74px;top:684px;width:932px;height:594px;background:linear-gradient(#20242D,#0C0F14);border-radius:34px 34px 10px 10px;padding:16px;box-shadow:0 0 0 3px #4A5160 inset,0 60px 90px -40px rgba(0,0,0,.8)}}
.cam{{position:absolute;left:463px;top:6px;width:6px;height:6px;border-radius:50%;background:#3B4250}}
.screen{{position:relative;width:900px;height:562px;overflow:hidden;border-radius:6px;background:#fff}}
#content{{position:absolute;left:0;top:0;width:2880px;height:7000px;transform-origin:0 0}}
.base{{position:absolute;left:14px;top:1276px;width:1052px;height:32px;background:linear-gradient(#E4E7EC,#9EA4AF);border-radius:4px 4px 30px 30px;box-shadow:0 30px 40px -20px rgba(0,0,0,.7)}}
.base i{{position:absolute;left:446px;top:0;width:160px;height:11px;background:#B7BCC6;border-radius:0 0 12px 12px}}
.hl{{position:absolute;z-index:10;border:10px solid {c['hl']};border-radius:22px;opacity:0;box-shadow:0 0 40px {c['hl']}aa}}
.typ{{position:absolute;z-index:10;background:#fff;display:flex;align-items:center;font-family:Inter;color:#14202E;opacity:0}}
.caret{{display:inline-block;width:4px;height:1.1em;background:#14202E;margin-left:3px}}
#cur{{position:absolute;left:0;top:0;z-index:20;filter:drop-shadow(0 6px 8px rgba(0,0,0,.35));transform-origin:8px 6px;opacity:0}}
.ring{{position:absolute;z-index:11;border:9px solid {c['acc']};border-radius:50%;opacity:0}}
#tf{{position:absolute;left:0;right:0;top:0;height:690px;background:linear-gradient({c['bg']} 0,{c['bg']} 78%,{c['bg']}00 100%);z-index:30}}
#bf{{position:absolute;left:0;right:0;bottom:0;height:470px;background:linear-gradient({c['bg']}00 0,{c['bg']} 42%);z-index:30}}
#brand{{position:absolute;top:96px;left:0;right:0;text-align:center;font-size:23px;font-weight:600;letter-spacing:.42em;color:{c['muted']};z-index:40}}
#prog{{position:absolute;left:70px;right:70px;top:150px;display:flex;gap:12px;z-index:40;opacity:0}}
.seg{{flex:1;height:8px;border-radius:8px;background:rgba(255,255,255,.18);overflow:hidden}}.seg i{{display:block;height:100%;width:0;background:{c['acc']}}}
.cap{{position:absolute;left:70px;right:40px;top:200px;color:#fff;z-index:40;opacity:0}}
.pill{{display:inline-block;background:{c['acc']};color:{c['accInk']};font-weight:700;font-size:26px;letter-spacing:.18em;padding:10px 26px;border-radius:999px}}
.c1{{font-family:L;font-weight:700;font-size:100px;line-height:108px;letter-spacing:-.02em;margin-top:22px}}
.c2{{font-family:L;font-style:italic;font-weight:600;font-size:100px;line-height:108px;letter-spacing:-.02em;color:{c['acc']}}}
.co{{position:absolute;left:50%;top:1330px;z-index:45;background:#fff;border-radius:40px;padding:30px 54px 34px;text-align:center;opacity:0;box-shadow:0 40px 70px -30px rgba(0,0,0,.75);min-width:640px;transform-origin:50% 0}}
.col{{font-size:28px;font-weight:700;letter-spacing:.18em;color:{c['coLabel']}}}
.cov{{font-family:L;font-weight:700;line-height:1.08;color:{c['coVal']};letter-spacing:-.02em;margin-top:6px;white-space:nowrap}}
.cos{{font-size:32px;font-weight:600;color:#55606E;margin-top:4px}}
#hook{{position:absolute;left:40px;right:40px;top:600px;text-align:center;color:#fff;z-index:50}}
.hw{{font-family:L;font-weight:700;font-size:138px;line-height:146px;letter-spacing:-.025em;display:block}}
.hw.i{{font-style:italic;font-weight:600;color:{c['acc']}}}
#hsub{{display:inline-block;margin-top:44px;background:{c['hl']};color:{c['hlInk']};font-size:46px;font-weight:700;padding:16px 38px;border-radius:999px}}
#end{{position:absolute;left:40px;right:40px;top:200px;text-align:center;color:#fff;z-index:50}}
#end>*{{opacity:0}}
.e1{{font-family:L;font-weight:700;font-size:120px;line-height:128px;letter-spacing:-.025em;margin-top:30px}}
.e2{{font-family:L;font-style:italic;font-weight:600;font-size:120px;line-height:132px;letter-spacing:-.025em;color:{c['acc']}}}
.chips{{display:flex;justify-content:center;flex-wrap:wrap;gap:14px;margin-top:30px}}
.chip{{background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.25);font-size:32px;font-weight:600;padding:10px 26px;border-radius:999px}}
#bar{{position:absolute;left:70px;right:70px;top:1268px;z-index:50;display:flex;align-items:center;justify-content:center;gap:26px;background:{c['acc']};color:{c['accInk']};border-radius:34px;padding:28px 36px;opacity:0}}
.bt{{font-size:27px;font-weight:600;letter-spacing:.18em}}.bu{{font-size:47px;font-weight:700}}
</style></head><body>
<div id="bg"><div class="blob" id="b1" style="width:760px;height:760px;background:{c['blob1']}"></div><div class="blob" id="b2" style="width:680px;height:680px;background:{c['blob2']}"></div></div>
<div id="stage"><div id="lap"><div class="lid"><div class="cam"></div><div class="screen"><div id="content">{imgs}{hls}{typ}<div class="ring" id="ring"></div><div id="cur">{CURSOR}</div></div></div></div><div class="base"><i></i></div></div></div>
<div id="tf"></div><div id="bf"></div>
<div id="brand">METHOD &amp; MARGIN</div><div id="prog">{segs}</div>{caps}{cos}
<div id="hook"><span class="hw" id="w1">{H['l1']}</span><span class="hw i" id="w2">{H['l2']}</span><div id="hsub">{H['sub']}</div></div>
<div id="end"><div class="pill">{E['product']}</div><div class="e1">{E['l1']}</div><div class="e2">{E['l2']}</div><div class="chips">{chips}</div></div>
<div id="bar"><div>{BAG}</div><div><div class="bt">LINK IN BIO · SHOP NOW</div><div class="bu">etsy.com/shop/MethodNMargins</div></div></div>
<script>
const C={json.dumps(cfg)};
const cl=x=>Math.max(0,Math.min(1,x)), eo=x=>1-Math.pow(1-cl(x),3), eio=x=>{{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}};
const back=x=>{{x=cl(x);const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)}};
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
function kf(list,t){{ // [[t, ...vals]] eased
  if(t<=list[0][0]) return list[0].slice(1);
  for(let i=0;i<list.length-1;i++){{const a=list[i],b=list[i+1]; if(t<=b[0]){{const p=eio((t-a[0])/(b[0]-a[0]||1)); return a.slice(1).map((v,j)=>v+(b[j+1]-v)*p);}}}}
  return list[list.length-1].slice(1);}}
function fmtMoney(v){{return '$'+v.toLocaleString('en-US',{{minimumFractionDigits:2,maximumFractionDigits:2}})}}
function setT(t){{
  // background blobs drift
  $('#b1').style.transform=`translate(${{-180+Math.sin(t*.5)*120}}px,${{120+Math.cos(t*.4)*140}}px)`;
  $('#b2').style.transform=`translate(${{520+Math.cos(t*.45)*140}}px,${{1150+Math.sin(t*.5)*160}}px)`;
  // shake
  let sx=0,sy=0; for(const s of C.shake){{const d=t-s; if(d>=0&&d<.35){{const a=(1-d/.35)*16; sx+=Math.sin(d*90)*a; sy+=Math.cos(d*77)*a;}}}}
  // camera
  const [scroll,cx,cy,z]=kf(C.cam,t);
  $('#stage').style.transform=`translate(${{540-cx*z+sx}}px,${{{FY}-cy*z+sy}}px) scale(${{z}})`;
  $('#content').style.transform=`scale({K}) translateY(${{-scroll}}px)`;
  // laptop entrance
  const li=back((t-C.laptop_in[0])/(C.laptop_in[1]-C.laptop_in[0]));
  $('#lap').style.transform=`perspective(1800px) translateY(${{(1-li)*1300}}px) rotateX(${{(1-cl(li))*38}}deg)`;
  // screens
  const sc=$$('.scr'); let cur=0; C.screens_t.forEach((st,i)=>{{if(t>=st) cur=i}});
  sc.forEach((im,i)=>{{let o=0; if(i===cur){{o=cl((t-C.screens_t[i])/.18); if(i===0)o=1;}} else if(i===cur-1){{o=1}} im.style.opacity=o; im.style.zIndex=i===cur?2:1;}});
  // highlights [t_on,t_off,x,y,w,h]
  for(const h of $$('.hl')){{const a=JSON.parse(h.dataset.a), q=eo((t-a[0])/.3)*(1-eo((t-a[1])/.25));
    h.style.cssText+=`;left:${{a[2]}}px;top:${{a[3]}}px;width:${{a[4]}}px;height:${{a[5]}}px;opacity:${{q}};transform:scale(${{1.15-.15*eo((t-a[0])/.3)}})`;}}
  // typing [t0,t1,x,y,w,h,text,fs,fw,align,pad,t_off]
  for(const e of $$('.typ')){{const a=JSON.parse(e.dataset.a); const on=t>=a[0]-.05&&t<a[11]; e.style.opacity=on?1:0;
    const n=Math.floor(cl((t-a[0])/(a[1]-a[0]))*a[6].length); e.querySelector('.tt').textContent=a[6].slice(0,n);
    e.querySelector('.caret').style.opacity=(t<a[1]+.3 && Math.floor(t*4)%2===0)||t<a[1]?1:0;}}
  // cursor [[t,x,y]], visible window
  const cu=$('#cur'); const [vx0,vx1]=C.cursor.vis; const cv=cl((t-vx0)/.2)*(1-cl((t-vx1)/.2)); cu.style.opacity=cv;
  const [px,py]=kf(C.cursor.path,t); let press=1; for(const k of C.clicks){{const d=t-k[0]; if(d>=0&&d<.18) press=.82;}}
  cu.style.transform=`translate(${{px-8}}px,${{py-6}}px) scale(${{press*1.25}})`;
  const rg=$('#ring'); rg.style.opacity=0; for(const k of C.clicks){{const d=t-k[0]; if(d>=0&&d<.5){{const r=40+eo(d/.5)*110; rg.style.cssText+=`;left:${{k[1]-r}}px;top:${{k[2]-r}}px;width:${{2*r}}px;height:${{2*r}}px;opacity:${{1-d/.5}}`;}}}}
  // progress
  $('#prog').style.opacity=cl((t-C.progress[0][0])/.3)*(1-cl((t-C.end_in)/.3));
  $$('.seg i').forEach((s,i)=>{{const [a,b]=C.progress[i]; s.style.width=(cl((t-a)/(b-a))*100)+'%'}});
  // captions [t_in,t_out]
  for(const e of $$('.cap')){{const [a,b]=JSON.parse(e.dataset.a); const qi=eo((t-a)/.35), qo=eo((t-b+.05)/.25);
    e.style.opacity=qi*(1-qo); e.style.transform=`translateX(${{(1-qi)*-80+qo*-60}}px)`;}}
  // callouts [t_in,t_out,label,value,sub,fs,counter]
  for(const e of $$('.co')){{const a=JSON.parse(e.dataset.a); const qi=back((t-a[0])/.45), qo=eo((t-a[1])/.25);
    e.style.opacity=cl((t-a[0])/.15)*(1-qo); e.style.transform=`translateX(-50%) scale(${{(.55+.45*qi)*(1-.2*qo)}}) rotate(${{(1-cl(qi))*-4}}deg)`;
    const cnt=a[6]; if(cnt){{const v=e.querySelector('.cov'), p=cl((t-cnt.t0)/(cnt.t1-cnt.t0)); const sb=e.querySelector('.cos'); if(sb) sb.style.opacity=cl((t-cnt.t1)/.2);
      if(cnt.type==='money') v.textContent=fmtMoney(cnt.to*(1-Math.pow(1-p,2.2)));
      if(cnt.type==='list') v.textContent=cnt.list[Math.min(cnt.list.length-1,Math.floor(Math.pow(p,.8)*cnt.list.length))];}}}}
  // hook
  const [h0]=[C.hook_out]; const hk=$('#hook'); const ho=eo((t-h0)/.35); hk.style.opacity=1-ho; hk.style.transform=`translateY(${{-ho*260}}px)`;
  const w1=back(t/.32), w2=back((t-.42)/.32); $('#w1').style.transform=`scale(${{1.9-.9*w1}})`; $('#w1').style.opacity=cl(t/.08);
  $('#w2').style.transform=`scale(${{1.9-.9*w2}})`; $('#w2').style.opacity=cl((t-.42)/.08);
  const hs=back((t-.95)/.4); $('#hsub').style.transform=`scale(${{hs}}) rotate(-2deg)`; $('#hsub').style.opacity=cl((t-.95)/.1);
  // end
  const ek=[...$('#end').children]; ek.forEach((e,i)=>{{const q=back((t-C.end_in-.1-.13*i)/.45); e.style.opacity=cl((t-C.end_in-.1-.13*i)/.15); e.style.transform=`translateY(${{(1-q)*60}}px) scale(${{.85+.15*q}})`;}});
  const bq=back((t-C.end_in-1.0)/.45); $('#bar').style.opacity=cl((t-C.end_in-1.0)/.12); $('#bar').style.transform=`scale(${{.6+.4*bq}})`;
}}
setT(0);
</script></body></html>'''

def render(name, R, frames=None):
    os.makedirs('out2', exist_ok=True)
    path = os.path.abspath(f'out2/{name}.html'); open(path, 'w').write(build(R))
    json.dump(R['sfx'], open(f'out2/{name}-sfx.json', 'w'))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + path); pg.wait_for_timeout(2000)
        if frames:
            for t in frames:
                pg.evaluate(f'setT({t})'); pg.screenshot(path=f'out2/{name}-f{t}.jpg', type='jpeg', quality=92)
            b.close(); return
        tmp = f'out2/{name}-video.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
        for i in range(round(R['dur'] * FPS)):
            pg.evaluate(f'setT({i / FPS})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); rc = ff.wait(); b.close()
        if rc == 0: os.replace(tmp, f'out2/{name}-video.mp4')
        print(name, 'video rc', rc)

# ---------------- PRICING ----------------
PRICE = dict(dur=17.0, colors=dict(bg='#0F2230', muted='#8FA6B5', acc='#3CC3B8', accInk='#06201E', hl='#F2C14E', hlInk='#1B1405',
                                   blob1='#1E5F6B', blob2='#2B3F7A', coLabel='#14A39A', coVal='#0F2230'),
  screens=[A + 'pricing/d-calculator.png'], screens_t=[0],
  hook=dict(l1='Underpricing', l2='on Etsy?', sub='Fix it in 3 steps', out=1.85),
  laptop_in=[1.85, 2.55],
  cam=[[0] + FULL, [2.6] + FULL, [3.25] + F(1180, 740, 0, 2.3), [4.25] + F(1180, 740, 0, 2.3), [4.9] + F(1220, 1690, 640, 2.3),
       [5.95] + F(1220, 1690, 640, 2.3), [6.6] + F(1240, 2250, 1720, 2.2), [8.85] + F(1240, 2250, 1720, 2.2),
       [9.5] + F(2330, 700, 0, 2.25), [11.6] + F(2330, 700, 0, 2.25), [12.2] + F(2330, 1150, 0, 2.25),
       [13.4] + F(2330, 1150, 0, 2.25), [14.1, 0, 540, 974, .62], [17.0, 0, 540, 974, .64]],
  typing=[[3.4, 4.05, 1620, 704, 200, 72, '4.20', 34, 500, 'r', 16, 99]],
  hl=[[3.35, 4.6, 1556, 688, 286, 106], [4.95, 5.95, 600, 1622, 1256, 116], [7.3, 8.85, 610, 2094, 150, 108],
      [7.7, 8.85, 606, 2192, 1236, 104], [10.3, 11.6, 2006, 376, 430, 186], [12.25, 13.4, 1984, 1234, 796, 100]],
  cursor=dict(vis=[6.55, 8.0], path=[[6.55, 1750, 2480], [7.15, 690, 2160], [8.0, 700, 2170]]), clicks=[[7.2, 684, 2148]],
  captions=[[2.6, 5.95, 'STEP 1', 'Add up your', 'true cost.'], [5.95, 8.85, 'STEP 2', 'Tap Etsy.', 'Fees fill in.'],
            [8.85, 13.4, 'STEP 3', 'Pick a margin.', 'Get your price.']],
  callouts=[[5.0, 5.9, 'TRUE COST PER UNIT', '$9.80', 'materials, packaging, labor, overhead', 110, None],
            [7.75, 8.8, 'ETSY FEES', 'Filled in for you', 'preset rates you can edit', 80, None],
            [9.65, 12.1, 'RECOMMENDED PRICE', '$20.95', 'at a 40% margin target', 120, dict(type='money', to=20.95, t0=9.7, t1=10.6)],
            [12.3, 13.35, 'BREAK-EVEN PRICE', '$11.33', 'Never sell below this.', 120, None]],
  progress=[[2.6, 5.95], [5.95, 8.85], [8.85, 13.4]], shake=[0.0, 0.42, 10.62],
  end=dict(t=13.4, product='ETSY PRICING CALCULATOR', l1='Stop guessing.', l2='Price it right.', chips=['No subscription', 'Works offline', 'Etsy fees in one tap']),
  sfx=[['impact', 0.0, -3], ['pop', 0.42, -4], ['pop', 0.95, -8], ['whoosh', 1.75, -6], ['typing', 3.4, 0], ['pop', 5.0, -5],
       ['whoosh', 5.85, -6], ['click', 7.2, 3], ['pop', 7.75, -6], ['whoosh', 8.75, -6], ['counter', 9.7, -8], ['kaching', 10.6, -4],
       ['pop', 12.3, -5], ['whoosh', 13.35, -6], ['impact', 13.55, -8], ['pop', 14.4, -7], ['music', 0, -11]])

# ---------------- DEBT ----------------
MONTHS = [f'{m} {y}' for y in (2026, 2027, 2028) for m in ['January','February','March','April','May','June','July','August','September','October','November','December']][11:]
DEBT = dict(dur=18.4, colors=dict(bg='#1D2840', muted='#A9B6CF', acc='#8CCFC2', accInk='#12202A', hl='#F2C46B', hlInk='#1B1405',
                                  blob1='#3B5A8C', blob2='#2D6B66', coLabel='#2F7D74', coVal='#1D2840'),
  screens=[A + 'debt/d-debts.png', A + 'debt/d-plan.png', A + 'debt/d-home.png'], screens_t=[0, 5.6, 12.0],
  hook=dict(l1='Debt with', l2='no end in sight?', sub='Give it a date', out=1.85),
  laptop_in=[1.85, 2.55],
  cam=[[0] + FULL, [2.6] + FULL, [3.25] + F(950, 1180, 0, 2.3), [4.7] + F(950, 1180, 0, 2.3), [5.15] + F(700, 560, 0, 1.55),
       [5.75] + F(700, 560, 0, 1.55), [6.3] + F(1150, 650, 0, 2.3), [8.2] + F(1150, 650, 0, 2.3), [8.8] + F(2160, 930, 0, 2.4),
       [11.2] + F(2160, 930, 0, 2.4), [11.6] + F(800, 520, 0, 1.5), [12.1] + F(800, 520, 0, 1.5), [12.7] + F(1100, 520, 0, 2.05),
       [14.8] + F(1100, 520, 0, 2.05), [15.5, 0, 540, 974, .62], [18.4, 0, 540, 974, .64]],
  typing=[[9.2, 9.85, 2058, 884, 236, 70, '1850', 37, 700, 'l', 6, 99]],
  hl=[[3.45, 4.7, 594, 1088, 704, 232], [6.85, 8.2, 864, 552, 228, 88], [7.0, 8.2, 612, 644, 1292, 170],
      [9.1, 11.2, 1994, 868, 316, 102], [13.75, 14.8, 618, 448, 1014, 184]],
  cursor=dict(vis=[5.0, 12.4], path=[[5.0, 900, 900], [5.5, 250, 455], [5.75, 255, 460], [6.2, 600, 700], [6.7, 980, 600],
                                       [8.5, 1300, 1000], [9.0, 2140, 922], [11.3, 1600, 700], [11.9, 230, 284], [12.4, 240, 290]]),
  clicks=[[5.55, 250, 455], [6.75, 980, 600], [9.05, 2140, 922], [11.95, 230, 284]],
  captions=[[2.6, 4.7, 'STEP 1', 'List every', 'debt you owe.'], [4.7, 8.2, 'STEP 2', 'Pick Snowball', 'or Avalanche.'],
            [8.2, 11.2, 'STEP 3', 'Set what you', 'can pay monthly.'], [11.2, 14.8, 'YOUR RESULT', 'There’s your', 'debt-free date.']],
  callouts=[[3.5, 4.65, 'FOR EACH DEBT', 'Balance · APR · Min', None, 78, None],
            [7.05, 8.15, 'SNOWBALL', 'Smallest first', 'quick wins keep you going', 96, None],
            [10.0, 11.15, 'MONTHLY BUDGET', '$1,850', 'all debt payments together', 120, None],
            [12.8, 14.75, 'DEBT FREE IN', 'December 2028', '2 years 1 month from now', 104, dict(type='list', list=MONTHS, t0=12.85, t1=13.75)]],
  progress=[[2.6, 4.7], [4.7, 8.2], [8.2, 11.2], [11.2, 14.8]], shake=[0.0, 0.42, 13.78],
  end=dict(t=14.8, product='ADHD DEBT PAYOFF TRACKER', l1='Get debt free.', l2='The ADHD way.', chips=['Pay once', 'Works offline', 'Free demo']),
  sfx=[['impact', 0.0, -3], ['pop', 0.42, -4], ['pop', 0.95, -8], ['whoosh', 1.75, -6], ['pop', 3.5, -5], ['whoosh', 4.6, -6],
       ['click', 5.55, 3], ['click', 6.75, 3], ['pop', 7.05, -6], ['whoosh', 8.1, -6], ['click', 9.05, 3], ['typing', 9.2, 0],
       ['pop', 10.0, -5], ['whoosh', 11.1, -6], ['click', 11.95, 3], ['counter', 12.85, -8], ['chime', 13.75, -5],
       ['whoosh', 14.75, -6], ['impact', 14.95, -8], ['pop', 15.8, -7], ['music', 0, -11]])

if __name__ == '__main__':
    R = {'pricing': PRICE, 'debt': DEBT}[sys.argv[1]]
    fr = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
    render(sys.argv[1], R, fr)
