import asyncio, sys
sys.path.insert(0, "/home/claude/regreel")
from reg import *
def bub(i, who, txt):
    d = who == "d"
    return (f'<div id="{i}" style="opacity:0;align-self:{"flex-end" if d else "flex-start"};max-width:800px">'
            f'<div style="font-size:24px;font-weight:600;color:{"#7FF3EE" if d else "#9FB6CC"};margin:0 14px 6px;text-align:{"right" if d else "left"}">{"Dynamo AI" if d else "Caller"}</div>'
            f'<div style="padding:22px 28px;border-radius:{"32px 32px 10px 32px" if d else "32px 32px 32px 10px"};background:{GRADH if d else "rgba(255,255,255,.12)"};color:{"#04263F" if d else "#fff"};font-size:36px;font-weight:{700 if d else 600};line-height:1.3">{txt}</div></div>')
GT = f"background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent"
# ---- R12: voicemail vs Dynamo AI ----
WAVE = "".join(f'<span class="wv" style="width:14px;border-radius:7px;background:#9FB6CC;height:20px"></span>' for _ in range(22))
R12 = dict(name="Dynamo-AI-Reel-Voicemail", dur=14.0, events=[0.2, 1.3, 2.3, 3.8, 5.3, 6.3, 7.3, 8.7, 11.2],
  html=f'''<div class="abs" style="inset:0;background:{NAVYBG}"></div>{HEADER("#FFFFFF","g12")}
<div id="h1" class="abs" style="left:84px;right:84px;top:300px;font-size:76px;font-weight:700;letter-spacing:-3px;line-height:1.08;opacity:0">"Please leave a message<br>after the beep."</div>
<div id="vm" class="abs" style="left:84px;right:84px;top:600px;opacity:0;padding:30px 34px;border-radius:34px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.14)">
<div style="display:flex;align-items:center;gap:22px">{tile("phone","#4C5F73")}<div style="flex:1"><div style="font-size:34px;font-weight:700">Incoming call · 9:15 PM</div><div style="font-size:26px;color:#9FB6CC">Example call</div></div>
<span id="vst" style="padding:10px 18px;border-radius:999px;font-size:24px;font-weight:700;background:rgba(255,255,255,.12);color:#CFE9F5">Ringing</span></div>
<div id="wave" style="display:flex;align-items:center;gap:10px;height:120px;margin-top:20px;opacity:0">{WAVE}</div>
<div id="hang" style="font-size:38px;font-weight:700;color:#9FB6CC;opacity:0">Caller hung up. No message left.</div></div>
<div id="h2" class="abs" style="left:84px;right:84px;top:1050px;font-size:64px;font-weight:700;letter-spacing:-2px;opacity:0">Or, <span style="{GT}">Dynamo AI answers.</span></div>
<div id="dc" class="abs" style="left:84px;right:84px;top:1180px;opacity:0;display:flex;align-items:center;gap:22px;padding:24px 30px;border-radius:32px;background:#fff;color:{NAVY}">
{tile("phone","#1670E0")}<div style="flex:1"><div style="font-size:34px;font-weight:700">Incoming call · 9:15 PM</div><div style="font-size:26px;color:{SLATE}">Example call</div></div>
<span style="padding:10px 18px;border-radius:999px;font-size:24px;font-weight:700;background:{GRADH};color:#04263F">First ring ✓</span></div>
<div class="abs" style="left:84px;right:84px;top:1360px;display:flex;flex-direction:column;gap:16px">
{bub("b0","c","Do you have delivery on Sunday?")}
{bub("b1","d","Yes! I'll send you the details on WhatsApp right now.")}</div>''' + END.replace("__ENDLINE__", "No beep.<br>Just an answer."),
  js="""window.render=function(t){pop('h1',t,0.2);pop('vm',t,1.3,0,40);const v=$('vst');v.textContent=t>=2.3?'Voicemail':'Ringing';
$('wave').style.opacity=t>=2.3&&t<3.8?1:0;document.querySelectorAll('.wv').forEach((e,i)=>{e.style.height=(t>=2.3&&t<2.6?90:20+Math.abs(Math.sin(t*8+i*0.7))*(t<3.8?30:0))+'px';e.style.background=t>=2.3&&t<2.6?'#7FF3EE':'#9FB6CC';});
const h=seg(t,3.8,4.1);$('hang').style.opacity=h;$('vm').style.filter=`grayscale(${h}) brightness(${1-0.35*seg(t,4.6,5.2)})`;
pop('h2',t,5.3,0,40);pop('dc',t,6.3,0,40);pop('b0',t,7.3,-80,0);pop('b1',t,8.7,80,0);endc(t,11.2);}""")
# ---- R13: real estate listing, calls through the night ----
CALLS = [("10:15 PM", "Is the 3 BHK still available?"), ("11:40 PM", "Kal site visit ho sakti hai?"), ("7:05 AM", "What's the price, and is parking included?")]
CH = "".join(f'''<div id="r{i}" style="opacity:0;padding:22px 26px;border-radius:28px;background:rgba(255,255,255,.96);color:{NAVY};box-shadow:0 24px 50px -28px rgba(0,0,0,.6)">
<div style="display:flex;align-items:center;gap:18px"><span style="font-size:26px;font-weight:700;color:#1670E0;width:140px;flex-shrink:0">{tm}</span><span style="flex:1;font-size:31px;font-weight:600">"{q}"</span></div>
<div id="rs{i}" style="margin:12px 0 0 158px;font-size:24px;font-weight:700;color:{SLATE}">Ringing…</div></div>''' for i, (tm, q) in enumerate(CALLS))
R13 = dict(name="Dynamo-AI-Reel-Property-Calls", dur=14.5, events=[0.2, 1.3, 2.6, 4.2, 5.8, 8.2, 11.0],
  html=f'''<div class="abs" style="inset:0;background:{GRAD}"></div>{HEADER("#FFFFFF","g13")}
<div id="h1" class="abs" style="left:84px;right:84px;top:280px;font-size:84px;font-weight:700;letter-spacing:-3px;line-height:1.04;opacity:0">Your property ad<br>went live at 6 PM.</div>
<div id="ad" class="abs" style="left:84px;right:84px;top:520px;opacity:0;display:flex;align-items:center;gap:24px;padding:22px 26px;border-radius:30px;background:#0B1B2E">
<span style="width:120px;height:96px;border-radius:20px;background:linear-gradient(160deg,#1C4A6B,#0E2236);display:flex;align-items:center;justify-content:center;flex-shrink:0"><svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#7FF3EE" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg></span>
<div style="flex:1"><div style="font-size:34px;font-weight:700">3 BHK · Ready to move</div><div style="font-size:26px;color:#9FB6CC">Example listing · Call now</div></div></div>
<div id="tag" class="abs" style="left:84px;top:690px;font-size:30px;font-weight:700;color:rgba(255,255,255,.92);opacity:0">The calls came at night. Example calls:</div>
<div class="abs" style="left:84px;right:84px;top:750px;display:flex;flex-direction:column;gap:16px">{CH}</div>
<div id="h3" class="abs" style="left:84px;right:84px;top:1280px;padding:26px 30px;border-radius:30px;background:#0B1B2E;font-size:36px;font-weight:700;opacity:0;line-height:1.35">Every buyer answered. Details sent on WhatsApp.<br><span style="color:#7FF3EE">Your team alerted for the morning.</span></div>''' + END.replace("__ENDLINE__", "Every buyer call,<br>answered."),
  js="""const A=[2.6,4.2,5.8];window.render=function(t){pop('h1',t,0.2);pop('ad',t,1.3,0,40);pop('tag',t,2.2,0,20);
A.forEach((a,i)=>{pop('r'+i,t,a,0,50);const e=$('rs'+i);const ans=t>=a+0.6;e.textContent=ans?'✓ Answered by Dynamo AI · WhatsApp sent':'Ringing…';e.style.color=ans?'#0E8F8A':'#4C5F73';});
pop('h3',t,8.2,0,40);endc(t,11.0);}""")
if __name__ == "__main__":
    for R in ([R12, R13] if len(sys.argv) < 2 else [globals()[sys.argv[1]]]): asyncio.run(render(R))
