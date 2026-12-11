"""13 Dec carousel: 'Is your phone menu losing callers? 6 fixes' in the dynamoasi.com theme. 1080x1350 JPEGs."""
import json, asyncio
from playwright.async_api import async_playwright
W = json.load(open('/home/claude/dai/rt/src/word.json'))
WORD = f'<svg width="176" height="25.4" viewBox="{W["vb"]}" style="color:#f3fbff">' + ''.join(f'<path d="{p}" fill="currentColor"/>' for p in W['paths']) + '</svg>'
MARK = '''<svg width="46" height="42" viewBox="218 229 678 626"><defs><linearGradient id="mk" gradientUnits="userSpaceOnUse" x1="219" y1="230" x2="894" y2="853"><stop offset="0" stop-color="#2fe0cc"/><stop offset="1" stop-color="#2b7bff"/></linearGradient></defs><g fill="url(#mk)"><rect x="272" y="230" width="89" height="623"/><rect x="272" y="230" width="311" height="89"/><rect x="272" y="764" width="311" height="89"/><path d="M582.5 230 A311.5 311.5 0 0 1 582.5 853 L582.5 764 A222.5 222.5 0 0 0 582.5 319 Z"/><rect x="219" y="408" width="54" height="87"/><rect x="219" y="588" width="54" height="87"/><rect x="451" y="408" width="390" height="87"/><rect x="451" y="588" width="390" height="87"/></g></svg>'''
ICO = dict(
  name='<path d="M3 21h18 M5 21V8l7-5 7 5v13 M9 21v-6h6v6"/>',
  three='<path d="M4 6h16 M4 12h16 M4 18h10"/>',
  person='<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
  clock='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  back='<path d="M4 4v6h6 M5 15a8 8 0 1 0 2-8.5L4 10"/>',
  moon='<path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a7 7 0 0 0 10.5 10.5z"/>',
  check='<path d="M4 12.5l5 5L20 6.5"/>', x='<path d="M6 6l12 12 M18 6L6 18"/>',
  spark='<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>')
def ico(k, s=40, c='#04121a'): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{ICO[k]}</svg>'

CSS = '''
@font-face{font-family:Poppins;font-weight:800;src:url(poppins-latin-800-normal.woff2)}
@font-face{font-family:Poppins;font-weight:700;src:url(poppins-latin-700-normal.woff2)}
@font-face{font-family:Poppins;font-weight:600;src:url(poppins-latin-600-normal.woff2)}
@font-face{font-family:Inter;font-weight:400;src:url(inter-latin-400-normal.woff2)}
@font-face{font-family:Inter;font-weight:500;src:url(inter-latin-500-normal.woff2)}
@font-face{font-family:Inter;font-weight:600;src:url(inter-latin-600-normal.woff2)}
@font-face{font-family:Inter;font-weight:700;src:url(inter-latin-700-normal.woff2)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;overflow:hidden;background:#04080e;font-family:Inter;color:#f3fbff;position:relative}
.bg{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 40%,#0b7f8a 0%,#0b7f8a 30%,#06323c 68%,#04080e 100%)}
.dark .bg{background:radial-gradient(90% 60% at 50% 0%,#0b4f58 0%,#06323c 35%,#04080e 80%)}
.sun{position:absolute;border-radius:50%;background:radial-gradient(circle at 45% 40%,#6fe6f5 0%,#1fb7d8 40%,#138fb0 70%,rgba(19,143,176,0) 72%);box-shadow:0 0 160px 50px rgba(31,183,216,.45);opacity:.6}
.tray{position:absolute;border-radius:50%;background:radial-gradient(ellipse at 50% 40%,#20262f 0%,#0b0e13 60%,#030406 100%);box-shadow:0 0 0 2px rgba(47,214,196,.35),0 30px 80px rgba(0,0,0,.7)}
.orb{position:absolute;inset:0}
.grain{position:absolute;inset:0;opacity:.10;mix-blend-mode:overlay}
.vig{position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 45%,transparent 60%,rgba(0,0,0,.5))}
.top{position:absolute;top:56px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center;z-index:5}
.logo{display:flex;align-items:center;gap:14px}.logo b{font-family:Poppins;font-weight:800;font-size:30px;color:#2fd6c4;letter-spacing:3px}
.pg{font-size:24px;font-weight:600;color:rgba(243,251,255,.78);letter-spacing:2px}
.c{position:absolute;left:64px;right:64px;z-index:4}
.micro{font-size:22px;font-weight:700;letter-spacing:4px;color:rgba(243,251,255,.78);text-transform:uppercase}
h1{font-family:Poppins;font-weight:800;letter-spacing:-.035em;line-height:1.02;text-transform:uppercase;color:#f2fbff;
 text-shadow:0 1px 0 #0a3f45,0 2px 0 #0a3f45,0 3px 0 #0a3f45,0 4px 0 #0a3f45,0 5px 0 #0a3f45,0 6px 0 #0a3f45,0 7px 0 #0a3f45,0 8px 0 #0a3f45,0 9px 0 #0a3f45,0 10px 0 #0a3f45,0 11px 0 #0a3f45,0 12px 0 #0a3f45,0 24px 40px rgba(0,0,0,.45)}
.hl{display:inline-block;background:linear-gradient(135deg,#2fe0cc 0%,#2b7bff 100%);color:#04121a;padding:0 18px;border-radius:18px;text-shadow:none;box-shadow:0 12px 0 #0a3f45;transform:rotate(-2deg)}
.glass{background:rgba(5,10,18,.6);border:1px solid rgba(243,251,255,.16);border-radius:22px;backdrop-filter:blur(14px)}
.gi{width:84px;height:84px;border-radius:50%;background:linear-gradient(135deg,#2fe0cc 0%,#2b7bff 100%);display:flex;align-items:center;justify-content:center;box-shadow:0 0 40px rgba(47,214,196,.4)}
p.body{font-size:38px;line-height:1.38;color:rgba(243,251,255,.86);font-weight:500}
.ex{display:flex;gap:22px;align-items:flex-start;padding:28px 32px;margin-top:22px}
.ex .m{width:48px;height:48px;border-radius:50%;flex-shrink:0;display:flex;align-items:center;justify-content:center}
.ex .t{font-size:34px;line-height:1.35;font-weight:500}
.ex .l{font-size:19px;font-weight:700;letter-spacing:3px;color:rgba(243,251,255,.6);margin-bottom:6px}
.pill{display:inline-block;border-radius:99px;padding:22px 44px;font-family:Poppins;font-weight:800;font-size:36px}
.swipe{position:absolute;bottom:56px;right:64px;font-size:24px;font-weight:600;color:rgba(243,251,255,.78);letter-spacing:2px;z-index:5}
.foot{position:absolute;bottom:56px;left:64px;font-size:22px;font-weight:600;color:rgba(243,251,255,.55);z-index:5}
'''
GRAIN = '<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>'
def orbits(cy=760):
    return f'''<svg class="orb" width="1080" height="1350">{''.join(f'<ellipse cx="540" cy="{cy+dy}" rx="{rx}" ry="{ry}" fill="none" stroke="rgba(255,255,255,.2)" stroke-width="2" stroke-dasharray="6 14" transform="rotate({r} 540 {cy+dy})"/>' for dy,rx,ry,r in [(0,500,150,-8),(20,600,210,6)])}</svg>'''

