import asyncio, sys
sys.path.insert(0, "/home/claude/regreel")
from reg import *
GT = f"background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent"
def bub(i, who, txt):
    d = who == "d"
    return (f'<div id="{i}" style="opacity:0;align-self:{"flex-end" if d else "flex-start"};max-width:720px">'
            f'<div style="padding:18px 24px;border-radius:{"28px 28px 8px 28px" if d else "28px 28px 28px 8px"};background:{GRADH if d else "#EEF4F8"};color:{"#04263F" if d else NAVY};font-size:32px;font-weight:{700 if d else 600};line-height:1.3">{txt}</div></div>')
# ---- R14: on hold vs answered ----
NOTES = "".join(f'<span class="nt abs" style="font-size:54px;color:#9FB6CC;left:{560+i*90}px;top:60px">♪</span>' for i in range(4))
R14 = dict(name="Dynamo-AI-Reel-On-Hold", dur=14.0, events=[0.2, 1.0, 2.6, 3.4, 4.8, 6.3, 7.6, 10.6],
  html=f'''<div class="abs" style="inset:0;background:{NAVYBG}"></div>{HEADER("#FFFFFF","g14")}
<div id="h1" class="abs" style="left:84px;right:84px;top:290px;font-size:70px;font-weight:700;letter-spacing:-2px;line-height:1.08;opacity:0">"Please hold.<br>Your call is important."</div>
<div id="hc" class="abs" style="left:84px;right:84px;top:520px;opacity:0;padding:30px 34px;border-radius:34px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.14);height:250px;overflow:hidden">{NOTES}
<div style="display:flex;align-items:center;gap:22px">{tile("phone","#4C5F73")}<div><div style="font-size:34px;font-weight:700">On hold</div><div style="font-size:26px;color:#9FB6CC">Example call</div></div></div>
<div id="tm" style="font-family:'DejaVu Sans Mono',monospace;font-size:84px;font-weight:700;margin-top:14px;color:#CFE9F5">0:00</div>
<div id="hu" class="abs" style="left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center;background:rgba(11,27,46,.82);font-size:46px;font-weight:700;color:#9FB6CC;opacity:0">Caller hung up.</div></div>
<div id="h2" class="abs" style="left:84px;right:84px;top:860px;font-size:60px;font-weight:700;letter-spacing:-2px;opacity:0">Or, <span style="{GT}">Dynamo AI picks up.</span></div>
<div id="dc" class="abs" style="left:84px;right:84px;top:960px;opacity:0;padding:28px 30px;border-radius:34px;background:#fff;color:{NAVY};display:flex;flex-direction:column;gap:16px">
<div style="display:flex;align-items:center;gap:22px">{tile("phone","#1670E0")}<div style="flex:1"><div style="font-size:34px;font-weight:700">Answered · first ring</div><div style="font-size:26px;color:{SLATE}">Example call</div></div>
<span style="padding:10px 18px;border-radius:999px;font-size:26px;font-weight:700;background:{GRADH};color:#04263F">0:01</span></div>
{bub("b0","c","Do you deliver to my area?")}{bub("b1","d","Yes, we do! I'll send you the details on WhatsApp now.")}</div>
<div id="h3" class="abs" style="left:84px;right:84px;top:1480px;font-size:56px;font-weight:700;opacity:0">No hold music. Just answers.</div>''' + END.replace("__ENDLINE__", "Picked up<br>on the first ring."),
  js="""window.render=function(t){pop('h1',t,0.2);pop('hc',t,1.0,0,40);const s=Math.round(192*cl((t-1.2)/5));$('tm').textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
document.querySelectorAll('.nt').forEach((e,i)=>{const ph=((t*0.7+i*0.25)%1);e.style.transform=`translateY(${-ph*60}px)`;e.style.opacity=t<6.3?Math.sin(ph*3.14):0;});
const h=seg(t,6.3,6.6);$('hu').style.opacity=h;$('hc').style.filter=`grayscale(${h})`;
pop('h2',t,2.6,0,30);pop('dc',t,3.4,0,40);pop('b0',t,4.8,-80,0);pop('b1',t,6.0,80,0);pop('h3',t,7.6);endc(t,10.6);}""")
# ---- R15: your number is everywhere ----
PL = [("Visiting card", "card"), ("Shop board", "board"), ("Instagram ad", "ad"), ("Google listing", "pin")]
SV = {"card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M6 10h6M6 14h9"/>', "board": '<path d="M3 9h18v10H3zM5 9l2-5h10l2 5M8 13h8"/>',
      "ad": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1"/>', "pin": '<path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>'}
IT = "".join(f'''<div id="p{i}" style="opacity:0;display:flex;align-items:center;gap:24px;padding:22px 28px;border-radius:30px;background:rgba(255,255,255,.96);color:{NAVY};box-shadow:0 24px 50px -28px rgba(0,0,0,.5)">
<span style="width:80px;height:80px;border-radius:22px;background:#0B1B2E;display:flex;align-items:center;justify-content:center;flex-shrink:0"><svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#7FF3EE" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{SV[k]}</svg></span>
<div style="flex:1"><div style="font-size:36px;font-weight:700">{n}</div><div style="font-size:28px;color:{SLATE};font-family:'DejaVu Sans Mono',monospace">+91 ••••• •••••</div></div></div>''' for i, (n, k) in enumerate(PL))
R15 = dict(name="Dynamo-AI-Reel-Your-Number", dur=13.5, events=[0.2, 1.4, 2.0, 2.6, 3.2, 4.8, 6.4, 7.6, 10.2],
  html=f'''<div class="abs" style="inset:0;background:{GRAD}"></div>{HEADER("#FFFFFF","g15")}
<div id="h1" class="abs" style="left:84px;right:84px;top:290px;font-size:88px;font-weight:700;letter-spacing:-3px;line-height:1.04;opacity:0">Your number is<br>on all of these.</div>
<div id="lst" class="abs" style="left:84px;right:84px;top:540px;display:flex;flex-direction:column;gap:18px">{IT}</div>
<div id="h2" class="abs" style="left:84px;right:84px;top:1150px;font-size:80px;font-weight:700;letter-spacing:-3px;opacity:0">So who answers it?</div>
<div id="ring" class="abs" style="left:84px;right:84px;top:1290px;opacity:0;display:flex;align-items:center;gap:22px;padding:26px 30px;border-radius:32px;background:#0B1B2E">
{tile("phone","#1670E0")}<div style="flex:1"><div id="rt" style="font-size:36px;font-weight:700">Ringing…</div><div style="font-size:26px;color:#9FB6CC">Example call · 10:40 PM</div></div>
<span id="rb" style="padding:10px 18px;border-radius:999px;font-size:26px;font-weight:700;background:rgba(255,255,255,.12);color:#CFE9F5">Ring 1</span></div>
<div id="h3" class="abs" style="left:84px;right:84px;top:1490px;font-size:40px;font-weight:700;opacity:0;line-height:1.35">Answered by Dynamo AI.<br><span style="color:#0B1B2E">Details sent on WhatsApp.</span></div>''' + END.replace("__ENDLINE__", "Every call to your number,<br>answered."),
  js="""window.render=function(t){pop('h1',t,0.2);for(let i=0;i<4;i++)pop('p'+i,t,1.4+i*0.6,120,0);
const fd=seg(t,4.4,4.8);$('lst').style.opacity=1-0.55*fd;pop('h2',t,4.8);pop('ring',t,6.4,0,40);
const a=t>=7.6;$('rt').textContent=a?'Answered ✓':'Ringing…';$('rt').style.color=a?'#7FF3EE':'#fff';$('rb').style.background=a?'"""+GRADH+"""':'rgba(255,255,255,.12)';$('rb').style.color=a?'#04263F':'#CFE9F5';$('rb').textContent=a?'First ring':'Ring 1';
$('ring').style.transform+=` translateX(${!a&&t>6.6?Math.sin(t*70)*6:0}px)`;pop('h3',t,8.0,0,30);endc(t,10.2);}""")
if __name__ == "__main__":
    import json
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        async def st():
            from playwright.async_api import async_playwright
            from PIL import Image
            async with async_playwright() as p:
                b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1920}); ims = []
                for R, ts in [(R14, [1.5, 4, 6.8, 9, 12]), (R15, [2.5, 4.2, 7, 9, 12])]:
                    html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{R["html"]}<script>{JS}{R["js"]}</script></body></html>'
                    pg = await b.new_page(viewport={"width": 1080, "height": 1920}); await pg.set_content(html); await pg.wait_for_timeout(400)
                    for t in ts:
                        await pg.evaluate(f"render({t})"); await pg.screenshot(path="/tmp/r.jpg", type="jpeg"); ims.append(Image.open("/tmp/r.jpg").resize((270, 480)))
                S = Image.new("RGB", (270 * 5, 960))
                for i, im in enumerate(ims): S.paste(im, ((i % 5) * 270, (i // 5) * 480))
                S.save("/tmp/regsheet.jpg"); await b.close()
        asyncio.run(st())
    else:
        for R in [R14, R15]: asyncio.run(render(R))
