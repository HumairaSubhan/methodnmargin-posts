"""Style v2 (owner, 14 Dec 2026): Etsy-listing look for Pinterest pins (1000x1500) and bold IG carousels (1080x1350)."""
import os
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD=ROOT+'/tools/fonts/'; GF='/usr/share/fonts/truetype/google-fonts/'
A=ROOT+'/assets/'
FONTS=f'''@font-face{{font-family:D;src:url(file://{FD}DMSerifDisplay-Regular.ttf)}}
@font-face{{font-family:D;font-style:italic;src:url(file://{FD}DMSerifDisplay-Italic.ttf)}}
@font-face{{font-family:H;src:url(file://{FD}Caveat.ttf);font-weight:400 700}}
@font-face{{font-family:P;src:url(file://{GF}Poppins-Medium.ttf);font-weight:500}}
@font-face{{font-family:P;src:url(file://{FD}Poppins-SemiBold.ttf);font-weight:600}}
@font-face{{font-family:P;src:url(file://{GF}Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url(file://{FD}Poppins-ExtraBold.ttf);font-weight:800}}
@font-face{{font-family:P;src:url(file://{FD}Poppins-Black.ttf);font-weight:900}}
*{{box-sizing:border-box}}body{{margin:0}}.a{{position:absolute}}'''
SH='box-shadow:0 50px 80px -34px rgba(0,0,0,.55)'
BAG='<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 7h12l1 13H5z"/><path d="M9 7a3 3 0 0 1 6 0"/></svg>'

def page(body,w,h,bg):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}.c{{position:relative;width:{w}px;height:{h}px;overflow:hidden;font-family:P;background:{bg}}}</style></head><body><div class="c" id="c">{body}</div></body></html>'

def size(p): return Image.open(p).size

def shot(p,cx,cy,cw,ch,w):
    """inner cropped screenshot div of width w"""
    W,H=size(p); s=w/cw
    return f'<div style="width:{w}px;height:{round(ch*s)}px;background:url(file://{p}) no-repeat;background-size:{round(W*s)}px {round(H*s)}px;background-position:-{round(cx*s)}px -{round(cy*s)}px;border-radius:8px"></div>'

def dark_frame(p,x,y,w,cx=0,cy=0,cw=None,ch=None,rot=0,z=4,frame='#111'):
    W,H=size(p); cw=cw or W; ch=ch or H
    return f'<div class="a" style="left:{x}px;top:{y}px;z-index:{z};transform:rotate({rot}deg);background:{frame};padding:14px;border-radius:26px;{SH}">{shot(p,cx,cy,cw,ch,w)}</div>'

def browser(p,x,y,w,cx=0,cy=0,cw=None,ch=None,rot=0,z=4):
    W,H=size(p); cw=cw or W; ch=ch or H
    dots=''.join(f'<i style="width:13px;height:13px;border-radius:50%;background:{c};display:block"></i>' for c in ['#F26B5B','#F5BE4F','#62C554'])
    return f'''<div class="a" style="left:{x}px;top:{y}px;z-index:{z};transform:rotate({rot}deg);background:#fff;border-radius:22px;overflow:hidden;{SH}">
<div style="height:42px;background:#ECE8E1;display:flex;align-items:center;gap:9px;padding:0 18px">{dots}</div>{shot(p,cx,cy,cw,ch,w)}</div>'''

def polaroid(p,x,y,w,cx=0,cy=0,cw=None,ch=None,rot=-2.5,z=4,pad=22):
    W,H=size(p); cw=cw or W; ch=ch or H
    return f'<div class="a" style="left:{x}px;top:{y}px;z-index:{z};transform:rotate({rot}deg);background:#fff;padding:{pad}px {pad}px {pad+10}px;border-radius:10px;{SH}">{shot(p,cx,cy,cw,ch,w)}</div>'

def circle(x,y,d,bg,fg,top,big,bot='',rot=-10,z=8,bigfs=None):
    bigfs=bigfs or round(d*.27)
    return f'''<div class="a" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:{bg};color:{fg};z-index:{z};transform:rotate({rot}deg);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-shadow:0 26px 40px -18px rgba(0,0,0,.5)">
<div style="font-size:{round(d*.075)}px;font-weight:800;letter-spacing:.14em">{top}</div><div style="font-family:D;font-size:{bigfs}px;line-height:1">{big}</div><div style="font-size:{round(d*.07)}px;font-weight:600;opacity:.9;margin-top:4px;padding:0 {round(d*.12)}px;line-height:1.2">{bot}</div></div>'''

def pill_sticker(x,y,bg,fg,bd,small,big,rot=6,z=9,bigfs=58):
    return f'''<div class="a" style="left:{x}px;top:{y}px;z-index:{z};transform:rotate({rot}deg);background:{bg};color:{fg};border:4px solid {bd};border-radius:999px;padding:12px 34px 14px;text-align:center;box-shadow:6px 8px 0 {bd}">
<div style="font-size:17px;font-weight:800;letter-spacing:.16em">{small}</div><div style="font-weight:900;font-size:{bigfs}px;line-height:1;letter-spacing:-.02em">{big}</div></div>'''

def chips(items,y,bg,fg,fs=22,x0=0,w=None,gap=14,z=6):
    w=f'width:{w}px;' if w else 'right:0;'
    return f'<div class="a" style="left:{x0}px;{w}top:{y}px;display:flex;justify-content:center;flex-wrap:wrap;gap:{gap}px;z-index:{z}">'+''.join(f'<span style="background:{bg};color:{fg};font-size:{fs}px;font-weight:700;padding:10px 22px;border-radius:999px">{t}</span>' for t in items)+'</div>'

def shopbar(y,bg,fg,label='SHOP ON ETSY',z=9,fs=30):
    return f'''<div class="a" style="left:0;right:0;top:{y}px;display:flex;justify-content:center;z-index:{z}"><div style="display:flex;align-items:center;gap:16px;background:{bg};color:{fg};border-radius:999px;padding:16px 36px">{BAG}<div><div style="font-size:14px;font-weight:700;letter-spacing:.2em;opacity:.8">{label}</div><div style="font-size:{fs}px;font-weight:800;line-height:1.15;letter-spacing:-.01em">etsy.com/shop/MethodNMargins</div></div></div></div>'''

def render(posts,w,h,outdir=ROOT+'/posts',srcdir=ROOT+'/src'):
    from playwright.sync_api import sync_playwright
    out=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=b.new_page(device_scale_factor=2,viewport={'width':w,'height':h})
        for k,v in posts.items():
            f=f'{srcdir}/{k}.html'; open(f,'w').write(v)
            pg.goto('file://'+f); pg.wait_for_timeout(700)
            png=f'/tmp/{k}.png'; pg.locator('#c').screenshot(path=png)
            jpg=f'{outdir}/{k}.jpg'; Image.open(png).convert('RGB').save(jpg,quality=92); out.append(jpg)
        b.close()
    return out
