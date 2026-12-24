"""Text-only reel: 'Paid before the holidays?' — ADHD Paycheck Planner cash flow sample ($610 in: bills 25, planned 190, savings 150, buffer 20, left 225)."""
import sys
import reelkit as K
W = K.W; head = K.head
A = '/home/claude/methodnmargin-posts/assets/'
NAVY = '#13264A'; GOLD = '#B8862F'
DUR = 33.0
SC = [('hook', 0, 4.0), ('s1', 4.0, 8.6), ('s2', 8.6, 13.2), ('s3', 13.2, 17.8), ('s4', 17.8, 22.2), ('res', 22.2, 27.6), ('out', 27.6, DUR)]
SEG = [('Bills', 25, '#C9A465'), ('Savings', 150, '#4C9A8F'), ('Planned spending', 190, '#1F3A68'), ('Buffer', 20, '#8C96A8'), ('Left to spend', 225, '#D6DCE6')]
def bar(n, t):  # paycheck bar with first n segments shown, segment n growing at t
    out = ''
    for i, (nm, v, c) in enumerate(SEG[:n+1]):
        w = v / 610 * 100
        out += f'<i data-grow="{t if i==n else -1}" style="width:{w:.2f}%;background:{c}"></i>'
    return f'<div class="pbar">{out}</div><div class="pbl"><span>$0</span><span>$610 coming in</span></div>'
