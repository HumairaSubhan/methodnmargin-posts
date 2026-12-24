"""Text-only reel: '2027 goals that last' — ADHD Goal Planner 2027 sample goals (Eat fruit with lunch / Build a $2,000 emergency fund / Read 12 books),
their tiny steps, if-then plans and 2-minute versions, plus the 'no streaks, 22 of the last 30 days' habit count. All from the app's sample data."""
import sys
import reelkit as K
W = K.W; head = K.head
A = '/home/claude/methodnmargin-posts/assets/'
PUR = '#2E2347'; VIO = '#6B4FD8'; LIL = '#B9A8F5'
DUR = 33.0
SC = [('hook', 0, 4.0), ('s1', 4.0, 8.8), ('s2', 8.8, 13.6), ('s3', 13.6, 18.4), ('s4', 18.4, 23.2), ('res', 23.2, 28.4), ('out', 28.4, DUR)]
GOALS = [('Eat fruit with lunch', '#E8735A'), ('Build a $2,000 emergency fund', '#3F9C8A'), ('Read 12 books', '#6B4FD8')]
def rows(t0, items, cls=''):
    return ''.join(f'<div class="gr ap {cls}" data-in="{t0+i*.35:.2f}" data-k="up"><i style="background:{GOALS[i][1]}"></i><div><small>{GOALS[i][0]}</small><b>{x}</b></div></div>' for i, x in enumerate(items))
