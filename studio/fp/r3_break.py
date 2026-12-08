import asyncio, sys
sys.path.insert(0, "/home/claude/fp")
from fp import *
NAME = "Reel-Break-Our-AI"; DUR = 18.8
OFF = 0.08  # clip placed so the first word lands at 0.16 s
PH = [("Think your customers are tough?", 0.08, 1.68), ("Break our AI.", 1.92, 3.2), ("Comment the hardest call you can imagine.", 3.32, 5.36),
      ("A haggler.", 5.4, 6.24), ("An angry caller.", 6.28, 7.44), ("Someone who switches language mid-call.", 7.56, 9.68),
      ("We'll place the top one as a real call,", 9.72, 11.6), ("and post the result, win or fail.", 11.68, 13.92), ("Follow so you don't miss it.", 14.08, 15.44)]
L = [{"text": p, "t0": a + OFF, "t1": b + OFF} for p, a, b in PH]
ev = [(OFF, clip("break", 0, 15.5), 1.0, True), (0.0, whoosh(), 0.6, False), (5.4, whoosh(), 0.4, False), (6.3, whoosh(), 0.4, False), (7.6, whoosh(), 0.4, False), (15.9, whoosh(), 1.0, False)]
def cm(i, tag, txt):
    return (f'<div id="m{i}" style="opacity:0;display:flex;gap:18px;align-items:flex-start;background:#fff;color:{NAVY};border-radius:30px;padding:22px 26px;box-shadow:0 20px 40px -20px rgba(0,0,0,.6)">'
            f'<span style="width:64px;height:64px;border-radius:50%;background:#0B1B2E;flex-shrink:0;display:flex;align-items:center;justify-content:center;font-size:32px;color:#12D8D0;font-weight:900">“</span>'
            f'<div><div style="font-size:24px;font-weight:700;color:#0BB2E0">{tag}</div><div style="font-size:34px;font-weight:700;line-height:1.25">{txt}</div></div></div>')
STEPS = "".join(f'<div id="s{i}" style="opacity:0;flex:1;text-align:center;padding:22px 10px;border-radius:26px;background:{GRADH if i == 2 else "rgba(255,255,255,.1)"};color:{"#04263F" if i == 2 else "#fff"};font-size:30px;font-weight:800">{t}</div>' for i, t in enumerate(["Top comment", "Real call", "Posted here"]))
html = f'''<div id="bg" class="abs" style="inset:0;background:{NAVYBG}"></div>{header("g3")}{label("AI voiceover · challenge")}
<div id="hook" class="abs" style="left:70px;right:70px;top:285px;font-size:76px;font-weight:800;letter-spacing:-2.5px;line-height:1.04">Your toughest customer<br><span style="background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent">vs our AI.</span></div>
<div id="vs" class="abs" style="left:70px;right:70px;top:520px;height:300px;display:flex;align-items:center;justify-content:space-around">
 <div style="width:240px;height:240px;border-radius:50%;background:#1B2B3E;border:4px solid rgba(255,255,255,.2);display:flex;align-items:center;justify-content:center;font-size:130px;font-weight:900;color:#9FB6CC">?!</div>
 <div id="vst" style="font-size:96px;font-weight:900;color:#12D8D0">VS</div>
 <div style="width:240px;height:240px;border-radius:50%;background:{GRAD};display:flex;align-items:center;justify-content:center">{mark(120, "gv", "#FFFFFF")}</div></div>
<div id="list" class="abs" style="left:70px;right:70px;top:520px;display:flex;flex-direction:column;gap:20px">
{cm(0, "The haggler", "“Itna mehenga? 500 kam karo!”")}{cm(1, "The angry caller", "“Teesri baar call kar raha hoon!”")}{cm(2, "The language switch", "“Hindi… actually, Tamil-la pesalaama?”")}</div>
<div id="steps" class="abs" style="left:70px;right:70px;top:1110px;display:flex;gap:14px;align-items:center">{STEPS}</div>
<div id="wf" class="abs" style="right:90px;top:960px;border:7px solid #12D8D0;color:#12D8D0;border-radius:22px;padding:6px 26px;font-size:54px;font-weight:900;letter-spacing:3px;opacity:0">WIN OR FAIL</div>
''' + endcard("Break our AI.", "Comment your hardest call 👇")
js = """function scene(t){const h=$('hook');h.style.transform=`scale(${1+0.015*Math.sin(t*3)}) translateY(${(1-eo(cl(t/0.5)))*30}px)`;h.style.opacity=0.6+0.4*eo(cl(t/0.4));
const v=$('vs');const vo=1-seg(t,5.1,5.4);v.style.opacity=vo*(0.5+0.5*eo(cl(t/0.3)));$('vst').style.transform=`scale(${1+0.12*Math.abs(Math.sin(t*5))})`;
pop('m0',t,5.45,-120,0);pop('m1',t,6.35,120,0);pop('m2',t,7.65,-120,0);
const lf=seg(t,9.6,9.9);$('list').style.transform=`translateY(${-lf*40}px) scale(${1-0.06*lf})`;$('list').style.opacity=1-0.45*lf;
pop('s0',t,9.85,0,40);pop('s1',t,10.9,0,40);pop('s2',t,11.5,0,40);
const w=seg(t,13.0,13.2);$('wf').style.opacity=w;$('wf').style.transform=`rotate(-8deg) scale(${w>0?2.2-1.2*eo(w):2.2})`;endc(t,15.8);}"""
if __name__ == "__main__":
    st = [float(x) for x in sys.argv[2:]] if len(sys.argv) > 1 and sys.argv[1] == "stills" else None
    asyncio.run(render(NAME, DUR, html, js, L, ev, stills=st))
