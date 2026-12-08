import asyncio, sys
sys.path.insert(0, "/home/claude/fp")
from fp import *
NAME = "Reel-Hot-Take-Missed-Calls"; DUR = 21.4
OFF = 0.08
PH = [("Hot take.", 0.08, 0.8), ("A missed customer call is not your staff's fault.", 0.96, 4.08), ("One person can't take three calls at once,", 4.16, 6.56),
      ("at lunch, at ten PM, and on Sunday.", 6.64, 9.52), ("That's a system problem.", 9.6, 11.12), ("Dynamo AI picks up every call on the first ring,", 11.2, 14.08),
      ("so your team handles the calls that need a person.", 14.16, 16.8), ("Agree or disagree?", 16.88, 18.08)]
L = [{"text": p, "t0": a + OFF, "t1": b + OFF} for p, a, b in PH]
ev = [(OFF, clip("hot", 0, 18.1), 1.0, True), (0.0, whoosh(), 0.6, False), (4.2, whoosh(), 0.4, False), (9.7, whoosh(), 0.6, False), (11.25, ring(1.0), 0.35, False), (18.4, whoosh(), 1.0, False)]
PHN = "".join(f'<div id="p{i}" class="abs" style="left:{110+i*300}px;top:40px;width:200px;height:200px;border-radius:44px;background:#16324F;border:3px solid rgba(18,216,208,.35);display:flex;align-items:center;justify-content:center;opacity:0">{ico("phone", 96)}</div>' for i in range(3))
CH = "".join(f'<div id="h{i}" style="opacity:0;padding:20px 30px;border-radius:999px;background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.2);font-size:40px;font-weight:800">{t}</div>' for i, t in enumerate(["Lunch", "10 PM", "Sunday"]))
html = f'''<div id="bg" class="abs" style="inset:0;background:{NAVYBG}"></div>{header("g4")}{label("AI voiceover · opinion")}
<div id="ht" class="abs" style="left:70px;top:280px;padding:12px 30px;border-radius:20px;background:{GRADH};color:#04263F;font-size:52px;font-weight:900;letter-spacing:2px">HOT TAKE</div>
<div id="hook" class="abs" style="left:70px;right:70px;top:400px;font-size:76px;font-weight:800;letter-spacing:-2.5px;line-height:1.05">A missed call is <span style="background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent">not your staff's fault.</span></div>
<div id="st" class="abs" style="left:0;right:0;top:640px;height:600px">
 <div id="mc" class="abs" style="left:70px;right:70px;top:60px;background:rgba(255,255,255,.95);border-radius:36px;padding:30px 34px;display:flex;align-items:center;gap:26px;color:#0B1B2E">
  <div style="width:110px;height:110px;border-radius:30px;background:#4C5F73;display:flex;align-items:center;justify-content:center">{ico("phone", 60)}</div>
  <div style="flex:1"><div style="font-size:44px;font-weight:800">Missed call</div><div style="font-size:32px;color:#4C5F73">New customer · example</div></div><div style="font-size:30px;color:#4C5F73;align-self:flex-start">1:12 PM</div></div>
 {PHN}
 <div id="me" class="abs" style="left:440px;top:300px;width:200px;height:200px;border-radius:50%;background:#1B2B3E;display:flex;align-items:center;justify-content:center;font-size:110px;opacity:0;color:#12D8D0;font-weight:900">1</div>
 <div id="chips" class="abs" style="left:70px;right:70px;top:300px;display:flex;justify-content:center;gap:20px">{CH}</div>
 <div id="sp" class="abs" style="left:150px;top:180px;border:8px solid #12D8D0;color:#12D8D0;border-radius:24px;padding:8px 30px;font-size:66px;font-weight:900;letter-spacing:3px;opacity:0;background:rgba(11,27,46,.85)">SYSTEM PROBLEM</div>
 <div id="dc" class="abs" style="left:70px;right:70px;top:60px;opacity:0;background:{GRAD};border-radius:40px;padding:34px 36px;color:#04263F">
  <div style="display:flex;align-items:center;gap:24px"><div style="width:110px;height:110px;border-radius:50%;background:#0B1B2E;display:flex;align-items:center;justify-content:center">{mark(60, "gd", "#FFFFFF")}</div>
  <div><div style="font-size:46px;font-weight:900">Dynamo AI</div><div style="font-size:32px;font-weight:700">Every call, first ring</div></div></div>
  <div id="tm" style="margin-top:26px;background:rgba(255,255,255,.92);border-radius:26px;padding:20px 26px;font-size:34px;font-weight:800;color:{NAVY};opacity:0">Your team → the calls that need a person</div></div>
</div>''' + endcard("Agree or disagree?", "Comment below 👇")
js = """function scene(t){const m=$('mc');m.style.opacity=eo(cl((t+0.2)/0.4))*(1-seg(t,3.9,4.2));m.style.transform=`translateX(${t>0.6&&t<3.9?Math.sin(t*40)*4:0}px)`;const h=$('ht');h.style.transform=`rotate(${Math.sin(t*20)*2*(t<1.2?1:0.2)}deg) scale(${1+0.04*Math.abs(Math.sin(t*4))})`;
const k=$('hook');k.style.opacity=0.55+0.45*eo(cl(t/0.4));k.style.transform=`translateY(${(1-eo(cl(t/0.5)))*30}px)`;
const a=seg(t,4.2,4.5),out=1-seg(t,9.5,9.8);for(let i=0;i<3;i++){const e=$('p'+i);e.style.opacity=seg(t,4.25+i*0.25,4.5+i*0.25)*out;e.style.transform=`rotate(${t>4.4&&t<9.6?Math.sin(t*50+i)*9:0}deg)`;}
$('me').style.opacity=a*(1-seg(t,6.5,6.8));
pop('h0',t,6.75,0,40);pop('h1',t,7.6,0,40);pop('h2',t,8.75,0,40);$('chips').style.opacity=out;
const s=seg(t,9.75,9.95),so=1-seg(t,11.0,11.2);$('sp').style.opacity=s*so;$('sp').style.transform=`rotate(-6deg) scale(${s>0?2.2-1.2*eo(s):2.2})`;
pop('dc',t,11.2,0,60);pop('tm',t,14.2,0,30);endc(t,18.45);}"""
if __name__ == "__main__":
    st = [float(x) for x in sys.argv[2:]] if len(sys.argv) > 1 and sys.argv[1] == "stills" else None
    asyncio.run(render(NAME, DUR, html, js, L, ev, stills=st))