S = {}
S['hook'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#1D3157,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9D3E6">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:520px;text-align:center;left:40px;right:40px">
 <div class="ln">{W('Paid',.15)} {W('before',.4)}</div><div class="ln">{W('the holidays?',.75,'i gold')}</div></div>
<div class="ap sub1" data-in="1.7" data-k="up" style="top:840px">Make it last to the next paycheck.</div>
<div class="pc ap" data-in="2.4" data-k="pop"><small>THIS PAYCHECK</small><b>$610.00</b><span>coming in</span></div>'''
steps = [('s1', 'step 1 of 4', 'BILLS FIRST', [[W('Bills',4.3)],[W('first.',4.6,'i g1')]], 'BILLS DUE THIS PAYCHECK', 25, 'set aside the day you get paid', 0),
         ('s2', 'step 2 of 4', 'SAVINGS', [[W('Pay yourself',8.9)],[W('next.',9.3,'i g1')]], 'MOVE TO SAVINGS', 150, '25% of this paycheck', 1),
         ('s3', 'step 3 of 4', 'PLANNED', [[W('Plan the',13.5)],[W('fun stuff.',13.9,'i g1')]], 'PLANNED SPENDING', 190, '31% of this paycheck', 2),
         ('s4', 'step 4 of 4', 'BUFFER', [[W('Keep a',18.1)],[W('buffer.',18.4,'i g1')]], 'BUFFER', 20, 'for the surprise you didn’t plan', 3)]
notes = {'s1': 'before anything else.', 's2': 'before you spend.', 's3': 'gifts, food, plans.', 's4': 'small, but it saves you.'}
bgs = {'s1': '#FBF3E4', 's2': '#E7F2EF', 's3': '#E8EEFB', 's4': '#F1EFEA'}
for key, lab, chip, hd, cl, amt, sub, n in steps:
    a = dict((k, x) for k, x, y in SC)[key]
    S[key] = f'''<div class="bg" style="background:{bgs[key]}"></div><div class="dots"></div>{K.top(SC, lab, chip, SEG[n][2] if n!=4 else GOLD)}
{head(hd)}
<div class="card ap" data-in="{a+1.0}" data-k="card" style="top:660px;height:540px"><div class="cl">{cl}</div>
 <div class="big" style="margin-top:20px"><span data-count="{amt}" data-t="{a+1.3}">$0.00</span></div><div class="lbl">{sub}</div>
 {bar(n, a+1.4)}<div class="src">ADHD Paycheck Planner · sample data</div></div>
<div class="note ap" data-in="{a+2.6}" data-k="up" style="top:1270px;color:{SEG[n][2] if n not in (3,) else '#5E6878'}">{notes[key]}</div>'''
leg = ''.join(f'<div class="lgx"><i style="background:{c}"></i>{nm}<b>${v}</b></div>' for nm, v, c in SEG)
S['res'] = f'''<div class="bg" style="background:#F3EDE4"></div><div class="dots"></div>{K.top(SC, 'what’s left', 'SAFE TO PLAN', GOLD)}
{head([[W('What’s',22.5),W('left:',22.8)],[W('$225.',23.2,'i g1')]])}
<div class="card ap" data-in="23.4" data-k="card" style="top:660px;height:600px"><div class="cl">THIS PAYCHECK, EVERY DOLLAR</div>
 <div class="big" style="margin-top:14px;color:{NAVY}"><span data-count="225" data-t="23.7">$0.00</span></div><div class="lbl">left to spend · 37%</div>
 <div class="pbar" style="margin-top:34px">{''.join(f'<i data-grow="{23.9+i*.18:.2f}" style="width:{v/610*100:.2f}%;background:{c}"></i>' for i,(nm,v,c) in enumerate(SEG))}</div>
 <div class="lgsx">{leg}</div><div class="src">ADHD Paycheck Planner · sample data</div></div>'''
S['out'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#1D3157,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9D3E6">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:280px;text-align:center;left:40px;right:40px"><div class="ln">{W('Every dollar,',27.9)}</div><div class="ln">{W('one picture.',28.4,'i gold')}</div></div>
<div class="shot ap" data-in="28.8" data-k="card"><img src="file://{A}paycheck/e-cashflow.png"><span>ADHD Paycheck Planner · Cash flow</span></div>
<div class="obar ap" data-in="30.2" data-k="pop" style="top:1340px"><div><small>LINK IN BIO · SHOP ON ETSY</small><b>etsy.com/shop/MethodNMargins</b></div></div>'''
CSS = K.BASECSS + f'''
.g1{{color:{GOLD}}}
.pc{{position:absolute;left:0;right:0;margin:auto;top:960px;width:560px;text-align:center;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.2);border-radius:34px;padding:30px 0}}
.pc small{{display:block;color:#E2B85C;font-size:26px;font-weight:800;letter-spacing:.16em}}.pc b{{display:block;color:#fff;font-size:120px;font-weight:900;letter-spacing:-.04em;line-height:1.05}}.pc span{{color:#C9D3E6;font-size:34px;font-weight:700}}
.pbar{{display:flex;height:58px;border-radius:16px;overflow:hidden;background:#EEF0F3;margin-top:40px}}.pbar i{{display:block;height:100%}}
.pbl{{display:flex;justify-content:space-between;font-size:24px;font-weight:700;color:#8A8F98;margin-top:10px}}
.lgsx{{display:grid;grid-template-columns:1fr 1fr;gap:10px 30px;margin-top:26px}}.lgx{{display:flex;align-items:center;gap:12px;font-size:28px;font-weight:700;color:#3D3A35}}.lgx i{{width:22px;height:22px;border-radius:6px;display:block}}.lgx b{{margin-left:auto;color:#14181F}}
'''
JSX = r'''
 for(const e of $$('[data-grow]')){ const t0=+e.dataset.grow; if(t0<0) continue; const w=e.style.width; if(!e.dataset.w) e.dataset.w=w; e.style.width=(parseFloat(e.dataset.w)*eio((t-t0)/.7))+'%'; }
 for(const e of $$('[data-count]')){ const v=+e.dataset.count, t0=+e.dataset.t; e.textContent='$'+(v*eo(cl((t-t0)/.8))).toFixed(2); }
'''
SFX = [['airy', 0.1, -8], ['bubble', 2.4, -9],
       ['swoosh', 3.85, -7], ['slide', 5.0, -6], ['bubble', 5.4, -10], ['pop', 6.6, -10],
       ['swoosh', 8.45, -7], ['slide', 9.6, -6], ['bubble', 10.0, -10], ['pop', 11.2, -10],
       ['swoosh', 13.05, -7], ['slide', 14.2, -6], ['bubble', 14.6, -10], ['pop', 15.8, -10],
       ['swoosh', 17.65, -7], ['slide', 18.8, -6], ['bubble', 19.2, -10], ['pop', 20.4, -10],
       ['swoosh', 22.05, -7], ['slide', 23.4, -6], ['airy', 23.9, -10], ['chime', 24.8, -8],
       ['swoosh', 27.45, -7], ['slide', 28.8, -6], ['confirm', 30.2, -7], ['music', 0, -21]]
html = K.build(SC, S, CSS, JSX)
if __name__ == '__main__':
    K.render('holpay', html, SFX, DUR, [float(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None)
