"""Tue 15 Dec — Instagram 4:5 versions of the Goal editorial pin (3) and Paycheck polaroid pin (5) (owner: 3 and 5 are for insta)."""
import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from lib2 import *
W,H=1080,1350
p={}
SW=lambda c: f'<svg class="a" style="left:62px;top:358px;z-index:5" width="440" height="40" viewBox="0 0 440 40"><path d="M6 28 C 120 6, 280 6, 434 22" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/></svg>'
p['2026-12-15-ig-goal-weekly-review']=page(f'''
<div class="a" style="left:64px;top:54px;font-family:D;font-size:36px;color:#1C1C1C;z-index:6">Method <span style="color:#2456E0">&amp;</span> Margin</div>
<div class="a" style="right:64px;top:66px;font-size:15px;font-weight:800;letter-spacing:.2em;color:#2456E0;z-index:6">ADHD GOAL PLANNER 2027</div>
<div class="a" style="left:60px;top:130px;z-index:6;color:#1C1C1C">
 <div style="font-family:D;font-size:132px;line-height:.98;letter-spacing:-.02em">Review it</div>
 <div style="font-family:D;font-size:132px;line-height:1;letter-spacing:-.02em;color:#2456E0">weekly.</div></div>
{SW('#2456E0')}
<div class="a" style="left:580px;top:290px;width:440px;font-size:27px;line-height:37px;font-weight:600;color:#3D3A35;z-index:6">Goals fading? A <b style="color:#1C1C1C">2-minute</b> look back each week. No grades.</div>
{browser(A+'goal/d-review.png',330,460,900,560,160,2290,1460)}
{circle(50,880,250,'#2456E0','#fff','ONLY','2 min','once a week',rot=-10,bigfs=80)}
<div class="a" style="left:64px;top:1148px;font-family:H;font-weight:700;font-size:48px;color:#1C1C1C;z-index:6;transform:rotate(-2deg)">missed a week? any day can be day one.</div>
{shopbar(1236,'#1C1C1C','#F3EDE4','ADHD GOAL PLANNER 2027 · LINK IN BIO',fs=27)}''',W,H,'#F3EDE4')
pw=600; ph=round(946*pw/1032)
p['2026-12-15-ig-paycheck-weekly-reset']=page(f'''
<div class="a" style="left:0;right:0;top:50px;display:flex;align-items:center;justify-content:center;gap:22px;z-index:6;color:#13264A"><i style="width:90px;height:2px;background:#13264A;opacity:.4;display:block"></i><span style="font-family:D;font-size:34px">Method <span style="color:#B8862F">&amp;</span> Margin</span><i style="width:90px;height:2px;background:#13264A;opacity:.4;display:block"></i></div>
<div class="a" style="left:40px;right:40px;top:108px;text-align:center;z-index:6;color:#13264A">
 <div style="font-family:D;font-size:104px;line-height:1">A 5-minute</div>
 <div style="font-family:D;font-size:104px;line-height:1.02;color:#B8862F">money reset.</div>
 <div style="font-size:27px;line-height:37px;font-weight:600;margin-top:18px;opacity:.85">Once a week: spending, bills, safe to spend, plans, tweaks.</div></div>
{polaroid(A+'paycheck/s-reset.png',round((W-pw)/2)-22,425,pw,rot=-2.5)}
{circle(810,385,180,'#13264A','#E2B85C','SKIP','Any step','it’s your reset',rot=12,bigfs=42)}
<div class="a" style="left:40px;right:40px;top:{425+ph+70}px;text-align:center;font-family:H;font-weight:700;font-size:54px;color:#13264A;z-index:6;transform:rotate(-2deg)">pick a day. start the timer. done.</div>
{shopbar(1236,'#13264A','#F1E4C8','ADHD PAYCHECK PLANNER · LINK IN BIO',fs=27)}''',W,H,'#F1E4C8')
if __name__=='__main__': print(render(p,W,H))
