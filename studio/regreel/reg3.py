import asyncio, sys, math
sys.path.insert(0, "/home/claude/regreel")
from reg import *

# ---------- reel 5: lunch hour ----------
ticks = "".join(f'<rect x="-4" y="-330" width="8" height="{40 if k % 5 == 0 else 18}" rx="4" fill="rgba(255,255,255,{0.9 if k % 5 == 0 else 0.45})" transform="rotate({k*6})"/>' for k in range(60))
CALLS5 = [(7, "Price enquiry", "1:07"), (21, "Visit booked · Thu 4 PM", "1:21"), (38, "Lead added to sheet", "1:38")]
dots = "".join(f'<g id="d{i}" opacity="0" transform="rotate({m*6})"><circle cx="0" cy="-300" r="26" fill="#7FF3EE"/><circle cx="0" cy="-300" r="46" fill="none" stroke="#7FF3EE" stroke-width="4" id="dr{i}"/></g>' for i, (m, _, _) in enumerate(CALLS5))
CHIPS5 = "".join(f'''<div id="k{i}" style="opacity:0;display:flex;align-items:center;gap:22px;padding:24px 30px;border-radius:30px;background:rgba(255,255,255,.95);box-shadow:0 24px 50px -24px rgba(6,40,90,.6)">
{tile("phone", "#1670E0")}<div style="flex:1"><div style="font-size:34px;font-weight:600;color:{NAVY}">Answered · {lab}</div></div><span style="font-size:28px;color:{SLATE}">{tm} PM</span></div>''' for i, (_, lab, tm) in enumerate(CALLS5))
R5 = dict(name="Dynamo-AI-Reel-Lunch-Hour", dur=13.5, events=[0.2, 1.1, 2.2, 3.4, 5.0, 6.8, 8.2, 10.2],
  html=f'''<div class="abs" style="inset:0;background:{GRAD}"></div>{HEADER("#FFFFFF","g5")}
<div id="h1" class="abs" style="left:84px;right:84px;top:290px;font-size:104px;font-weight:700;letter-spacing:-4px;line-height:1.02;opacity:0">Lunch hour.</div>
<div id="h1b" class="abs" style="left:84px;right:84px;top:420px;font-size:56px;font-weight:600;line-height:1.15;opacity:0;color:rgba(255,255,255,.92)">Your team is eating.<br>Your phone is still ringing.</div>
<svg id="clock" class="abs" style="left:190px;top:620px;opacity:0" width="700" height="700" viewBox="-350 -350 700 700">
<circle r="340" fill="rgba(4,38,63,.35)" stroke="rgba(255,255,255,.85)" stroke-width="8"/>{ticks}
<path id="arc" d="" fill="rgba(127,243,238,.18)"/>{dots}
<text x="0" y="-150" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="54" fill="#fff" id="tlab">1:00 PM</text>
<rect id="hh" x="-9" y="-170" width="18" height="190" rx="9" fill="#fff" transform="rotate(30)"/>
<rect id="mh" x="-6" y="-280" width="12" height="300" rx="6" fill="#7FF3EE"/><circle r="20" fill="#fff"/></svg>
<div class="abs" style="left:84px;right:84px;top:1360px;display:flex;flex-direction:column;gap:20px">{CHIPS5}</div>''' + END.replace("__ENDLINE__", "Your team takes lunch.<br>Your calls don't."),
  js="""const CM=[7,21,38];window.render=function(t){pop('h1',t,0.2);pop('h1b',t,1.1);pop('clock',t,1.6,0,80);
const m=60*cl((t-2.2)/6.0);const a=m*6;$('mh').setAttribute('transform',`rotate(${a})`);$('hh').setAttribute('transform',`rotate(${30+m*0.5})`);
const r=300,ar=a*Math.PI/180;$('arc').setAttribute('d',m>0.2?`M0 0 L0 ${-r} A ${r} ${r} 0 ${a>180?1:0} 1 ${r*Math.sin(ar)} ${-r*Math.cos(ar)} Z`:'');
const mm=Math.floor(m);$('tlab').textContent=mm>=60?'2:00 PM':`1:${String(mm).padStart(2,'0')} PM`;
CM.forEach((c,i)=>{const on=m>=c;$('d'+i).setAttribute('opacity',on?1:0);const q=on?cl((m-c)/6):0;$('dr'+i).setAttribute('r',26+q*40);$('dr'+i).setAttribute('opacity',1-q);
 const st=2.2+c/10;pop('k'+i,t,st,120,0);});endc(t,10.2);}""")

