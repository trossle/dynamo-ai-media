import asyncio, sys
sys.path.insert(0, "/home/claude/fp")
from fp import *
NAME = "Reel-IVR-vs-First-Ring"; DUR = 28.0
ev = []; L = []
def S(who, i, t, txt, en=""):
    e, l = speak(who, i, t, txt, en); ev.append(e); L.append(l); return l["t1"]
S("ivr", 0, 0.15, "Press one for English. Press two for Hindi.")
ev.append((3.7, hold_music(9.0), 0.5, False))
S("ivr", 1, 3.95, "Your call is important to us. Please stay on the line.")
S("ivr", 2, 7.65, "All our executives are busy. Your waiting time is fourteen minutes.")
ev.append((12.4, ring(1.0), 1.0, False)); ev.append((12.25, whoosh(), 1.0, False))
S("agent", 0, 13.5, "Namaste, Sharma Electronics. Boliye, kaise madad karoon?", "Hello, Sharma Electronics. How can I help?")
S("cust", 0, 17.55, "Kal AC service ho sakti hai?", "Can I get my AC serviced tomorrow?")
e = S("agent", 1, 19.75, "Ji, kal subah gyarah baje book kar diya. Details WhatsApp pe bhej di hain.", "Done, booked for 11 AM tomorrow. Details sent on WhatsApp.")
ev.append((25.0, whoosh(), 1.0, False))
KEYS = "".join(f'<div id="k{k}" style="height:66px;border-radius:18px;background:rgba(255,255,255,.08);display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:700;color:#C9D6E2">{k}</div>' for k in "123456789*0#")
NOTES = "".join(f'<span class="nt abs" style="font-size:46px;color:#9FB6CC;left:{250+i*55}px;top:200px;opacity:0">♪</span>' for i in range(4))
html = f'''<div id="bg" class="abs" style="inset:0;background:{NAVYBG}"></div>{header("g1")}{label("Dramatization · example call · AI voices")}
<div id="hook" class="abs" style="left:70px;right:70px;top:290px;font-size:74px;font-weight:800;letter-spacing:-2.5px;line-height:1.05">Your customer calls.<br><span style="background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent">Which line picks up?</span></div>
<div id="lp" class="abs" style="left:50px;top:520px;width:480px;height:720px;border-radius:40px;background:#1B2B3E;border:3px solid rgba(255,255,255,.12);padding:34px 30px;overflow:hidden">
 <div style="font-size:34px;font-weight:800;color:#C9D6E2">Phone menu</div><div style="font-size:24px;color:#8CA2B8;margin-top:2px">Press 1… press 2…</div>
 <div id="lt" style="font-family:'DejaVu Sans Mono',monospace;font-size:92px;font-weight:700;color:#E6EEF5;margin-top:18px">00:00</div>
 <div style="font-size:24px;color:#8CA2B8;margin-top:-6px">time on hold</div>{NOTES}
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:70px">{KEYS}</div>
 <div id="lw" class="abs" style="inset:0;background:rgba(11,27,46,.78);display:flex;align-items:center;justify-content:center;text-align:center;font-size:44px;font-weight:800;color:#9FB6CC;opacity:0;padding:30px">Still waiting…<br>14 minutes</div></div>
<div id="rp" class="abs" style="left:550px;top:520px;width:480px;height:720px;border-radius:40px;background:{GRAD};padding:34px 30px;overflow:hidden;opacity:.35">
 <div style="font-size:34px;font-weight:800;color:#04263F">Dynamo AI</div><div style="font-size:24px;color:#063A5C;margin-top:2px">Example business line</div>
 <div id="rt" style="font-family:'DejaVu Sans Mono',monospace;font-size:92px;font-weight:700;color:#04263F;margin-top:18px">00:00</div>
 <div id="rs" style="font-size:24px;color:#063A5C;margin-top:-6px">ready</div>
 <div id="ph" style="margin:26px auto 0;width:150px;height:150px;border-radius:50%;background:#0B1B2E;display:flex;align-items:center;justify-content:center">{ico("phone", 80)}</div>
 <div id="ra" style="text-align:center;font-size:36px;font-weight:800;color:#04263F;margin-top:18px;opacity:0">Picked up on ring 1</div>
 <div id="wa" style="margin-top:18px;background:#fff;border-radius:28px;padding:22px 24px;color:{NAVY};opacity:0;box-shadow:0 20px 40px -20px rgba(0,0,0,.5)">
  <div style="font-size:24px;font-weight:700;color:#0BB2E0">WhatsApp · sent</div><div style="font-size:30px;font-weight:800;margin-top:4px">AC service booked ✓</div><div style="font-size:26px;color:{SLATE}">Tomorrow, 11 AM</div></div></div>
''' + endcard("Your customers shouldn't wait 14 minutes.", "Follow @dynamo.asi for part 2")
js = """function mmss(s){s=Math.max(0,Math.floor(s));return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');}
function scene(t){const h=$('hook');h.style.transform=`scale(${1+0.02*Math.sin(t*3)}) translateY(${(1-eo(cl(t/0.5)))*30}px)`;h.style.opacity=0.6+0.4*eo(cl(t/0.4));
$('bg').style.filter=`hue-rotate(${Math.sin(t*0.6)*8}deg)`;
const ls=t<12.2?840*Math.pow(cl(t/12.2),1.7):840;$('lt').textContent=mmss(ls);
['1','2'].forEach((k,i)=>{const on=(t>0.4+i*1.6&&t<1.6+i*1.6);$('k'+k).style.background=on?'rgba(18,216,208,.35)':'rgba(255,255,255,.08)';});
document.querySelectorAll('.nt').forEach((e,i)=>{const ph=((t*0.8+i*0.25)%1);e.style.transform=`translateY(${-ph*70}px)`;e.style.opacity=(t>3.7&&t<12.2)?Math.sin(ph*3.14):0;});
const w=seg(t,12.0,12.4);$('lw').style.opacity=w;$('lp').style.transform=`scale(${1-0.05*w})`;$('lp').style.filter=`grayscale(${w})`;
const r=seg(t,12.3,12.6);$('rp').style.opacity=0.35+0.65*r;$('rp').style.transform=`scale(${0.95+0.05*eo(r)})`;
const ringing=t>12.4&&t<13.4;$('ph').style.transform=ringing?`rotate(${Math.sin(t*60)*12}deg) scale(1.08)`:'none';
$('rt').textContent=t<13.4?'00:00':mmss(t-13.4+1);$('rs').textContent=t<12.4?'ready':(t<13.4?'ringing…':'on call');
pop('ra',t,13.4,0,30);pop('wa',t,22.6,0,40);endc(t,25.0);}"""
if __name__ == "__main__":
    st = [float(x) for x in sys.argv[2:]] if len(sys.argv) > 1 and sys.argv[1] == "stills" else None
    asyncio.run(render(NAME, DUR, html, js, L, ev, stills=st))
