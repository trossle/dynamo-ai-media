import asyncio, sys, json
sys.path.insert(0, "/home/claude/fp")
from skit import *
NAME = "Reel-Owner-vs-Telecaller-Price"; DUR = 28.5
ev = []; L = []; C = []
def S(cid, who, i, t, txt, en):
    e, l = speak(who, i, t, txt, en); ev.append(e); L.append(l); C.append([cid, t - 0.1, l["t1"]]); ev.append((t - 0.3, whoosh(), 0.5, False)); return l["t1"]
def chip(txt, x, y, cid):
    return f'<div class="abs chip" style="left:{x}px;top:{y}px;padding:14px 26px;border-radius:999px;background:{GRADH};color:#04263F;font-size:32px;font-weight:800;box-shadow:0 14px 30px -12px rgba(0,0,0,.6)">{txt}</div>'
S("c1", "owner", 3, 0.1, "Neha, phone uthao! Customer wait kar raha hai.", "Neha, pick up! A customer is waiting.")
S("c2", "neha", 3, 3.55, "Sir, aaj chaalis baar price bataya. Do line hold pe hain.", "Sir, I've told the price 40 times today. Two lines are on hold.")
S("c3", "owner", 4, 8.15, "Toh ek aur telecaller rakh lein?", "So should we hire another telecaller?")
S("c4", "neha", 4, 10.25, "Ya phir repeat sawaal AI le, aur main serious customers ko call karoon.", "Or the AI takes the repeat questions, and I call the serious customers.")
C.append(["c5", 14.0, 15.15]); ev.append((14.15, ring(1.0), 1.0, False)); ev.append((13.9, whoosh(), 0.5, False))
S("c6", "agent", 3, 15.35, "Ji, price aur photos WhatsApp pe bhej diye. Site visit book karoon?", "Price and photos sent on WhatsApp. Shall I book a site visit?")
S("c7", "cust", 1, 19.95, "Haan, Saturday ko.", "Yes, on Saturday.")
S("c8", "neha", 5, 21.85, "Dekha sir? Ab mera time hot leads pe.", "See, sir? Now my time goes to the hot leads.")
ev.append((25.1, whoosh(), 1.0, False)); C[0][1] = -0.25
cuts = [("c1", "owner", chip("Ringing… ringing…", 90, 40, "")), ("c2", "neha", chip("2 lines on hold", 90, 40, "")), ("c3", "owner", chip("Hire one more?", 90, 40, "")),
        ("c4", "neha", chip("Repeat questions → AI", 90, 40, "")), ("c5", "cust", chip("Caller: “Price kya hai?”", 90, 40, "")),
        ("c6", "agent", chip("Example call · price + photos on WhatsApp", 90, 40, "")), ("c7", "cust", chip("Site visit: Saturday ✓", 90, 40, "")), ("c8", "neha", chip("Calling hot leads", 90, 40, ""))]
html = (f'<div id="bg" class="abs" style="inset:0;background:{NAVYBG}"></div>{header("g5")}{label("Dramatization · AI voices")}'
        f'<div id="hook" class="abs" style="left:70px;right:70px;top:285px;font-size:70px;font-weight:800;letter-spacing:-2.5px;line-height:1.05">The “price kya hai?” call.<br><span style="background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent">Again.</span></div>'
        + stage(cuts) + endcard("Should AI take the <span style='color:#12D8D0'>repeat questions?</span>", "Comment YES or NO 👇"))
js = STAGE_JS + f"const CUTS={json.dumps(C)};" + """function scene(t){const h=$('hook');h.style.transform=`scale(${1+0.015*Math.sin(t*3)}) translateY(${(1-eo(cl(t/0.5)))*30}px)`;h.style.opacity=0.6+0.4*eo(cl(t/0.4));
stage(t,CUTS);const c5=$('c5');if(t>14&&t<15.2){c5.querySelector('.av').style.transform=`rotate(${Math.sin(t*60)*10}deg)`;}
document.querySelectorAll('.chip').forEach(e=>{e.style.transform=`translateY(${Math.sin(t*4)*6}px)`;});endc(t,25.25);}"""
if __name__ == "__main__":
    st = [float(x) for x in sys.argv[2:]] if len(sys.argv) > 1 and sys.argv[1] == "stills" else None
    asyncio.run(render(NAME, DUR, html, js, L, ev, stills=st))
