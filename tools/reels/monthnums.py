"""Text-only reel: '4 numbers to check before January' — ADHD Budget Planner new-month check (sample: money in $4,200, set aside $1,781.99, in envelopes $1,010, not given a job yet $1,408.01)."""
import sys
import reelkit as K
W = K.W; head = K.head
A = '/home/claude/methodnmargin-posts/assets/'
GRN = '#1E3A14'; CLAY = '#B8682F'
DUR = 31.5
SC = [('hook', 0, 4.0), ('s1', 4.0, 8.4), ('s2', 8.4, 12.8), ('s3', 12.8, 17.2), ('s4', 17.2, 21.6), ('res', 21.6, 26.6), ('out', 26.6, DUR)]
TOT = 4200
SEG = [('Set aside', 1781.99, '#C98A4B'), ('In envelopes', 1010, '#3F7A4A'), ('No job yet', 1408.01, '#D9D2C3')]
def money(v): return '${:,.2f}'.format(v)
def bar(n, t):
    if n == 0:
        return f'<div class="pbar"><i data-grow="{t}" style="width:100%;background:#2F5D3A"></i></div><div class="pbl"><span>$0</span><span>$4,200 this month</span></div>'
    out = ''
    for i, (nm, v, c) in enumerate(SEG[:n]):
        out += f'<i data-grow="{t if i==n-1 else -1}" style="width:{v/TOT*100:.2f}%;background:{c if not (n==3 and i==2) else "#8A7F6B"}"></i>'
    return f'<div class="pbar">{out}</div><div class="pbl"><span>$0</span><span>$4,200 this month</span></div>'