S = {}
S['hook'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#43356A,{PUR} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#D9D1F2">Method <span style="color:{LIL}">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:520px;text-align:center;left:40px;right:40px">
 <div class="ln">{W('2027 goals',.15)}</div><div class="ln">{W('that last.',.55,'i lil')}</div></div>
<div class="ap sub1" data-in="1.6" data-k="up" style="top:840px;color:#D9D1F2">4 small rules for ADHD brains.</div>
<div class="yr ap" data-in="2.2" data-k="pop">past<b>February</b></div>'''
steps = [('s1', 'rule 1 of 4', 'FEWER GOALS', [[W('Pick 3,',4.3)],[W('not 10.',4.7,'i v1')]], 'MY GOALS · UP TO 3', [g for g, c in GOALS], 'small', 'less to juggle.'),
         ('s2', 'rule 2 of 4', 'TINY STEP', [[W('One tiny step',9.1)],[W('a day.',9.5,'i v1')]], 'TODAY’S TINY STEP', ['Pack an apple tonight', 'Move $25 to savings', 'Read 10 pages'], '', 'small enough to start.'),
         ('s3', 'rule 3 of 4', 'IF-THEN', [[W('Plan it as',13.9)],[W('if-then.',14.3,'i v1')]], 'IF-THEN PLAN', ['<em>If</em> it’s lunchtime, <em>then</em> I eat fruit first', '<em>If</em> payday comes, <em>then</em> I move $50 to savings first', '<em>If</em> I get into bed, <em>then</em> I read 10 pages before my phone'], 'ift', 'decide once, not daily.'),
         ('s4', 'rule 4 of 4', 'LOW DAY', [[W('Low day?',18.7)],[W('Do 2 minutes.',19.1,'i v1')]], 'THE 2-MINUTE VERSION', ['Eat one piece of fruit', 'Move $5', 'Read one page'], '', 'it still counts.')]
HT = {'s1': 500, 's2': 590, 's3': 640, 's4': 590}
bgs = {'s1': '#EFE9F7', 's2': '#FBEEE9', 's3': '#E7F3F0', 's4': '#F1EEF8'}
for key, lab, chip, hd, cl, items, cls, nt in steps:
    a = dict((k, x) for k, x, y in SC)[key]
    S[key] = f'''<div class="bg" style="background:{bgs[key]}"></div><div class="dots"></div>{K.top(SC, lab, chip, VIO)}
{head(hd)}
<div class="card ap" data-in="{a+1.0}" data-k="card" style="top:660px;height:{HT[key]}px"><div class="cl">{cl}</div>{rows(a+1.3, items, cls)}
 <div class="src">ADHD Goal Planner 2027 · sample data</div></div>
<div class="note ap" data-in="{a+2.8}" data-k="up" style="top:{660+HT[key]+70}px;color:{VIO}">{nt}</div>'''
# habit grid: same pattern as the app's habit card (22 of the last 30 days)
PAT = 'ffxfhfffxf' 'ffxfhxffxf' 'ffhffxfxxf'
PAT = list(PAT)
cnt = sum(1 for c in PAT if c in 'fh')
assert cnt == 22, cnt
grid = ''.join(f'<i class="ap" data-in="{24.6+i*.03:.2f}" data-k="pop" style="background:{"#2456E0" if c=="f" else ("#8FA8F0" if c=="h" else "#D8D6D0")}"></i>' for i, c in enumerate(PAT))
S['res'] = f'''<div class="bg" style="background:#F3EFE8"></div><div class="dots"></div>{K.top(SC, 'and one more thing', 'NO STREAKS', VIO)}
{head([[W('No streak',23.5)],[W('to lose.',23.9,'i v1')]])}
<div class="card ap" data-in="24.2" data-k="card" style="top:660px;height:700px"><div class="cl">HABIT · EAT FRUIT WITH LUNCH</div>
 <div class="hc"><b data-n="22" data-t="24.5">0</b><span>of the last 30 days</span></div><div class="grid">{grid}</div>
 <div class="lg2"><span><i style="background:#2456E0"></i>done</span><span><i style="background:#8FA8F0"></i>2-minute version</span></div>
 <div class="src">ADHD Goal Planner 2027 · sample data</div></div>
<div class="note ap" data-in="26.4" data-k="up" style="top:1430px;color:{VIO}">a missed day doesn’t reset it.</div>'''
S['out'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#43356A,{PUR} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#D9D1F2">Method <span style="color:{LIL}">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:280px;text-align:center;left:40px;right:40px"><div class="ln">{W('Three goals,',28.7)}</div><div class="ln">{W('one tiny step.',29.2,'i lil')}</div></div>
<div class="shot ap" data-in="29.6" data-k="card"><img src="file://{A}goal/e-today-cards.png"><span>ADHD Goal Planner 2027 · Today</span></div>
<div class="obar ap" data-in="30.8" data-k="pop" style="top:1340px"><div><small>LINK IN BIO · SHOP ON ETSY</small><b>etsy.com/shop/MethodNMargins</b></div></div>'''
CSS = K.BASECSS + f'''
.v1{{color:{VIO}}}.lil{{color:{LIL}}}
.yr{{position:absolute;left:0;right:0;margin:auto;top:980px;width:520px;text-align:center;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.2);border-radius:34px;padding:26px 0;color:#D9D1F2;font-size:34px;font-weight:700}}
.yr b{{display:block;color:#fff;font-family:D;font-style:italic;font-weight:400;font-size:110px;line-height:1.05}}
.gr{{display:flex;gap:22px;align-items:flex-start;padding:26px 0;border-bottom:2px solid #EFE8DC}}.gr:last-of-type{{border-bottom:none}}
.gr i{{width:20px;height:20px;border-radius:50%;margin-top:14px;flex:none;display:block}}
.gr small{{display:block;font-size:24px;font-weight:700;color:#8A8F98}}.gr b{{display:block;font-size:42px;font-weight:800;color:#14181F;line-height:1.2}}
.gr.small b{{font-size:44px}}.gr.small small{{display:none}}
.gr.ift b{{font-size:34px;font-weight:700;line-height:1.3}}.gr em{{font-style:normal;color:{VIO};font-weight:900}}
.hc{{display:flex;align-items:baseline;gap:18px;margin-top:18px}}.hc b{{font-weight:900;font-size:130px;letter-spacing:-.04em;color:#14181F}}.hc span{{font-size:36px;font-weight:700;color:#6A6F78}}
.grid{{display:grid;grid-template-columns:repeat(10,1fr);gap:14px;margin-top:20px}}.grid i{{display:block;aspect-ratio:1;border-radius:14px}}
.lg2{{display:flex;gap:34px;margin-top:28px;font-size:26px;font-weight:700;color:#6A6F78}}.lg2 i{{display:inline-block;width:22px;height:22px;border-radius:6px;margin-right:10px;vertical-align:-3px}}
'''
JSX = r'''
 for(const e of $$('[data-n]')){ const v=+e.dataset.n, t0=+e.dataset.t; e.textContent=Math.round(v*eo(cl((t-t0)/.9))); }
'''
SFX = [['airy', 0.1, -8], ['bubble', 2.2, -9],
       ['swoosh', 3.85, -7], ['slide', 5.0, -6], ['bubble', 5.3, -11], ['bubble', 5.65, -11], ['bubble', 6.0, -11], ['pop', 6.8, -10],
       ['swoosh', 8.65, -7], ['slide', 9.8, -6], ['bubble', 10.1, -11], ['bubble', 10.45, -11], ['bubble', 10.8, -11], ['pop', 11.6, -10],
       ['swoosh', 13.45, -7], ['slide', 14.6, -6], ['bubble', 14.9, -11], ['bubble', 15.25, -11], ['bubble', 15.6, -11], ['pop', 16.4, -10],
       ['swoosh', 18.25, -7], ['slide', 19.4, -6], ['bubble', 19.7, -11], ['bubble', 20.05, -11], ['bubble', 20.4, -11], ['pop', 21.2, -10],
       ['swoosh', 23.05, -7], ['slide', 24.2, -6], ['tick', 24.6, -12], ['chime', 26.4, -8],
       ['swoosh', 28.25, -7], ['slide', 29.6, -6], ['confirm', 30.8, -7], ['music', 0, -21]]
html = K.build(SC, S, CSS, JSX)
if __name__ == '__main__':
    K.render('goals27', html, SFX, DUR, [float(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None)
