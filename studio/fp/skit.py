# Owner vs Telecaller skit helpers
import sys
sys.path.insert(0, "/home/claude/fp")
from fp import *
HEADSET = '<path d="M60 92a40 40 0 0 1 80 0" fill="none" stroke="#12D8D0" stroke-width="9" stroke-linecap="round"/><rect x="50" y="88" width="16" height="30" rx="8" fill="#12D8D0"/><rect x="134" y="88" width="16" height="30" rx="8" fill="#12D8D0"/><path d="M142 116q0 26-34 28" fill="none" stroke="#12D8D0" stroke-width="6" stroke-linecap="round"/>'
TIE = '<path d="M100 150l-10 16 10 34 10-34z" fill="#12D8D0"/>'
def person(body, skin, hair, extra, longhair=False):
    lh = f'<path d="M58 100q-4 50 14 70h56q18-20 14-70" fill="{hair}"/>' if longhair else ''
    return (f'<svg viewBox="0 0 200 200" width="300" height="300">{lh}<path d="M30 200q8-62 70-62t70 62z" fill="{body}"/>'
            f'<circle cx="100" cy="92" r="40" fill="{skin}"/><path d="M60 88q2-40 40-40t40 40q-10-18-40-18t-40 18z" fill="{hair}"/>{extra}</svg>')
AV = {
 "owner": ("Owner", "Sharma ji", person("#1670E0", "#C98E6B", "#1E1A1A", TIE), "#0E2A47"),
 "neha": ("Telecaller", "Neha", person("#0BB2E0", "#D9A07E", "#2A1B14", HEADSET, True), "#0A3346"),
 "agent": ("AI calling agent", "Dynamo AI", f'<div style="width:300px;height:300px;border-radius:50%;background:{GRAD};display:flex;align-items:center;justify-content:center">{mark(150, "gav", "#FFFFFF")}</div>', "#063B4F"),
 "cust": ("Customer", "On the phone", f'<div style="width:300px;height:300px;border-radius:50%;background:#16324F;display:flex;align-items:center;justify-content:center">{ico("phone", 130)}</div>', "#12243A"),
}
def stage(cuts):
    """cuts: list of (id, speaker, prop_html). Returns html."""
    h = ""
    for cid, sp, prop in cuts:
        role, name, svg, bg = AV[sp]
        h += (f'<div id="{cid}" class="abs cut" style="left:0;right:0;top:470px;height:780px;display:none">'
              f'<div class="abs" style="left:50px;right:50px;top:0;bottom:0;border-radius:48px;background:{bg};border:3px solid rgba(18,216,208,.18);overflow:hidden"></div>'
              f'<div class="abs ring" style="left:390px;top:150px;width:300px;height:300px;border-radius:50%;border:6px solid #12D8D0"></div>'
              f'<div class="abs av" style="left:390px;top:150px;width:300px;height:300px">{svg}</div>'
              f'<div class="abs" style="left:0;right:0;top:480px;text-align:center"><div style="font-size:52px;font-weight:800">{name}</div>'
              f'<div style="font-size:30px;font-weight:600;color:#7FE9E4">{role}</div></div>{prop}</div>')
    return h
STAGE_JS = """function stage(t,CUTS){let k=-1;CUTS.forEach((c,i)=>{if(t>=c[1])k=i;});
 CUTS.forEach((c,i)=>{const e=$(c[0]);if(i!=k){e.style.display='none';return;}e.style.display='';const p=seg(t,c[1],c[1]+0.22);
  e.style.transform=`scale(${1.08-0.08*eo(p)})`;e.style.opacity=0.3+0.7*p;
  const sp=t>=c[1]&&t<=c[2];const r=e.querySelector('.ring');r.style.opacity=sp?0.5+0.5*Math.abs(Math.sin(t*9)):0;r.style.transform=`scale(${sp?1.06+0.05*Math.sin(t*9):1})`;
  e.querySelector('.av').style.transform=`translateY(${sp?Math.sin(t*14)*4:0}px)`;});}"""
