import asyncio, sys
sys.path.insert(0, "/home/claude/regreel")
from reg import *
def bub(i, who, txt):
    d = who == "d"
    return (f'<div id="{i}" style="opacity:0;align-self:{"flex-end" if d else "flex-start"};max-width:800px">'
            f'<div style="font-size:24px;font-weight:600;color:{"#7FF3EE" if d else "#9FB6CC"};margin:0 14px 6px;text-align:{"right" if d else "left"}">{"Dynamo AI" if d else "Caller"}</div>'
            f'<div style="padding:22px 28px;border-radius:{"32px 32px 10px 32px" if d else "32px 32px 32px 10px"};background:{GRADH if d else "rgba(255,255,255,.12)"};color:{"#04263F" if d else "#fff"};font-size:36px;font-weight:{700 if d else 600};line-height:1.3">{txt}</div></div>')
# ---- R10: test drive after closing (auto / EV dealer) ----
R10 = dict(name="Dynamo-AI-Reel-Test-Drive", dur=14.5, events=[0.2, 1.3, 2.4, 3.9, 5.5, 7.1, 8.7, 11.0],
  html=f'''<div class="abs" style="inset:0;background:{NAVYBG}"></div>{HEADER("#FFFFFF","g10")}
<div id="h1" class="abs" style="left:84px;right:84px;top:290px;font-size:82px;font-weight:700;letter-spacing:-3px;line-height:1.06;opacity:0">Showroom closed at 8.<br><span style="background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent">Test-drive calls didn't stop.</span></div>
<div id="clk" class="abs" style="left:84px;right:84px;top:600px;opacity:0;display:flex;align-items:center;gap:22px;padding:24px 30px;border-radius:32px;background:#fff;color:{NAVY}">
{tile("phone","#1670E0")}<div style="flex:1"><div style="font-size:34px;font-weight:700">Incoming call · 9:40 PM</div><div style="font-size:26px;color:{SLATE}">Example call · EV dealer</div></div>
<span id="st" style="padding:10px 18px;border-radius:999px;font-size:24px;font-weight:700;background:#EEF4F8;color:{SLATE}">Ringing</span></div>
<div class="abs" style="left:84px;right:84px;top:800px;display:flex;flex-direction:column;gap:16px">
{bub("b0","c","Test drive milega is Sunday?")}
{bub("b1","d","Haan ji! Sunday 11 AM free hai. Book kar doon?")}
{bub("b2","c","Yes, please book it.")}
{bub("b3","d","Booked! Showroom ka address WhatsApp pe bhej diya.")}</div>
<div id="ok" class="abs" style="left:84px;right:84px;top:1640px;opacity:0;padding:24px 30px;border-radius:30px;background:rgba(18,216,208,.16);border:2px solid rgba(127,243,238,.5);font-size:34px;font-weight:700;color:#7FF3EE;text-align:center">✓ Test drive booked · sales team alerted</div>''' + END.replace("__ENDLINE__", "Every enquiry answered.<br>Even after closing."),
  js="""window.render=function(t){pop('h1',t,0.2);pop('clk',t,1.3,0,40);const a=t>=2.2;const e=$('st');e.textContent=a?'Answered ✓':'Ringing';
e.style.background=a?'linear-gradient(120deg,#12D8D0,#0BB2E0 45%,#1670E0)':'#EEF4F8';e.style.color=a?'#04263F':'#5B7186';
$('clk').style.transform+=` translateX(${t>1.6&&t<2.2?Math.sin(t*70)*6:0}px)`;
pop('b0',t,2.4,-80,0);pop('b1',t,3.9,80,0);pop('b2',t,5.5,-80,0);pop('b3',t,7.1,80,0);pop('ok',t,8.7,0,40);endc(t,11.0);}""")
# ---- R11: diagnostic lab, same questions all day ----
CALLS = [("8:05 AM","What are your timings?"),("9:30 AM","Home sample collection tomorrow?"),("11:12 AM","Price for a full body checkup?"),
         ("2:45 PM","Are you open on Sunday?"),("5:20 PM","When do reports come?"),("7:55 PM","What are your timings?")]
CH = "".join(f'''<div id="r{i}" style="opacity:0;display:flex;align-items:center;gap:20px;padding:20px 26px;border-radius:28px;background:rgba(255,255,255,.96);color:{NAVY};box-shadow:0 24px 50px -28px rgba(0,0,0,.6)">
<span style="font-size:26px;font-weight:700;color:#1670E0;width:150px;flex-shrink:0">{tm}</span><span style="flex:1;font-size:31px;font-weight:600">"{q}"</span>
<span id="rs{i}" style="padding:8px 16px;border-radius:999px;font-size:22px;font-weight:700;background:#EEF4F8;color:{SLATE};white-space:nowrap">Ringing</span></div>''' for i,(tm,q) in enumerate(CALLS))
R11 = dict(name="Dynamo-AI-Reel-Lab-Questions", dur=14.0, events=[0.2, 1.5, 2.3, 3.1, 3.9, 4.7, 5.5, 7.6, 10.6],
  html=f'''<div class="abs" style="inset:0;background:{GRAD}"></div>{HEADER("#FFFFFF","g11")}
<div id="h1" class="abs" style="left:84px;right:84px;top:290px;font-size:100px;font-weight:700;letter-spacing:-4px;line-height:1.02;opacity:0">Same questions.<br>All day.</div>
<div id="h2" class="abs" style="left:84px;right:84px;top:510px;font-size:52px;font-weight:600;color:rgba(255,255,255,.95);opacity:0">Every diagnostic lab knows.</div>
<div id="tag" class="abs" style="left:84px;top:630px;font-size:28px;font-weight:600;color:rgba(255,255,255,.85);opacity:0">Example calls</div>
<div class="abs" style="left:84px;right:84px;top:690px;display:flex;flex-direction:column;gap:16px">{CH}</div>
<div id="h3" class="abs" style="left:84px;right:84px;top:1640px;font-size:48px;font-weight:700;opacity:0">Dynamo AI answers. Your staff stays at the counter.</div>''' + END.replace("__ENDLINE__", "Every patient call,<br>answered."),
  js="""const A=[1.5,2.3,3.1,3.9,4.7,5.5];window.render=function(t){pop('h1',t,0.2);pop('h2',t,0.9,0,30);pop('tag',t,1.2,0,20);
A.forEach((a,i)=>{pop('r'+i,t,a,0,50);const e=$('rs'+i);const ans=t>=a+0.55;e.textContent=ans?'Answered ✓':'Ringing';
e.style.background=ans?'linear-gradient(120deg,#12D8D0,#0BB2E0 45%,#1670E0)':'#EEF4F8';e.style.color=ans?'#04263F':'#5B7186';});pop('h3',t,7.6,0,40);endc(t,10.6);}""")
if __name__ == "__main__":
    for R in ([R10, R11] if len(sys.argv) < 2 else [globals()[sys.argv[1]]]): asyncio.run(render(R))
