"""Shared builder for text-only explainer reels (no voiceover). Uses explainer2 CSS/JS (fonts, words, cards, progress bar)."""
import os, json, subprocess
from playwright.sync_api import sync_playwright
import explainer2 as E
FPS = 30
W = E.W; head = E.head
def top(SC, lab, chip, acc, nseg=None):
    segs = ''.join(f'<div class="seg"><i data-a="{a},{b}" style="background:{acc}"></i></div>' for _, a, b in SC[1:-1])
    return f'<div class="prog">{segs}</div><div class="lab">// {lab}</div><div class="chip" style="color:{acc};border-color:{acc}">{chip}</div>'
def build(SC, S, CSS, JSX):
    sc = ''.join(f'<div class="scene" data-in="{a}" data-out="{b}">{S[n]}</div>' for n, a, b in SC)
    js = E.JS.split('// H1')[0] + JSX + '\n}\nsetT(0);'
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{E.CSS}{CSS}</style></head><body>{sc}<script>{js}</script></body></html>'
def render(name, html, SFX, DUR, frames=None, out='out8'):
    os.makedirs(out, exist_ok=True); path = os.path.abspath(f'{out}/{name}.html'); open(path, 'w').write(html)
    json.dump(SFX, open(f'{out}/{name}-sfx.json', 'w'))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1920}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + path); pg.wait_for_timeout(2000)
        if frames:
            for t in frames: pg.evaluate(f'setT({t})'); pg.screenshot(path=f'{out}/{name}-f{t}.jpg', type='jpeg', quality=88)
            b.close(); print('errors', errs); return
        tmp = f'{out}/{name}-video.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
        for i in range(round(DUR * FPS)): pg.evaluate(f'setT({i / FPS})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); rc = ff.wait(); b.close()
        if rc == 0: os.replace(tmp, f'{out}/{name}-video.mp4')
        print('video rc', rc, 'errors', errs[:3])
BASECSS = '''
.shot{position:absolute;left:60px;right:60px;top:640px;background:#fff;border-radius:26px;padding:14px;box-shadow:0 50px 90px -30px rgba(0,0,0,.7)}.shot img{width:100%;display:block;border-radius:14px}
.shot span{display:block;text-align:center;font-size:24px;font-weight:800;color:#14181F;padding:12px 0 2px}
.big{font-weight:900;font-size:150px;letter-spacing:-.05em;line-height:1;color:#14181F}
.lbl{font-size:36px;font-weight:700;color:#6A6F78;margin-top:10px}
.rr{display:flex;justify-content:space-between;align-items:baseline;padding:22px 0;border-bottom:2px solid #EFE8DC;font-size:40px;font-weight:700;color:#3D3A35}.rr b{font-size:58px;font-weight:900}
.src2{position:absolute;left:0;right:0;text-align:center;font-size:22px;font-weight:600;color:#9AA0A8}
'''