def page(n, inner, dark=False, deco=''):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{'dark' if dark else ''}">
<div class="bg"></div>{deco}<div class="vig"></div>{GRAIN}
<div class="top"><div class="logo">{MARK}{WORD}<b>AI</b></div><div class="pg">{n}/8</div></div>{inner}</body></html>'''

def fix(n, k, title, body, good, bad, goodl='SAY THIS', badl='NOT THIS'):
    inner = f'''<div class="c" style="top:190px">
  <div style="display:flex;align-items:center;gap:22px"><div class="gi">{ico(k, 42)}</div><div class="micro">Fix {n-1} of 6</div></div>
  <h1 style="font-size:84px;margin-top:34px">{title}</h1>
  <p class="body" style="margin-top:34px">{body}</p>
  <div class="glass ex" style="margin-top:44px"><div class="m" style="background:linear-gradient(135deg,#2fe0cc,#2b7bff)">{ico('check', 28)}</div><div><div class="l">{goodl}</div><div class="t">{good}</div></div></div>
  {f'<div class="glass ex" style="opacity:.8"><div class="m" style="background:rgba(255,255,255,.14)">{ico("x", 26, "#f3fbff")}</div><div><div class="l">{badl}</div><div class="t" style="color:rgba(243,251,255,.7)">{bad}</div></div></div>' if bad else ''}