S = {}
S['hook'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#2E5426,{GRN} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#CFE0C4">Method <span style="color:#E9A46A">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:500px;text-align:center;left:40px;right:40px">
 <div class="ln">{W('4 numbers',.15)}</div><div class="ln">{W('before January.',.55,'i clay2')}</div></div>
<div class="ap sub1" data-in="1.6" data-k="up" style="top:830px;color:#CFE0C4">Check them before the month starts.</div>
<div class="hpw">{''.join(f'<div class="hp ap" data-in="{2.0+i*.25:.2f}" data-k="pop"><b style="background:#E9A46A">{i+1}</b>{t}</div>' for i,t in enumerate(['Money in','Set aside','In envelopes','No job yet']))}</div>'''
steps = [('s1', 'number 1 of 4', 'MONEY IN', [[W('What’s',4.3)],[W('coming in?',4.6,'i c2')]], 'MONEY IN', 4200, 'everything you expect this month', 0, 'start with the real number.'),
         ('s2', 'number 2 of 4', 'SET ASIDE', [[W('What’s',8.7)],[W('set aside?',9.0,'i c2')]], 'SET ASIDE', 1781.99, 'bills, funds, goals and debts', 1, 'the must-pays come first.'),
         ('s3', 'number 3 of 4', 'ENVELOPES', [[W('What’s in',13.1)],[W('envelopes?',13.4,'i c2')]], 'IN ENVELOPES', 1010, 'everyday spending, like food and fun', 2, 'what you plan to spend.'),
         ('s4', 'number 4 of 4', 'NO JOB YET', [[W('What has',17.5)],[W('no job yet?',17.8,'i c2')]], 'NOT GIVEN A JOB YET', 1408.01, 'money with no plan', 3, 'this is the one to fix.')]
bgs = {'s1': '#E6F0DF', 's2': '#F6ECE0', 's3': '#E8F1E8', 's4': '#F1EEE7'}
for key, lab, chip, hd, cl, amt, sub, n, nt in steps:
    a = dict((k, x) for k, x, y in SC)[key]
    S[key] = f'''<div class="bg" style="background:{bgs[key]}"></div><div class="dots"></div>{K.top(SC, lab, chip, CLAY)}
{head(hd)}
<div class="card ap" data-in="{a+1.0}" data-k="card" style="top:660px;height:540px"><div class="cl">{cl}</div>
 <div class="big" style="margin-top:20px"><span data-count="{amt}" data-t="{a+1.3}">$0.00</span></div><div class="lbl">{sub}</div>
 {bar(n, a+1.4)}<div class="src">ADHD Budget Planner · sample data</div></div>
<div class="note ap" data-in="{a+2.6}" data-k="up" style="top:1270px;color:{CLAY}">{nt}</div>'''
eq = [('Money in', '$4,200.00', ''), ('Set aside', '− $1,781.99', ''), ('In envelopes', '− $1,010.00', ''), ('No job yet', '$1,408.01', 'tot')]
rows = ''.join(f'<div class="rr ap {c}" data-in="{22.9+i*.3:.1f}" data-k="up"><span>{a}</span><b>{b}</b></div>' for i, (a, b, c) in enumerate(eq))
S['res'] = f'''<div class="bg" style="background:#F3EDE4"></div><div class="dots"></div>{K.top(SC, 'the fix', 'GIVE IT A JOB', CLAY)}
{head([[W('Give every',21.9)],[W('dollar a job.',22.3,'i c2')]])}
<div class="card ap" data-in="22.6" data-k="card" style="top:660px;height:700px"><div class="cl">THE NEW-MONTH MATH</div>{rows}
 <div class="src">ADHD Budget Planner · sample data</div></div>
<div class="note ap" data-in="24.6" data-k="up" style="top:1430px;color:{CLAY}">savings, a debt, or a goal.</div>'''
S['out'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#2E5426,{GRN} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#CFE0C4">Method <span style="color:#E9A46A">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:280px;text-align:center;left:40px;right:40px"><div class="ln">{W('A new month,',26.9)}</div><div class="ln">{W('one check.',27.4,'i clay2')}</div></div>
<div class="shot ap" data-in="27.8" data-k="card"><img src="file://{A}budget/s-monthcheck.png"><span>ADHD Budget Planner · new-month check</span></div>
<div class="obar ap" data-in="29.0" data-k="pop" style="top:1340px"><div><small>LINK IN BIO · SHOP ON ETSY</small><b>etsy.com/shop/MethodNMargins</b></div></div>'''
CSS = K.BASECSS + f'''
.c2{{color:{CLAY}}}.clay2{{color:#E9A46A}}
.pbar{{display:flex;height:58px;border-radius:16px;overflow:hidden;background:#EEF0EA;margin-top:40px}}.pbar i{{display:block;height:100%}}
.pbl{{display:flex;justify-content:space-between;font-size:24px;font-weight:700;color:#8A8F98;margin-top:10px}}
.rr.tot{{border-bottom:none;color:{CLAY}}}.rr.tot b{{color:{CLAY}}}
.hpw .hp{{font-size:46px;min-width:560px}}
'''
JSX = r'''
 for(const e of $$('[data-grow]')){ const t0=+e.dataset.grow; if(t0<0) continue; const w=e.style.width; if(!e.dataset.w) e.dataset.w=w; e.style.width=(parseFloat(e.dataset.w)*eio((t-t0)/.7))+'%'; }
 for(const e of $$('[data-count]')){ const v=+e.dataset.count, t0=+e.dataset.t; e.textContent='$'+(v*eo(cl((t-t0)/.8))).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2}); }
'''
SFX = [['airy', 0.1, -8], ['bubble', 2.0, -10], ['bubble', 2.5, -11], ['bubble', 3.0, -11],
       ['swoosh', 3.85, -7], ['slide', 5.0, -6], ['pop', 6.6, -10],
       ['swoosh', 8.25, -7], ['slide', 9.4, -6], ['pop', 11.0, -10],
       ['swoosh', 12.65, -7], ['slide', 13.8, -6], ['pop', 15.4, -10],
       ['swoosh', 17.05, -7], ['slide', 18.2, -6], ['pop', 19.8, -10],
       ['swoosh', 21.45, -7], ['slide', 22.6, -6], ['chime', 23.8, -8],
       ['swoosh', 26.45, -7], ['slide', 27.8, -6], ['confirm', 29.0, -7], ['music', 0, -21]]
html = K.build(SC, S, CSS, JSX)
if __name__ == '__main__':
    K.render('monthnums', html, SFX, DUR, [float(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None)
