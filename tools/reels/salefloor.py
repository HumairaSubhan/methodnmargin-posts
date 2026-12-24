"""Text-only reel: 'Running a January sale? Know your floor.' Etsy Pricing Calculator sample candle:
true cost $9.80, price $20.95 (profit $8.71), Etsy US fees 9.5% + $0.45/sale (app's 'How we got here'), break-even price $11.33, break-even discount 45.9%.
30% off = $14.67 -> fees $1.84 -> profit $3.03 ; 50% off = $10.48 -> fees $1.45 -> -$0.77."""
import sys
import reelkit as K
W = K.W; head = K.head
A = '/home/claude/methodnmargin-posts/assets/'
NAVY = '#0E2A33'; TEAL = '#1F7A6D'; RED = '#C2473A'
DUR = 30.0
SC = [('hook', 0, 4.0), ('s1', 4.0, 9.0), ('s2', 9.0, 14.0), ('s3', 14.0, 19.0), ('s4', 19.0, 24.4), ('out', 24.4, DUR)]
def card(a, title, price, fees, profit, good, strike=None):
    col = TEAL if good else RED
    pr = f'<span class="was">$20.95</span>' if strike else ''
    sign = '' if good else '−'
    return f'''<div class="card ap" data-in="{a+1.0}" data-k="card" style="top:660px;height:780px"><div class="cl">{title}</div>
 <div class="rr ap" data-in="{a+1.3}" data-k="up"><span>Selling price</span><b>{pr}${price:.2f}</b></div>
 <div class="rr ap" data-in="{a+1.7}" data-k="up"><span>True cost</span><b>−$9.80</b></div>
 <div class="rr ap" data-in="{a+2.1}" data-k="up"><span>Etsy fees</span><b>−${fees:.2f}</b></div>
 <div class="keep ap" data-in="{a+2.6}" data-k="pop" style="background:{col}"><span>{'You keep' if good else 'You lose'}</span><b>{sign}${abs(profit):.2f}</b></div>
 <div class="src">Etsy Pricing Calculator · sample candle · Etsy (US) fees</div></div>'''