# ---------- reel 6: in a meeting ----------
CALLS6 = [("+91 98••• ••210", "Asked about prices", "11:04"), ("+91 70••• ••568", "Wants a visit on Saturday", "11:19"), ("+91 88••• ••903", "Asked for a callback at 5 PM", "11:32")]
N6 = "".join(f'''<div id="n{i}" style="opacity:0;padding:22px 26px;border-radius:30px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.14)">
<div style="display:flex;justify-content:space-between;font-size:24px;color:#9FB6CC;font-weight:600"><span>Incoming call</span><span>{tm} AM</span></div>
<div style="font-size:32px;font-weight:700;margin-top:4px">{num}</div>
<div id="na{i}" style="margin-top:12px;display:inline-block;padding:8px 18px;border-radius:999px;font-size:24px;font-weight:700;background:rgba(255,255,255,.08);color:#fff">Ringing…</div></div>''' for i, (num, _, tm) in enumerate(CALLS6))
SUMS = "<br>".join(f"{i+1}. {s}" for i, (_, s, _) in enumerate(CALLS6))
R6 = dict(name="Dynamo-AI-Reel-In-A-Meeting", dur=14.0, events=[0.2, 1.2, 2.6, 3.8, 5.0, 6.4, 7.8, 10.6],
  html=f'''<div class="abs" style="inset:0;background:{NAVYBG}"></div>{HEADER("#FFFFFF","g6")}
<div id="h1" class="abs" style="left:84px;right:84px;top:290px;font-size:96px;font-weight:700;letter-spacing:-4px;line-height:1.04;opacity:0">You're in a meeting.<br><span style="background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent">Phone on silent.</span></div>
<div id="ph" class="abs" style="left:240px;top:600px;width:600px;height:1060px;border-radius:80px;background:#0A1424;padding:18px;box-shadow:0 60px 120px -30px rgba(0,0,0,.8),0 0 0 3px rgba(255,255,255,.12);opacity:0">
<div style="position:relative;width:100%;height:100%;border-radius:64px;overflow:hidden;background:linear-gradient(#13243A,#0B1626);padding:90px 34px 30px">
<div style="text-align:center;font-size:30px;font-weight:600;color:#9FB6CC">🌙 Do Not Disturb</div>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:30px">{N6}</div></div></div>
<div id="wa" class="abs" style="left:84px;right:84px;top:1180px;padding:34px 38px;border-radius:36px;background:#fff;color:{NAVY};box-shadow:0 40px 80px -30px rgba(0,0,0,.7);opacity:0">
<div style="display:flex;align-items:center;gap:20px">{tile("chat", "#12B5AE")}<div><div style="font-size:34px;font-weight:700">Team alert · Dynamo AI</div><div style="font-size:26px;color:{SLATE}">3 calls answered while you were busy</div></div></div>
<div style="font-size:34px;line-height:1.5;margin-top:20px;font-weight:500">{SUMS}</div></div>''' + END.replace("__ENDLINE__", "Stay in the meeting.<br>We've got the calls."),
  js="""const TA=[2.6,3.8,5.0];window.render=function(t){pop('h1',t,0.2);pop('ph',t,1.2,0,120);
TA.forEach((a,i)=>{pop('n'+i,t,a,0,-60);const ans=t>=a+0.7;const e=$('na'+i);e.textContent=ans?'Answered by Dynamo AI ✓':'Ringing…';e.style.background=ans?'linear-gradient(120deg,#12D8D0,#0BB2E0 45%,#1670E0)':'rgba(255,255,255,.08)';e.style.color=ans?'#04263F':'#fff';
 if(!ans&&t>=a)$('n'+i).style.transform+=` translateX(${Math.sin(t*60)*5}px)`;});
const w=seg(t,6.4,6.8);$('wa').style.opacity=w;$('wa').style.transform=`translateY(${(1-eo(w))*200}px) scale(${w>0?0.9+0.1*back(w):0.9})`;$('ph').style.filter=`brightness(${1-0.45*w})`;endc(t,10.6);}""")

if __name__ == "__main__":
    which = sys.argv[1:] or ["5", "6"]
    for R in [r for k, r in (("5", R5), ("6", R6)) if k in which]: asyncio.run(render(R))