</div><div class="swipe" style="bottom:40px">SWIPE →</div>'''
    deco = (f'<div class="sun" style="left:690px;top:-160px;width:560px;height:560px;opacity:.3"></div>'
            f'<div class="sun" style="left:380px;top:1010px;width:320px;height:320px;opacity:.55"></div>{orbits(1190)}'
            f'<div class="tray" style="left:200px;top:1200px;width:680px;height:100px"></div>'
            f'<div style="position:absolute;left:0;right:0;top:1105px;text-align:center;font-family:Poppins;font-weight:800;font-size:150px;letter-spacing:-.04em;color:#f2fbff;z-index:3;text-shadow:'
            + ','.join(f'0 {i}px 0 #0a3f45' for i in range(1,13)) + f'">{n-1}</div>')
    return page(n, inner, dark=True, deco=deco)

menu_card = '''<div class="glass" style="position:absolute;left:250px;top:700px;width:580px;padding:34px 38px;z-index:4;box-shadow:0 40px 90px rgba(0,0,0,.6)">
 <div style="display:flex;align-items:center;gap:14px"><div style="width:14px;height:14px;border-radius:50%;background:#EB4B4B"></div><div class="micro" style="font-size:19px">Phone menu · 4:12 on hold</div></div>
 ''' + ''.join(f'<div style="display:flex;gap:20px;align-items:center;margin-top:22px;opacity:{o}"><div style="width:58px;height:58px;border-radius:50%;background:rgba(255,255,255,.16);display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:500">{k}</div><div style="font-size:30px;font-weight:500">{t}</div></div>' for k,t,o in [('1','For sales, press 1',1),('2','For service, press 2',.85),('3','For accounts, press 3',.7),('9','To repeat this menu, press 9',.55)]) + '</div>'
S = []
S.append(page(1, f'''<div class="c" style="top:200px;text-align:center"><div class="micro">Save this for your business line</div>
<h1 style="font-size:104px;margin-top:26px">Is your phone<br>menu losing<br><span class="hl">callers?</span></h1></div>{menu_card}
<div class="c" style="top:1180px;text-align:center"><span class="pill" style="background:#f3fbff;color:#04121a;font-size:30px;padding:18px 40px">6 fixes you can make today →</span></div>''',
  deco=f'<div class="sun" style="left:290px;top:560px;width:500px;height:500px"></div>{orbits(820)}<div class="tray" style="left:150px;top:1010px;width:780px;height:130px"></div>'))
S.append(fix(2, 'name', 'Say your name in <span class="hl">3 seconds</span>', 'Callers first want to know they dialled the right place. Lead with your business name, then get out of the way.',
  '"Sharma Clinic, namaste. How can we help?"', '"Welcome… thank you for calling… your call is important to us…"'))
S.append(fix(3, 'three', 'Three options, <span class="hl">max</span>', 'By the fourth option, most people have forgotten the first. Fewer choices, fewer hang-ups.',
  'Appointments · Reports · Talk to us', 'Eight options and "press 9 to repeat"'))
S.append(fix(4, 'person', '"Talk to a person" goes <span class="hl">first</span>', 'Hiding the human option at the end makes callers sit through everything else. Offer it upfront.',
  '"To speak to our team, just stay on the line."', 'A person only after 3 menus and a hold'))
S.append(fix(5, 'clock', 'Say how long they\'ll <span class="hl">wait</span>', 'An honest wait time lets callers decide. A loop of hold music with no number feels endless.',
  '"Your wait is about 2 minutes."', '"Please stay on the line" on repeat'))
S.append(fix(6, 'back', 'Call back every <span class="hl">missed</span> call', 'Someone who hung up on hold is still interested. Make the callback someone\'s job, every day.',
  'Missed and dropped calls get a callback or a WhatsApp the same day', None, goodl='MAKE IT A RULE'))
S.append(fix(7, 'moon', 'After hours? Say when you\'ll <span class="hl">call back</span>', 'A closed line with no message sends the caller to the next number on Google.',
  '"We\'re closed now. We\'re open 10 to 7 and will call you back in the morning."', 'Ringing with no answer at 9 PM'))
S.append(page(8, f'''<div class="c" style="top:200px;text-align:center"><div class="micro">Or skip the menu</div>
<h1 style="font-size:96px;margin-top:26px">Answered on<br><span class="hl">ring 1</span></h1>
<p class="body" style="margin-top:34px;font-size:36px">Dynamo AI answers your business calls 24x7 in Hindi, English and regional languages. Callers just talk: it books, answers questions and sends the details on WhatsApp.</p></div>
<div class="c" style="top:930px;display:flex;justify-content:center;gap:22px">
 <div class="glass" style="padding:24px 30px;text-align:left"><div class="micro" style="font-size:18px">Price</div><div style="font-family:Poppins;font-weight:800;font-size:44px">₹4/min</div></div>
 <div class="glass" style="padding:24px 30px;text-align:left"><div class="micro" style="font-size:18px">Free trial</div><div style="font-family:Poppins;font-weight:800;font-size:44px">10 minutes</div></div></div>
<div class="c" style="top:1110px;text-align:center"><span class="pill" style="background:#f3fbff;color:#04121a">Comment TRIAL</span>
<div style="margin-top:22px;font-size:28px;font-weight:600;color:rgba(243,251,255,.78)">Follow @dynamo.asi</div></div>''',
  deco=f'<div class="sun" style="left:340px;top:820px;width:400px;height:400px;opacity:.45"></div>{orbits(1000)}'))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport=dict(width=1080, height=1350))
        for i, h in enumerate(S, 1):
            open(f'/home/claude/dai/car/s{i}.html', 'w').write(h)
            await pg.goto(f'file:///home/claude/dai/car/s{i}.html'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'/home/claude/dai/car/Carousel-Phone-Menu-Fixes-{i}.jpg', type='jpeg', quality=92)
        await b.close()
asyncio.run(main())
print('ok')