S = {}
S['hook'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#164452,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9DCE0">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:520px;text-align:center;left:40px;right:40px">
 <div class="ln">{W('Running a',.15)}</div><div class="ln">{W('January sale?',.55,'i gold')}</div></div>
<div class="ap sub1" data-in="1.6" data-k="up" style="top:840px">Know your floor first.</div>
<div class="tags">{''.join(f'<span class="tg ap" data-in="{2.2+i*.25:.2f}" data-k="pop">{x}</span>' for i,x in enumerate(['20% OFF','30% OFF','50% OFF']))}</div>'''
S['s1'] = f'''<div class="bg" style="background:#F3EDE4"></div><div class="dots"></div>{K.top(SC,'the candle','FULL PRICE',TEAL)}
{head([[W('Full price:',4.3)],[W('$20.95',4.7,'i tq')]])}
{card(4.0,'ONE CANDLE · NO DISCOUNT',20.95,2.44,8.71,True)}'''
S['s2'] = f'''<div class="bg" style="background:#E7F2EF"></div><div class="dots"></div>{K.top(SC,'30% off','STILL PROFIT',TEAL)}
{head([[W('30% off?',9.3)],[W('Still profit.',9.7,'i tq')]])}
{card(9.0,'30% OFF · $14.67',14.67,1.84,3.03,True,strike=True)}'''
S['s3'] = f'''<div class="bg" style="background:#FBEDE8"></div><div class="dots"></div>{K.top(SC,'50% off','LOSING MONEY',RED)}
{head([[W('50% off?',14.3)],[W('You pay them.',14.7,'i c1')]])}
{card(14.0,'50% OFF · $10.48',10.48,1.45,-0.77,False,strike=True)}'''
S['s4'] = f'''<div class="bg" style="background:#FFF6DD"></div><div class="dots"></div>{K.top(SC,'your floor','BREAK-EVEN','#B8862F')}
{head([[W('Your floor:',19.3)],[W('$11.33',19.7,'i g1')]])}
<div class="card ap" data-in="20.0" data-k="card" style="top:660px;height:760px"><div class="cl">BREAK-EVEN · SAMPLE CANDLE</div>
 <div class="gauge"><div class="gf" id="gf"></div><div class="gm" style="left:45.9%"><b>45.9%</b><span>max discount</span></div></div>
 <div class="gl"><span>0% off</span><span>100% off</span></div>
 <div class="rr ap" data-in="21.6" data-k="up" style="margin-top:40px"><span>Break-even price</span><b>$11.33</b></div>
 <div class="rr ap" data-in="22.1" data-k="up"><span>Below this, every sale costs you</span><b style="color:{RED}">✕</b></div>
 <div class="src">Etsy Pricing Calculator · sample data</div></div>'''
S['out'] = f'''<div class="bg" style="background:radial-gradient(circle at 50% 30%,#164452,{NAVY} 70%)"></div><div class="dots" style="opacity:.10"></div>
<div class="brand" style="color:#C9DCE0">Method <span style="color:#E2B85C">&amp;</span> Margins</div>
<div class="hd" style="color:#fff;top:260px;text-align:center;left:40px;right:40px"><div class="ln">{W('Price the sale',24.7)}</div><div class="ln">{W('before you post it.',25.2,'i gold')}</div></div>
<div class="shot ap" data-in="25.6" data-k="card" style="left:250px;right:250px;top:600px"><img src="file://{A}pricing/e-result.png"><span>Etsy Pricing Calculator</span></div>
<div class="obar ap" data-in="27.0" data-k="pop" style="top:1500px"><div><small>LINK IN BIO · SHOP ON ETSY</small><b>etsy.com/shop/MethodNMargins</b></div></div>'''
CSS = K.BASECSS + f'''
.tq{{color:{TEAL}}}.g1{{color:#B8862F}}
.tags{{position:absolute;left:0;right:0;top:1000px;display:flex;gap:22px;justify-content:center}}
.tg{{background:#E2B85C;color:{NAVY};font-size:46px;font-weight:900;padding:18px 30px;border-radius:18px;transform:rotate(-4deg)}}
.was{{font-size:36px;color:#9AA0A8;text-decoration:line-through;margin-right:16px;font-weight:700}}
.keep{{margin-top:30px;border-radius:30px;padding:28px 40px;display:flex;justify-content:space-between;align-items:center;color:#fff}}
.keep span{{font-size:48px;font-weight:800}}.keep b{{font-size:104px;font-weight:900;letter-spacing:-.04em;line-height:1}}
.gauge{{position:relative;height:70px;border-radius:20px;background:linear-gradient(90deg,#CFE7E1,#F6D9D3);margin-top:170px}}
.gf{{position:absolute;left:0;top:0;bottom:0;border-radius:20px;background:{TEAL};width:0}}
.gm{{position:absolute;top:-150px;transform:translateX(-50%);text-align:center}}.gm b{{display:block;font-size:52px;font-weight:900;color:#14181F}}.gm span{{font-size:24px;font-weight:700;color:#6A6F78}}
.gm:after{{content:'';display:block;width:6px;height:120px;background:#14181F;margin:4px auto 0;border-radius:3px}}
.gl{{display:flex;justify-content:space-between;font-size:24px;font-weight:700;color:#8A8F98;margin-top:12px}}
'''
JSX = r''' $('#gf').style.width=(45.9*eio((t-20.6)/.9))+'%'; '''
SFX = [['airy', 0.1, -8], ['pop', 2.2, -9], ['pop', 2.45, -9], ['pop', 2.7, -9],
       ['swoosh', 3.85, -7], ['slide', 5.0, -6], ['bubble', 5.3, -10], ['bubble', 5.7, -10], ['bubble', 6.1, -10], ['chime', 6.6, -9],
       ['swoosh', 8.85, -7], ['slide', 10.0, -6], ['bubble', 10.3, -10], ['bubble', 10.7, -10], ['bubble', 11.1, -10], ['chime', 11.6, -9],
       ['swoosh', 13.85, -7], ['slide', 15.0, -6], ['bubble', 15.3, -10], ['bubble', 15.7, -10], ['bubble', 16.1, -10], ['pop', 16.6, -7],
       ['swoosh', 18.85, -7], ['slide', 20.0, -6], ['airy', 20.6, -10], ['bubble', 21.6, -10], ['bubble', 22.1, -10],
       ['swoosh', 24.25, -7], ['slide', 25.6, -6], ['confirm', 27.0, -7], ['music', 0, -21]]
html = K.build(SC, S, CSS, JSX)
if __name__ == '__main__':
    K.render('salefloor', html, SFX, DUR, [float(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None)
