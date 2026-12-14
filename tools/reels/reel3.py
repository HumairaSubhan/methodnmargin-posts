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
    typ = ''.join(f'<div class="typ" data-a="{J(t)}" style="left:{t[2]}px;top:{t[3]}px;width:{t[4]}px;height:{t[5]}px;font-size:{t[7]}px;font-weight:{t[8]};justify-content:{"flex-end" if t[9]=="r" else "flex-start"};padding:0 {t[10]}px;background:{t[12] if len(t)>12 else '#fff'}"><span class="tt"></span><span class="caret"></span></div>' for t in R.get('typing', []))
    ovs = ''.join(f'<div class="ov" data-a="{J(o[:2]+o[6:7])}" style="left:{o[3]}px;top:{o[4]}px;width:{o[5]}px">' + (f'<img src="file://{o[2]}" style="width:100%;display:block;border-radius:40px;box-shadow:0 60px 120px -20px rgba(0,0,0,.55)">' if not o[2].startswith('<') else o[2]) + '</div>' for o in R.get('ov', []))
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
.blob{{position:absolute;border-radius:50%;filter:blur({c.get('blur',90)}px);opacity:{c.get('blobOp',.55)}}}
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
.ov{{position:absolute;z-index:8;opacity:0;transform-origin:50% 50%}}
#dim{{position:absolute;left:0;top:0;width:2880px;height:7000px;background:rgba(10,14,20,.42);z-index:7;opacity:0}}
#cur{{position:absolute;left:0;top:0;z-index:20;filter:drop-shadow(0 6px 8px rgba(0,0,0,.35));transform-origin:8px 6px;opacity:0}}
.ring{{position:absolute;z-index:11;border:9px solid {c['acc']};border-radius:50%;opacity:0}}
#tf{{position:absolute;left:0;right:0;top:0;height:690px;background:linear-gradient({c['bg']} 0,{c['bg']} 78%,{c['bg']}00 100%);z-index:30}}
#bf{{position:absolute;left:0;right:0;bottom:0;height:470px;background:linear-gradient({c['bg']}00 0,{c['bg']} 42%);z-index:30}}
#brand{{position:absolute;top:96px;left:0;right:0;text-align:center;font-size:23px;font-weight:600;letter-spacing:.42em;color:{c['muted']};z-index:40}}
#prog{{position:absolute;left:70px;right:70px;top:150px;display:flex;gap:12px;z-index:40;opacity:0}}
.seg{{flex:1;height:8px;border-radius:8px;background:{c.get('segBg','rgba(255,255,255,.18)')};overflow:hidden}}.seg i{{display:block;height:100%;width:0;background:{c['acc']}}}
.cap{{position:absolute;left:70px;right:40px;top:200px;color:{c['ink']};z-index:40;opacity:0}}
.pill{{display:inline-block;background:{c['acc']};color:{c['accInk']};font-weight:700;font-size:26px;letter-spacing:.18em;padding:10px 26px;border-radius:999px}}
.c1{{font-family:L;font-weight:700;font-size:100px;line-height:108px;letter-spacing:-.02em;margin-top:22px}}
.c2{{font-family:L;font-style:italic;font-weight:600;font-size:100px;line-height:108px;letter-spacing:-.02em;color:{c.get('c2',c['acc'])}}}
.co{{position:absolute;left:50%;top:1330px;z-index:45;background:#fff;border:3px solid {c.get('coBd','transparent')};border-radius:40px;padding:30px 54px 34px;text-align:center;opacity:0;box-shadow:0 40px 70px -30px rgba(0,0,0,.75);min-width:640px;transform-origin:50% 0}}
.col{{font-size:28px;font-weight:700;letter-spacing:.18em;color:{c['coLabel']}}}
.cov{{font-family:L;font-weight:700;line-height:1.08;color:{c['coVal']};letter-spacing:-.02em;margin-top:6px;white-space:nowrap}}
.cos{{font-size:32px;font-weight:600;color:#55606E;margin-top:4px}}
#hook{{position:absolute;left:40px;right:40px;top:600px;text-align:center;color:{c['ink']};z-index:50}}
.hw{{font-family:L;font-weight:700;font-size:{H.get('fs',138)}px;line-height:{H.get('fs',138)+10}px;letter-spacing:-.025em;display:block}}
.hw.i{{font-style:italic;font-weight:600;color:{c.get('c2',c['acc'])}}}
#hsub{{display:inline-block;margin-top:44px;background:{c.get('subBg',c['hl'])};color:{c.get('subInk',c['hlInk'])};font-size:46px;font-weight:700;padding:16px 38px;border-radius:999px}}
#end{{position:absolute;left:40px;right:40px;top:200px;text-align:center;color:{c['ink']};z-index:50}}
#end>*{{opacity:0}}
.e1{{font-family:L;font-weight:700;font-size:{E.get('fs',120)}px;line-height:{E.get('fs',120)+8}px;letter-spacing:-.025em;margin-top:30px}}
.e2{{font-family:L;font-style:italic;font-weight:600;font-size:{E.get('fs',120)}px;line-height:{E.get('fs',120)+12}px;letter-spacing:-.025em;color:{c.get('c2',c['acc'])}}}
.chips{{display:flex;justify-content:center;flex-wrap:wrap;gap:14px;margin-top:30px}}
.chip{{background:{c.get('chipBg','rgba(255,255,255,.12)')};border:2px solid {c.get('chipBd','rgba(255,255,255,.25)')};font-size:32px;font-weight:600;padding:10px 26px;border-radius:999px}}
#bar{{position:absolute;left:70px;right:70px;top:1268px;z-index:50;display:flex;align-items:center;justify-content:center;gap:26px;background:{c['acc']};color:{c['accInk']};border-radius:34px;padding:28px 36px;opacity:0}}
.bt{{font-size:27px;font-weight:600;letter-spacing:.18em}}.bu{{font-size:47px;font-weight:700}}
</style></head><body>
<div id="bg"><div class="blob" id="b1" style="width:760px;height:760px;background:{c['blob1']}"></div><div class="blob" id="b2" style="width:680px;height:680px;background:{c['blob2']}"></div></div>
<div id="stage"><div id="lap"><div class="lid"><div class="cam"></div><div class="screen"><div id="content">{imgs}{ovs}{hls}{typ}<div id="dim"></div><div class="ring" id="ring"></div><div id="cur">{CURSOR}</div></div></div></div><div class="base"><i></i></div></div></div>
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
  const fz=cl((z-1.03)/.25); $('#tf').style.opacity=fz; $('#bf').style.opacity=fz;
  // laptop entrance
  const li=back((t-C.laptop_in[0])/(C.laptop_in[1]-C.laptop_in[0]));
  $('#lap').style.transform=(t>C.laptop_in[1]+0.05)?'none':`perspective(1800px) translateY(${{(1-li)*1300}}px) rotateX(${{(1-cl(li))*38}}deg)`;
  // screens
  const sc=$$('.scr'); let cur=0; C.screens_t.forEach((st,i)=>{{if(t>=st) cur=i}});
  sc.forEach((im,i)=>{{let o=0; if(i===cur){{o=cl((t-C.screens_t[i])/.18); if(i===0)o=1;}} else if(i===cur-1){{o=1}} im.style.opacity=o; im.style.zIndex=i===cur?2:1;}});
  // overlays [t_in,t_out,dim]
  let dm=0; for(const e of $$('.ov')){{const a=JSON.parse(e.dataset.a); const q=back((t-a[0])/.35), qo=eo((t-a[1])/.2); const o=cl((t-a[0])/.12)*(1-qo); e.style.opacity=o; e.style.transform=`scale(${{(.82+.18*q)}})`; if(a[2]) dm=Math.max(dm,o);}} $('#dim').style.opacity=dm;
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
      if(cnt.type==='money') v.textContent=fmtMoney((cnt.from||0)+(cnt.to-(cnt.from||0))*(1-Math.pow(1-p,2.2)));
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

# ---------------- BUDGET (light) ----------------
BUD = dict(dur=18.6, colors=dict(bg='#F4EEDD', ink='#1B2617', muted='#5B6652', acc='#2F571B', accInk='#FFFFFF', hl='#E39A2D', hlInk='#1B1405',
                                 subBg='#B8682F', subInk='#FFFFFF', blob1='#C8E3A8', blob2='#E6DCC2', blur=0, blobOp=.75,
                                 coLabel='#2F571B', coVal='#1B2617', coBd='#E4DCC6', chipBg='rgba(47,87,27,.08)', chipBd='rgba(47,87,27,.28)', segBg='rgba(27,38,23,.12)'),
  screens=[A + 'budget/d-budget-dec.png', A + 'budget/d-today.png'], screens_t=[0, 9.0],
  hook=dict(l1='What can I spend', l2='today, really?', sub='Get one number', out=1.85, fs=112),
  laptop_in=[1.85, 2.55],
  cam=[[0] + FULL, [2.6] + FULL, [3.2] + F(1650, 640, 0, 1.75), [4.3] + F(1650, 640, 0, 1.75), [4.9] + F(2390, 1150, 0, 2.0),
       [5.4] + F(2390, 1150, 0, 2.0), [6.0] + F(1240, 1060, 0, 1.75), [8.2] + F(1240, 1060, 0, 1.75), [8.6] + F(800, 520, 0, 1.45),
       [9.1] + F(800, 520, 0, 1.45), [9.6] + F(1310, 440, 0, 2.05), [11.6] + F(1310, 440, 0, 2.05), [12.3] + F(1440, 760, 0, 1.7),
       [15.0] + F(1440, 760, 0, 1.7), [15.7, 0, 540, 974, .62], [18.6, 0, 540, 974, .64]],
  ov=[[12.35, 15.0, A + 'budget/s-afford.png', 900, 250, 1080, True]],
  typing=[],
  hl=[[3.3, 5.3, 1120, 308, 560, 170], [4.95, 5.4, 1958, 910, 872, 680], [6.2, 8.2, 548, 820, 1386, 540], [9.75, 11.6, 596, 280, 440, 150],
      [13.0, 15.0, 936, 936, 1006, 147]],
  cursor=dict(vis=[8.35, 12.6], path=[[8.35, 900, 900], [8.85, 160, 250], [9.1, 165, 255], [10.9, 1300, 900], [12.0, 975, 612], [12.6, 985, 620]]),
  clicks=[[8.9, 160, 250], [12.05, 975, 612]],
  captions=[[2.6, 5.4, 'STEP 1', 'Set bills', 'aside first.'], [5.4, 8.2, 'STEP 2', 'Envelopes for', 'everyday money.'],
            [8.2, 11.6, 'STEP 3', 'Get one number', 'for today.'], [11.6, 15.0, 'BONUS', 'Want something?', 'Ask first.']],
  callouts=[[3.45, 5.3, 'SET ASIDE FIRST', '$1,781.99', 'bills, subscriptions, sinking funds', 110, None],
            [6.3, 8.15, 'IN ENVELOPES', '$1,010', 'groceries, eating out, fun money', 110, None],
            [9.8, 11.55, 'SAFE TO SPEND TODAY', '$46.93', 'spend less today, tomorrow gets more', 120, dict(type='money', to=46.93, t0=9.85, t1=10.7)],
            [13.1, 14.95, 'CAN I AFFORD THIS?', 'Yes, it fits.', 'not sure? wait 48 hours first', 100, None]],
  progress=[[2.6, 5.4], [5.4, 8.2], [8.2, 11.6], [11.6, 15.0]], shake=[0.0, 0.42],
  end=dict(t=15.0, product='ADHD BUDGET PLANNER', l1='Know what’s safe', l2='to spend today.', chips=['Pay once', 'No subscription', 'Works offline'], fs=104),
  sfx=[['impact', 0.0, -3], ['pop', 0.42, -4], ['pop', 0.95, -8], ['whoosh', 1.75, -6], ['pop', 3.45, -5], ['whoosh', 5.3, -6], ['pop', 6.3, -5],
       ['whoosh', 8.1, -6], ['click', 8.9, 6], ['counter', 9.85, -4], ['pop', 10.72, -3], ['whoosh', 11.5, -6], ['click', 12.05, 6],
       ['pop', 12.35, -6], ['chime', 13.0, -1], ['whoosh', 14.95, -6], ['impact', 15.15, -8], ['pop', 16.0, -7], ['music', 0, -11]])

# ---------------- GOAL (light) ----------------
DONE = '<div style="width:448px;height:83px;border-radius:22px;background:#1F9D55;color:#fff;font-family:Inter;font-weight:700;font-size:34px;display:flex;align-items:center;justify-content:center;gap:12px;box-shadow:0 10px 24px -8px rgba(31,157,85,.7)">✓ Done today!</div>'
DAYS = [f'{i} of 30 days' for i in range(0, 23)]
GOAL = dict(dur=17.0, colors=dict(bg='#F1EADF', ink='#1C1C1C', muted='#6B655C', acc='#2456E0', accInk='#FFFFFF', hl='#F2A93B', hlInk='#1B1405',
                                  subBg='#D23A2E', subInk='#FFFFFF', blob1='#E3D7C2', blob2='#D9E3F8', blur=0, blobOp=.85,
                                  coLabel='#2456E0', coVal='#1C1C1C', coBd='#E2D8C6', chipBg='rgba(36,86,224,.07)', chipBd='rgba(36,86,224,.28)', segBg='rgba(28,28,28,.12)'),
  screens=[A + 'goal/d-today.png'], screens_t=[0],
  hook=dict(l1='Your 2027 goals?', l2='Make them stick.', sub='3 ADHD-friendly steps', out=1.85, fs=116),
  laptop_in=[1.85, 2.55],
  cam=[[0] + FULL, [2.6] + FULL, [3.2] + F(1700, 1330, 900, 1.3), [5.6] + F(1700, 1330, 900, 1.3), [6.2] + F(950, 1680, 1000, 2.15),
       [9.6] + F(950, 1680, 1000, 2.15), [10.2] + F(950, 1360, 1000, 2.25), [13.4] + F(950, 1360, 1000, 2.25),
       [14.1, 0, 540, 974, .62], [17.0, 0, 540, 974, .64]],
  ov=[[7.6, 99, DONE, 634, 1806, 448, False]],
  typing=[],
  hl=[[3.4, 5.6, 584, 1050, 724, 160], [3.75, 5.6, 1334, 1050, 728, 160], [4.1, 5.6, 2088, 1050, 724, 160],
      [6.3, 9.6, 626, 1500, 640, 162], [10.3, 13.4, 622, 1222, 652, 284]],
  cursor=dict(vis=[6.7, 8.6], path=[[6.7, 1250, 1500], [7.45, 860, 1850], [8.6, 870, 1860]]), clicks=[[7.55, 858, 1848]],
  captions=[[2.6, 5.6, 'STEP 1', 'Pick just', '3 goals.'], [5.6, 9.6, 'STEP 2', 'One tiny step', 'a day.'],
            [9.6, 13.4, 'STEP 3', 'Missed a day?', 'Nothing resets.']],
  callouts=[[4.45, 5.55, '3 GOALS AT A TIME', 'Extras wait on Someday', None, 70, None],
            [8.0, 9.55, 'HARD DAY?', 'A 2-minute version counts', None, 64, None],
            [10.45, 13.35, 'NO STREAKS TO BREAK', '22 of 30 days', 'totals never reset', 104, dict(type='list', list=DAYS, t0=10.5, t1=11.4)]],
  progress=[[2.6, 5.6], [5.6, 9.6], [9.6, 13.4]], shake=[0.0, 0.42],
  end=dict(t=13.4, product='ADHD GOAL PLANNER 2027', l1='One tiny step.', l2='Every day.', chips=['No streaks', 'Works offline', 'Free demo'], fs=116),
  sfx=[['impact', 0.0, -3], ['pop', 0.42, -4], ['pop', 0.95, -8], ['whoosh', 1.75, -6], ['pop', 3.4, -7], ['pop', 3.75, -7], ['pop', 4.1, -7],
       ['pop', 4.45, -4], ['whoosh', 5.5, -6], ['pop', 6.3, -7], ['click', 7.55, 6], ['chime', 7.6, -1], ['pop', 8.0, -6], ['whoosh', 9.5, -6],
       ['counter', 10.5, -4], ['pop', 11.42, -3], ['whoosh', 13.35, -6], ['impact', 13.55, -8], ['pop', 14.4, -7], ['music', 0, -11]])

# ---------------- PAYCHECK (light, navy + gold) ----------------
PAY = dict(dur=16.2, colors=dict(bg='#F6F1E6', ink='#13264A', muted='#5E6B82', acc='#13264A', accInk='#FFFFFF', c2='#B8862F', hl='#E2B85C', hlInk='#13264A',
                                 subBg='#E2B85C', subInk='#13264A', blob1='#EBDDBE', blob2='#D8E0EF', blur=0, blobOp=.85,
                                 coLabel='#B8862F', coVal='#13264A', coBd='#E6DCC6', chipBg='rgba(19,38,74,.06)', chipBd='rgba(19,38,74,.25)', segBg='rgba(19,38,74,.12)'),
  screens=[A + 'paycheck/d-paycheck.png', A + 'paycheck/d-plan.png', A + 'paycheck/d-home.png'], screens_t=[0, 6.3, 9.75],
  hook=dict(l1='Broke before', l2='payday again?', sub='Try this every payday', out=1.85, fs=130),
  laptop_in=[1.85, 2.55],
  cam=[[0] + FULL, [2.6] + FULL, [3.2] + F(1690, 1150, 0, 1.4), [5.6] + F(1690, 1150, 0, 1.4), [6.0] + F(700, 600, 0, 1.3),
       [6.45] + F(700, 600, 0, 1.3), [7.0] + F(1630, 880, 0, 1.45), [9.05] + F(1630, 880, 0, 1.45), [9.45] + F(700, 500, 0, 1.3),
       [9.85] + F(700, 500, 0, 1.3), [10.4] + F(1164, 1010, 0, 1.95), [12.6] + F(1164, 1010, 0, 1.95),
       [13.3, 0, 540, 974, .62], [16.2, 0, 540, 974, .64]],
  ov=[], typing=[[7.35, 7.95, 2366, 921, 264, 72, '90.00', 28, 500, 'r', 14, 9.75]],
  hl=[[3.4, 5.6, 610, 862, 2156, 58], [4.3, 5.6, 596, 1330, 2172, 86], [7.25, 8.0, 2346, 906, 300, 100], [8.0, 9.05, 2268, 412, 538, 276],
      [10.6, 12.6, 624, 974, 234, 88]],
  cursor=dict(vis=[5.75, 9.95], path=[[5.75, 900, 700], [6.2, 150, 495], [6.4, 155, 500], [7.2, 2500, 960], [9.3, 900, 600], [9.65, 160, 207], [9.95, 165, 212]]),
  clicks=[[6.25, 150, 495], [7.25, 2500, 958], [9.7, 160, 207]],
  captions=[[2.6, 5.6, 'STEP 1', 'Give every dollar', 'a job.'], [5.6, 9.05, 'STEP 2', 'Plan the', 'must-spends.'],
            [9.05, 12.6, 'STEP 3', 'Split the rest', 'by days left.']],
  callouts=[[4.4, 5.55, 'THIS PAYCHECK', 'Bills, plan, savings, buffer', 'what’s left is safe to spend', 62, None],
            [8.1, 9.0, 'SAFE TO SPEND', '$225.00', 'updates as you type', 120, dict(type='money', to=225.0, t0=8.15, t1=8.85)],
            [10.75, 12.55, 'YOUR DAILY AMOUNT', '$37.50 a day', '6 days to payday', 110, None]],
  progress=[[2.6, 5.6], [5.6, 9.05], [9.05, 12.6]], shake=[0.0, 0.42],
  end=dict(t=12.6, product='ADHD PAYCHECK PLANNER', l1='Know what’s', l2='safe to spend.', chips=['Pay once', 'Works offline', 'Free demo'], fs=120),
  sfx=[['impact', 0.0, -3], ['pop', 0.42, -5], ['whoosh', 1.75, -6], ['pop', 3.4, -6], ['pop', 4.4, -5], ['whoosh', 5.5, -6], ['click', 6.25, 6],
       ['click', 7.25, 6], ['typing', 7.35, 0], ['counter', 8.15, -4], ['pop', 8.87, -5], ['whoosh', 8.95, -6], ['click', 9.7, 6], ['pop', 10.6, -6],
       ['chime', 10.75, -1], ['whoosh', 12.55, -6], ['pop', 13.6, -7], ['music', 0, -12]])

# ---------------- PRICING 2: Offsite Ads (light) ----------------
PR2 = dict(dur=17.0, colors=dict(bg='#F5F0E6', ink='#0F2230', muted='#5C6670', acc='#0F2230', accInk='#FFFFFF', c2='#14A39A', hl='#E3B65A', hlInk='#0F2230',
                                 subBg='#14A39A', subInk='#FFFFFF', blob1='#D3EAE5', blob2='#EADFCB', blur=0, blobOp=.85,
                                 coLabel='#14A39A', coVal='#0F2230', coBd='#E4DCC9', chipBg='rgba(15,34,48,.06)', chipBd='rgba(15,34,48,.25)', segBg='rgba(15,34,48,.12)'),
  screens=[A + 'pricing/d-calculator.png', A + 'pricing/d-calculator-offsite.png'], screens_t=[0, 6.75],
  hook=dict(l1='Using Etsy', l2='Offsite Ads?', sub='Your price should change', out=1.85, fs=128),
  laptop_in=[1.85, 2.55],
  cam=[[0] + FULL, [2.6] + FULL, [3.2] + F(2280, 480, 0, 2.2), [5.4] + F(2280, 480, 0, 2.2), [6.0] + F(1100, 2160, 1650, 2.0),
       [8.6] + F(1100, 2160, 1650, 2.0), [9.2] + F(2280, 480, 0, 2.2), [12.2] + F(2280, 480, 0, 2.2),
       [12.9, 0, 540, 974, .62], [17.0, 0, 540, 974, .64]],
  ov=[], typing=[],
  hl=[[3.35, 5.4, 2006, 376, 430, 186], [6.85, 8.6, 748, 2098, 292, 100], [7.3, 8.6, 606, 2192, 1236, 108], [9.6, 12.2, 2006, 376, 430, 186]],
  cursor=dict(vis=[5.9, 7.6], path=[[5.9, 1400, 2400], [6.55, 895, 2150], [7.6, 905, 2160]]), clicks=[[6.6, 893, 2146]],
  captions=[[2.6, 5.4, 'STEP 1', 'Price it', 'with Etsy fees.'], [5.4, 8.6, 'STEP 2', 'Tap Etsy +', 'Offsite Ads.'], [8.6, 12.2, 'RESULT', 'Your price', 'updates.']],
  callouts=[[3.5, 5.35, 'ETSY FEES ONLY', '$20.95', 'at a 40% margin target', 120, None],
            [7.4, 8.55, 'OFFSITE ADS', '+15% ad fee', '12% for shops over $10k a year', 100, None],
            [9.7, 12.15, 'SAME 40% MARGIN TARGET', '$29.95', 'so the ad fee doesn’t eat your profit', 120, dict(type='money', **{'from': 20.95}, to=29.95, t0=9.75, t1=10.55)]],
  progress=[[2.6, 5.4], [5.4, 8.6], [8.6, 12.2]], shake=[0.0, 0.42],
  end=dict(t=12.2, product='ETSY PRICING CALCULATOR', l1='Stop guessing.', l2='Price it right.', chips=['Etsy, Shopify & Amazon fees', 'No subscription', 'Works offline'], fs=120),
  sfx=[['impact', 0.0, -3], ['pop', 0.42, -5], ['whoosh', 1.75, -6], ['pop', 3.5, -5], ['whoosh', 5.3, -6], ['click', 6.6, 6], ['pop', 7.4, -5],
       ['whoosh', 8.5, -6], ['counter', 9.75, -4], ['kaching', 10.55, -4], ['whoosh', 12.15, -6], ['pop', 13.2, -7], ['music', 0, -12]])

# ---------------- DEBT 2: real cost of a credit card purchase (light) ----------------
DB2 = dict(dur=18.2, colors=dict(bg='#EEF1F5', ink='#27344F', muted='#5E6B82', acc='#27344F', accInk='#FFFFFF', c2='#2F7D74', hl='#E9B44C', hlInk='#27344F',
                                 subBg='#2F7D74', subInk='#FFFFFF', blob1='#D2E6E1', blob2='#DCE2EF', blur=0, blobOp=.9,
                                 coLabel='#2F7D74', coVal='#27344F', coBd='#DDE3EC', chipBg='rgba(39,52,79,.06)', chipBd='rgba(39,52,79,.25)', segBg='rgba(39,52,79,.12)'),
  screens=[A + 'debt/d-whatif-cash.png', A + 'debt/d-whatif-card.png'], screens_t=[0, 6.15],

  hook=dict(l1='Buying it on', l2='a credit card?', sub='See the real price first', out=1.85, fs=126),
  laptop_in=[1.85, 2.55],
  cam=[[0] + FULL, [2.6] + FULL, [3.3] + F(1700, 1800, 800, 2.3), [14.8] + F(1700, 1800, 800, 2.3),
       [15.5, 0, 540, 974, .62], [18.2, 0, 540, 974, .64]],
  ov=[[0, 6.15, '<div style="width:640px;height:214px;background:#FFFFFF"></div>', 1376, 1804, 640, False]], typing=[[3.7, 4.25, 1436, 1730, 228, 56, '120', 30, 500, 'l', 2, 99]],
  hl=[[3.5, 5.2, 1380, 1714, 308, 88], [6.25, 8.2, 1704, 1714, 308, 88], [8.55, 12.0, 1380, 1808, 628, 214], [12.4, 14.8, 1380, 2028, 632, 80]],
  cursor=dict(vis=[5.3, 7.0], path=[[5.3, 1500, 2100], [6.0, 1860, 1760], [7.0, 1870, 1770]]), clicks=[[6.05, 1858, 1758]],
  captions=[[2.6, 5.2, 'STEP 1', 'Type in', 'the price.'], [5.2, 8.2, 'STEP 2', 'Pick how', 'you’d pay.'], [8.2, 12.0, 'STEP 3', 'See the', 'real cost.'],
            [12.0, 14.8, 'BONUS', 'Still want it?', 'Wait 48 hours.']],
  callouts=[[4.4, 5.15, 'PRICE TAG', '$120', None, 120, None],
            [8.7, 11.95, 'REAL COST WITH INTEREST', '$152.60', 'about 4 hours of work', 120, dict(type='money', **{'from': 120}, to=152.60, t0=8.75, t1=9.6)],
            [12.55, 14.75, 'THE 48-HOUR RULE', 'Wish list first', 'check back in two days', 96, None]],
  progress=[[2.6, 5.2], [5.2, 8.2], [8.2, 12.0], [12.0, 14.8]], shake=[0.0, 0.42],
  end=dict(t=14.8, product='ADHD DEBT PAYOFF TRACKER', l1='Get debt free.', l2='The ADHD way.', chips=['Pay once', 'Works offline', 'Free demo'], fs=120),
  sfx=[['impact', 0.0, -3], ['pop', 0.42, -5], ['whoosh', 1.75, -6], ['typing', 3.7, 0], ['pop', 4.4, -6], ['whoosh', 5.1, -6], ['click', 6.05, 6],
       ['whoosh', 8.1, -6], ['counter', 8.75, -4], ['impact', 9.62, -10], ['whoosh', 11.9, -6], ['pop', 12.55, -5], ['chime', 12.6, -1],
       ['whoosh', 14.75, -6], ['pop', 15.8, -7], ['music', 0, -12]])
B2=A+'budget/'

# ---------------- GOAL 2: make it smaller (light) ----------------
G=A+'goal/'
GL2 = dict(dur=16.8, colors=GOAL['colors'],
  screens=[G + 'g1-detail.png', G + 'g2-dialog.png', G + 'g3-dialog3.png', G + 'g4-after.png'], screens_t=[0, 4.6, 6.35, 11.4],
  hook=dict(l1='Goal feels', l2='too big?', sub='Don’t quit. Shrink it.', out=1.85, fs=138),
  laptop_in=[1.85, 2.55],
  cam=[[0] + FULL, [2.6] + FULL, [3.2] + F(1450, 480, 0, 1.75), [4.3] + F(1450, 480, 0, 1.75), [5.0] + F(1440, 900, 0, 1.75),
       [10.9] + F(1440, 900, 0, 1.75), [11.6] + F(1450, 480, 0, 1.75), [13.8] + F(1450, 480, 0, 1.75),
       [14.5, 0, 540, 974, .62], [16.8, 0, 540, 974, .64]],
  ov=[], typing=[],
  hl=[[3.3, 4.45, 990, 284, 610, 68], [6.5, 8.3, 852, 744, 752, 124], [8.7, 10.9, 852, 976, 1176, 120], [11.75, 13.8, 990, 284, 610, 68]],
  cursor=dict(vis=[3.9, 11.6], path=[[3.9, 1300, 900], [4.45, 1756, 644], [4.6, 1760, 648], [5.6, 1500, 1100], [6.2, 1124, 806], [6.35, 1128, 810],
                                     [10.5, 1400, 1250], [11.15, 1842, 1196], [11.6, 1846, 1200]]),
  clicks=[[4.5, 1756, 644], [6.25, 1124, 806], [11.2, 1842, 1196]],
  captions=[[2.6, 5.4, 'STEP 1', 'Open the goal.', 'Make it smaller.'], [5.4, 8.4, 'STEP 2', 'Fewer days', 'a week.'],
            [8.4, 11.0, 'STEP 3', 'Keep a 2-minute', 'version.'], [11.0, 13.8, 'RESULT', 'Same goal.', 'Easier to keep.']],
  callouts=[[3.4, 4.4, 'RIGHT NOW', '5 days a week', 'feels like too much', 110, None],
            [6.75, 8.3, 'SMALL AND STEADY', '3 days a week', 'beats big and stopped', 110, None],
            [9.0, 10.85, 'LOW-ENERGY DAY?', 'Eat one piece of fruit', 'log it as a 2-minute day', 76, None],
            [11.85, 13.75, 'SAME GOAL', '0 of 3 this week', 'your past progress stays', 104, None]],
  progress=[[2.6, 5.4], [5.4, 8.4], [8.4, 11.0], [11.0, 13.8]], shake=[0.0, 0.42],
  end=dict(t=13.8, product='ADHD GOAL PLANNER 2027', l1='Small and steady.', l2='Still progress.', chips=['No streaks', 'Works offline', 'Free demo'], fs=112),
  sfx=[['impact', 0.0, -3], ['pop', 0.42, -4], ['pop', 0.95, -8], ['whoosh', 1.75, -6], ['pop', 3.4, -6], ['click', 4.5, 6], ['whoosh', 4.65, -9],
       ['click', 6.25, 6], ['pop', 6.75, -5], ['whoosh', 8.3, -6], ['pop', 9.0, -6], ['whoosh', 10.9, -6], ['click', 11.2, 6], ['chime', 11.45, -1],
       ['pop', 11.85, -6], ['whoosh', 13.75, -6], ['impact', 13.95, -8], ['pop', 14.8, -7], ['music', 0, -12]])

# ---------------- BUDGET 2: quick log "I spent..." (light) ----------------
BD2 = dict(dur=16.4, colors=BUD['colors'],
  screens=[B2 + 'b1-today.png', B2 + 'b2-dialog.png', B2 + 'b3-filled.png', B2 + 'b4-after.png'], screens_t=[0, 4.6, 8.1, 10.4],
  hook=dict(l1='Spent it?', l2='Log it.', sub='Before you forget', out=1.85, fs=150),
  laptop_in=[1.85, 2.55],
  cam=[[0] + FULL, [2.6] + FULL, [3.2] + F(1300, 560, 0, 1.6), [4.3] + F(1300, 560, 0, 1.6), [5.0] + F(1440, 860, 0, 1.75),
       [10.2] + F(1440, 860, 0, 1.75), [10.8] + F(1300, 560, 0, 1.6), [13.4] + F(1300, 560, 0, 1.6),
       [14.1, 0, 540, 974, .62], [16.4, 0, 540, 974, .64]],
  ov=[], typing=[[5.55, 6.15, 990, 598, 920, 84, '12.50', 46, 600, 'l', 4, 8.15, '#F0E9D3']],
  hl=[[3.3, 4.4, 596, 386, 1416, 162], [5.4, 7.55, 930, 572, 1020, 139], [8.25, 10.1, 930, 770, 1020, 112], [10.95, 13.4, 596, 386, 1416, 162]],
  cursor=dict(vis=[3.9, 10.6], path=[[3.9, 1200, 1000], [4.4, 705, 714], [4.6, 709, 718], [7.2, 1500, 1100], [7.9, 1440, 826], [8.1, 1444, 830],
                                     [9.6, 1600, 1200], [10.2, 1867, 1337], [10.6, 1871, 1341]]),
  clicks=[[4.45, 705, 714], [7.95, 1440, 826], [10.25, 1867, 1337]],
  captions=[[2.6, 5.0, 'STEP 1', 'Tap', '“I spent…”'], [5.0, 7.6, 'STEP 2', 'Type', 'how much.'], [7.6, 10.0, 'STEP 3', 'Pick the', 'envelope.'],
            [10.0, 13.4, 'RESULT', 'Your number', 'updates.']],
  callouts=[[3.4, 4.35, 'SAFE TO SPEND TODAY', '$28.48', None, 120, None],
            [8.4, 9.95, 'ENVELOPE', 'Eating out', 'add a note if you want', 110, None],
            [11.0, 13.35, 'SAFE TO SPEND TODAY', '$15.98', 'Eating out updates too', 120, dict(type='money', **{'from': 28.48}, to=15.98, t0=11.05, t1=11.85)]],
  progress=[[2.6, 5.0], [5.0, 7.6], [7.6, 10.0], [10.0, 13.4]], shake=[0.0, 0.42],
  end=dict(t=13.4, product='ADHD BUDGET PLANNER', l1='Log it once.', l2='Know where you are.', chips=['Pay once', 'No subscription', 'Works offline'], fs=106),
  sfx=[['impact', 0.0, -3], ['pop', 0.42, -4], ['whoosh', 1.75, -6], ['pop', 3.4, -6], ['click', 4.45, 6], ['whoosh', 4.65, -9], ['typing', 5.55, 0],
       ['whoosh', 7.5, -6], ['click', 7.95, 6], ['pop', 8.4, -5], ['whoosh', 9.95, -6], ['click', 10.25, 6], ['counter', 11.05, -4], ['chime', 11.9, -1],
       ['whoosh', 13.35, -6], ['impact', 13.55, -8], ['pop', 14.4, -7], ['music', 0, -12]])

if __name__ == '__main__':
    R = {'budget': BUD, 'goal': GOAL, 'paycheck': PAY, 'pricing2': PR2, 'debt2': DB2, 'goal2': GL2, 'budget2': BD2}[sys.argv[1]]
    fr = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
    render(sys.argv[1], R, fr)
