import asyncio, sys, json
sys.path.insert(0, "/home/claude/fp")
from skit import *
NAME = "Reel-Owner-vs-Telecaller-Sunday"; DUR = 29.0
ev = []; L = []; C = []
def S(cid, who, i, t, txt, en):
    e, l = speak(who, i, t, txt, en); ev.append(e); L.append(l); C.append([cid, t - 0.1, l["t1"]]); ev.append((t - 0.3, whoosh(), 0.5, False)); return l["t1"]
def chip(txt, x, y, cid):
    return f'<div class="abs chip" style="left:{x}px;top:{y}px;padding:14px 26px;border-radius:999px;background:{GRADH};color:#04263F;font-size:32px;font-weight:800;box-shadow:0 14px 30px -12px rgba(0,0,0,.6)">{txt}</div>'
S("c1", "neha", 0, 0.1, "Sir, Sunday ko phone kaun uthayega? Main toh chhutti pe hoon.", "Sir, who'll answer the phone on Sunday? I'm on leave.")
S("c2", "owner", 0, 4.1, "Arre Neha, Sunday ko hi toh sabse zyada enquiry aati hai!", "But Sunday is when the most enquiries come in!")
S("c3", "neha", 1, 8.1, "Sir, meri bhi family hai na.", "Sir, I have a family too.")
S("c4", "owner", 1, 10.4, "Toh kya, phone band kar dein?", "So what, switch the phone off?")
C.append(["c5", 12.0, 13.1]); ev.append((12.1, ring(1.0), 1.0, False)); ev.append((11.85, whoosh(), 0.5, False))
S("c6", "agent", 2, 13.3, "Namaste! Main Gupta Motors ki AI assistant hoon, Sunday ko bhi. Bataiye?", "Hello! I'm Gupta Motors' AI assistant, even on Sunday. How can I help?")
S("c7", "owner", 2, 18.8, "Yeh phone kaun utha raha hai?", "Who is answering the phone?")
S("c8", "neha", 2, 20.75, "Dynamo AI, sir. Ab Sunday mera off, aur aapka phone on.", "Dynamo AI, sir. Now my Sunday is off, and your phone is on.")
ev.append((25.6, whoosh(), 1.0, False)); C[0][1] = -0.25
cuts = [("c1", "neha", chip("SUNDAY", 90, 40, "")), ("c2", "owner", chip("Enquiries", 90, 40, "")), ("c3", "neha", chip("Day off", 90, 40, "")),
        ("c4", "owner", chip("Phone off?", 90, 40, "")), ("c5", "cust", chip("Sunday · 11:40 AM · ringing…", 90, 40, "")),
        ("c6", "agent", chip("Example call · answers 24×7", 90, 40, "")), ("c7", "owner", chip("?!", 90, 40, "")), ("c8", "neha", chip("Neha: off ✓  Phone: on ✓", 90, 40, ""))]
html = (f'<div id="bg" class="abs" style="inset:0;background:{NAVYBG}"></div>{header("g2")}{label("Dramatization · AI voices")}'
        f'<div id="hook" class="abs" style="left:70px;right:70px;top:285px;font-size:70px;font-weight:800;letter-spacing:-2.5px;line-height:1.05">Who answers your phone<br><span style="background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent">on Sunday?</span></div>'
        + stage(cuts) + endcard("Who answers <span style='color:#12D8D0'>your</span> phone on Sunday?", "Follow @dynamo.asi for part 2"))
js = STAGE_JS + f"const CUTS={json.dumps(C)};" + """function scene(t){const h=$('hook');h.style.transform=`scale(${1+0.015*Math.sin(t*3)}) translateY(${(1-eo(cl(t/0.5)))*30}px)`;h.style.opacity=0.6+0.4*eo(cl(t/0.4));
stage(t,CUTS);const c5=$('c5');if(t>12&&t<13.2){c5.querySelector('.av').style.transform=`rotate(${Math.sin(t*60)*10}deg)`;}
document.querySelectorAll('.chip').forEach(e=>{e.style.transform=`translateY(${Math.sin(t*4)*6}px)`;});endc(t,25.75);}"""
if __name__ == "__main__":
    st = [float(x) for x in sys.argv[2:]] if len(sys.argv) > 1 and sys.argv[1] == "stills" else None
    asyncio.run(render(NAME, DUR, html, js, L, ev, stills=st))
