import asyncio, sys
sys.path.insert(0, "/home/claude/regreel")
from reg import *
# ---- R8: COD confirmation ----
def bub(i, who, txt):
    d = who == "d"
    return (f'<div id="{i}" style="opacity:0;align-self:{"flex-end" if d else "flex-start"};max-width:780px">'
            f'<div style="font-size:24px;font-weight:600;color:{"#7FF3EE" if d else "#9FB6CC"};margin:0 14px 6px;text-align:{"right" if d else "left"}">{"Dynamo AI" if d else "Customer"}</div>'
            f'<div style="padding:22px 28px;border-radius:{"32px 32px 10px 32px" if d else "32px 32px 32px 10px"};background:{GRADH if d else "rgba(255,255,255,.12)"};color:{"#04263F" if d else "#fff"};font-size:36px;font-weight:{700 if d else 600};line-height:1.3">{txt}</div></div>')
R8 = dict(name="Dynamo-AI-Reel-COD-Confirm", dur=14.5, events=[0.2, 1.2, 2.3, 3.4, 4.6, 5.8, 7.0, 8.0, 11.0],
  html=f'''<div class="abs" style="inset:0;background:{NAVYBG}"></div>{HEADER("#FFFFFF","g8")}
<div id="h1" class="abs" style="left:84px;right:84px;top:290px;font-size:80px;font-weight:700;letter-spacing:-3px;line-height:1.06;opacity:0">New COD order.<br><span style="background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent">Confirm it before it ships.</span></div>
<div id="ord" class="abs" style="left:84px;right:84px;top:600px;opacity:0;display:flex;align-items:center;gap:22px;padding:26px 30px;border-radius:32px;background:#fff;color:{NAVY}">
{tile("note","#1670E0")}<div style="flex:1"><div style="font-size:34px;font-weight:700">Order #4821 · Cash on delivery</div><div style="font-size:26px;color:{SLATE}">₹1,299 · Example order</div></div></div>
<div id="calling" class="abs" style="left:84px;top:790px;font-size:30px;font-weight:600;color:#9FB6CC;opacity:0">📞 Dynamo AI is calling the customer…</div>
<div class="abs" style="left:84px;right:84px;top:860px;display:flex;flex-direction:column;gap:18px">
{bub("b0","d","Namaste! Aapka ₹1,299 ka COD order confirm kar doon?")}
{bub("b1","c","Haan, kal ghar pe hi hoon.")}
{bub("b2","d","Done! Kal delivery ho jayegi. WhatsApp pe details bhej di hain.")}</div>
<div id="ok" class="abs" style="left:84px;right:84px;top:1560px;opacity:0;padding:26px 30px;border-radius:30px;background:rgba(18,216,208,.16);border:2px solid rgba(127,243,238,.5);font-size:36px;font-weight:700;color:#7FF3EE;text-align:center">✓ Order confirmed · sheet updated</div>''' + END.replace("__ENDLINE__", "Every COD order,<br>confirmed by a call."),
  js="""window.render=function(t){pop('h1',t,0.2);pop('ord',t,1.2,0,40);pop('calling',t,2.0,0,20);
pop('b0',t,2.6,80,0);pop('b1',t,4.4,-80,0);pop('b2',t,6.0,80,0);pop('ok',t,8.0,0,40);endc(t,11.0);}""")
# ---- R9: year-end rush ----
CALLS = [("10:02 AM","Is the offer still on?"),("11:47 AM","Price for the blue one?"),("1:15 PM","Can I pay on delivery?"),
         ("3:30 PM","Visit on Saturday?"),("6:58 PM","Do you deliver to Kota?"),("9:21 PM","Is there EMI?")]
CH = "".join(f'''<div id="r{i}" style="opacity:0;display:flex;align-items:center;gap:20px;padding:20px 26px;border-radius:28px;background:rgba(255,255,255,.96);color:{NAVY};box-shadow:0 24px 50px -28px rgba(0,0,0,.6)">
<span style="font-size:26px;font-weight:700;color:#1670E0;width:150px">{tm}</span><span style="flex:1;font-size:31px;font-weight:600">"{q}"</span>
<span id="rs{i}" style="padding:8px 16px;border-radius:999px;font-size:22px;font-weight:700;background:#EEF4F8;color:{SLATE}">Ringing</span></div>''' for i,(tm,q) in enumerate(CALLS))
R9 = dict(name="Dynamo-AI-Reel-Year-End-Rush", dur=14.0, events=[0.2, 1.4, 2.2, 3.0, 3.8, 4.6, 5.4, 6.2, 10.6],
  html=f'''<div class="abs" style="inset:0;background:{GRAD}"></div>{HEADER("#FFFFFF","g9")}
<div id="h1" class="abs" style="left:84px;right:84px;top:290px;font-size:96px;font-weight:700;letter-spacing:-4px;line-height:1.02;opacity:0">Year-end offers<br>are live.</div>
<div id="h2" class="abs" style="left:84px;right:84px;top:500px;font-size:56px;font-weight:600;color:rgba(255,255,255,.95);opacity:0">So is your phone. All day.</div>
<div id="tag" class="abs" style="left:84px;top:640px;font-size:28px;font-weight:600;color:rgba(255,255,255,.85);opacity:0">Example calls</div>
<div class="abs" style="left:84px;right:84px;top:700px;display:flex;flex-direction:column;gap:18px">{CH}</div>''' + END.replace("__ENDLINE__", "Busy season?<br>Every call answered."),
  js="""const A=[1.4,2.2,3.0,3.8,4.6,5.4];window.render=function(t){pop('h1',t,0.2);pop('h2',t,0.9,0,30);pop('tag',t,1.2,0,20);
A.forEach((a,i)=>{pop('r'+i,t,a,0,50);const e=$('rs'+i);const ans=t>=a+0.55;e.textContent=ans?'Answered ✓':'Ringing';
e.style.background=ans?'linear-gradient(120deg,#12D8D0,#0BB2E0 45%,#1670E0)':'#EEF4F8';e.style.color=ans?'#04263F':'#5B7186';});endc(t,10.6);}""")
if __name__ == "__main__":
    for R in [R8]: asyncio.run(render(R))
