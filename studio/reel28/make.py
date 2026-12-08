import sys; sys.path.insert(0, "/home/claude")
from storylib import *
from wordlines import load
D = "/home/claude/reel28"
SUB = {(1, 1): "3,", (1, 2): "1992.", (1, 3): "", (2, 12): "2", (4, 5): "160", (4, 6): "", (4, 7): "", (7, 4): "10"}
LINES = load(f"{D}/words.txt", SUB)
HL = {"first", "text", "merry", "christmas.", "1992.", "computer.", "vodafone,", "2", "kilos.", "couldn't", "reply.", "160", "instant.", "message", "customer.", "dynamo", "ai", "whatsapp,", "free,", "10"}
def kf(wt):
    K = {"txt": wt(0, "text"), "mc": wt(0, "Merry"), "dec": wt(1, "December"), "yr": wt(1, "1992"), "eng": wt(1, "Engineer"), "typed": wt(1, "typed"), "comp": wt(1, "computer"),
         "went": wt(2, "went"), "rj": wt(2, "Richard"), "voda": wt(2, "Vodafone"), "wgh": wt(2, "weighed"), "kg": wt(2, "kilos"),
         "read": wt(3, "read"), "cant": wt(3, "couldn't"), "phones": wt(3, "Phones"),
         "early": wt(4, "Early"), "n160": wt(4, "160"), "short": wt(4, "Short"), "simple": wt(4, "simple"), "inst": wt(4, "instant"),
         "today": wt(5, "Today"), "msg": wt(5, "message"), "cust": wt(5, "customer"),
         "dyn": wt(6, "Dynamo"), "247": wt(6, "answers"), "first": wt(6, "answers"), "hindi": wt(6, "every"), "eng2": wt(6, "WhatsApp"), "reg": wt(6, "automatically")}
    K["eng_"] = K.pop("eng"); K["eng"] = K.pop("eng2")
    return K, [K["mc"], K["yr"], K["kg"], K["cant"], K["n160"], K["inst"], K["dyn"]]
S, K = timeline(D, LINES, HL, kf, tail=1.8)

CSS = """.nv{background:radial-gradient(ellipse at 50% 38%,#10324C,#050B16 72%)}
.lab{font-weight:800;letter-spacing:5px;color:#7FD8E8;text-align:center}
.stamp{border:10px solid #3FE6F0;border-radius:24px;color:#3FE6F0;font-weight:900;letter-spacing:4px;text-align:center;background:rgba(5,11,22,.88)}
.ph{position:absolute;width:360px;height:760px;border-radius:70px 70px 60px 60px;background:linear-gradient(160deg,#2A3D52,#121F2E);border:4px solid #3A5470;box-shadow:0 40px 80px rgba(0,0,0,.6)}
.ph .ant{position:absolute;right:50px;top:-120px;width:34px;height:140px;border-radius:14px;background:#2A3D52;border:4px solid #3A5470}
.ph .lcd{position:absolute;left:40px;right:40px;top:90px;height:300px;border-radius:16px;background:#9FE8E4;box-shadow:inset 0 0 30px rgba(0,60,70,.45);color:#06323A;font-family:'DejaVu Sans Mono',monospace;font-weight:700;padding:22px;font-size:30px;line-height:1.25}
.ph .keys{position:absolute;left:46px;right:46px;top:440px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.ph .keys span{height:58px;border-radius:18px;background:#3A5470}"""
def phone(id, left, top, lcd, scale=1):
    return f'<div id="{id}" class="ph" style="left:{left}px;top:{top}px;transform:scale({scale})"><div class="ant"></div><div class="lcd">{lcd}</div><div class="keys">' + "<span></span>" * 12 + '</div></div>'
A = f'''<div id="sA" class="sc nv">
<div id="aL" class="abs lab" style="left:0;right:0;top:200px;font-size:52px;opacity:0">THE FIRST TEXT MESSAGE</div>
{phone("aP", 360, 400, '<div style="font-size:24px">1 NEW MESSAGE</div><div id="aT" style="font-size:44px;margin-top:26px;line-height:1.15"></div>')}</div>'''
B = f'''<div id="sB" class="sc nv">
<div id="bY" class="big" style="top:200px;font-size:170px;opacity:0"><span class="gtext">3 DEC 1992</span></div>
<div id="bM" class="abs" style="left:170px;right:170px;top:470px;opacity:0">
<div style="height:440px;border-radius:26px;background:#1A2A3C;border:6px solid #3A5470;padding:30px;box-shadow:0 40px 80px rgba(0,0,0,.6)">
<div style="height:100%;border-radius:10px;background:#04121E;padding:30px;font-family:'DejaVu Sans Mono',monospace;font-size:52px;font-weight:700;color:#3FE6F0">&gt; <span id="bT"></span><span id="bC">▌</span></div></div>
<div style="width:140px;height:70px;margin:0 auto;background:#2A3D52"></div><div style="width:340px;height:24px;margin:0 auto;border-radius:12px;background:#3A5470"></div></div>
<div id="bE" class="abs lab" style="left:0;right:0;top:1040px;font-size:44px;opacity:0">ENGINEER NEIL PAPWORTH</div></div>'''
C = f'''<div id="sC" class="sc nv">
<div id="cL" class="abs lab" style="left:0;right:0;top:190px;font-size:44px;opacity:0">TO RICHARD JARVIS · VODAFONE</div>
<div id="cEnv" class="abs" style="left:0;top:0;font-size:120px;opacity:0">✉️</div>
{phone("cP", 360, 420, '<div style="font-size:24px">1 NEW MESSAGE</div><div style="font-size:44px;margin-top:26px">MERRY<br>CHRISTMAS</div>')}
<div id="cKg" class="abs" style="left:640px;top:880px;width:260px;height:260px;border-radius:50%;background:linear-gradient(120deg,#12D8D0,#0BB2E0 45%,#1670E0);color:#04263F;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;box-shadow:0 20px 60px rgba(18,216,208,.4)">
<div style="font-size:30px;font-weight:800;letter-spacing:2px">ABOUT</div><div style="font-size:110px;font-weight:900;line-height:1">2 kg</div></div></div>'''
D_ = f'''<div id="sD" class="sc nv">
{phone("dP", 360, 330, '<div style="font-size:44px;margin-top:8px">MERRY<br>CHRISTMAS</div><div id="dR" style="margin-top:46px;display:inline-block;padding:6px 16px;border:3px solid #06323A;border-radius:10px;font-size:30px">REPLY</div>')}
<div id="dSt" class="abs stamp" style="left:230px;right:230px;top:620px;padding:16px 10px;font-size:84px;opacity:0;transform:rotate(-6deg)">NO REPLY</div>
<div id="dL" class="abs" style="left:0;right:0;top:1160px;text-align:center;font-size:50px;font-weight:800;color:#CFE9F5;opacity:0">Phones couldn't send texts yet.</div></div>'''
E = f'''<div id="sE" class="sc nv">
<div id="eL" class="abs lab" style="left:0;right:0;top:220px;font-size:46px;opacity:0">EARLY TEXTS: UP TO</div>
<div id="eN" class="big mono" style="top:300px;font-size:260px;opacity:0"><span class="gtext" id="eC">0</span></div>
<div id="eL2" class="abs lab" style="left:0;right:0;top:580px;font-size:46px;opacity:0">CHARACTERS</div>
<div class="abs" style="left:150px;right:150px;top:690px;height:34px;border-radius:17px;background:#0E2236;border:3px solid #2A5A80;overflow:hidden"><div id="eBar" style="height:100%;width:0;background:linear-gradient(90deg,#12D8D0,#1670E0)"></div></div>
<div class="abs" style="left:0;right:0;top:830px;display:flex;justify-content:center;gap:26px">
<span id="w1" class="chip" style="opacity:0">Short.</span><span id="w2" class="chip" style="opacity:0">Simple.</span><span id="w3" class="chip" style="opacity:0;border-color:#3FE6F0;color:#3FE6F0">Instant.</span></div></div>'''
F = f'''<div id="sF" class="sc" style="background:radial-gradient(ellipse at 50% 38%,#0E3550,#050B16 70%)">
<div id="fA" class="big" style="top:250px;font-size:104px;opacity:0">A quick message<br>after a call</div>
<div id="fB" class="big" style="top:500px;font-size:104px;opacity:0"><span class="gtext">keeps the customer.</span></div>
<div id="fC" class="abs" style="left:150px;right:150px;top:740px;opacity:0">
<div style="font-size:24px;font-weight:700;letter-spacing:3px;color:#7FD8E8;margin-bottom:12px">EXAMPLE · WHATSAPP</div>
<div style="padding:26px 30px;border-radius:30px 30px 30px 8px;background:#EEF8FB;color:#0B1B2E;font-size:36px;font-weight:700;line-height:1.3">Thanks for calling! Here are the details you asked for. 📄</div></div></div>'''
SC = A + B + C + D_ + E + F
JS = r'''
  const pop=(id,t,a)=>{const p=seg(t,a-0.05,a+0.25);$(id).style.opacity=p;$(id).style.transform=`scale(${p>0?back(p):0})`;return p;};
  const fade=(id,t,a)=>{$(id).style.opacity=seg(t,a-0.1,a+0.25);};
  const rise=(id,t,a)=>{const p=seg(t,a-0.1,a+0.3);$(id).style.opacity=p;$(id).style.transform=`translateY(${(1-eo(p))*80}px)`;};
  const stamp=(id,t,a,rot)=>{const s=seg(t,a-0.05,a+0.15);$(id).style.opacity=s;$(id).style.transform=`rotate(${rot}deg) scale(${s>0?2.2-1.2*eo(s):2.2})`;};
  const typ=(id,txt,t,a,b)=>{$(id).innerHTML=txt.slice(0,Math.round(txt.length*seg(t,a,b))).replace('|','<br>');};
  if(inA){fade('aL',t,0.1);const p=seg(t,0,0.6);$('aP').style.transform=`translateY(${(1-eo(p))*300}px) rotate(${Math.sin(t*50)*2*(t>K.mc-0.3&&t<K.mc+0.3?1:0)}deg)`;typ('aT','MERRY|CHRISTMAS',t,K.mc-0.1,K.mc+0.9);}
  if(inB){pop('bY',t,K.dec);rise('bM',t,K.eng_-0.3);fade('bE',t,K.eng_);typ('bT','MERRY CHRISTMAS',t,K.typed,K.comp+0.4);$('bC').style.opacity=Math.floor(t*3)%2;}
  if(inC){fade('cL',t,K.rj);rise('cP',t,S.C);const p=eio(seg(t,K.went-0.2,K.rj+0.4));$('cEnv').style.opacity=p>0&&p<1?1:0;$('cEnv').style.left=(-100+620*p)+'px';$('cEnv').style.top=(300+260*Math.sin(p*3.14)*-0.6+300*p)+'px';
    pop('cKg',t,K.kg-0.2);}
  if(inD){rise('dP',t,S.D);$('dR').style.textDecoration=t>=K.cant?'line-through':'none';stamp('dSt',t,K.cant,-6);fade('dL',t,K.phones);}
  if(inE){fade('eL',t,K.early);pop('eN',t,K.early+0.2);const c=eio(seg(t,K.early+0.2,K.n160+0.3));$('eC').textContent=Math.round(160*c);$('eBar').style.width=(100*c)+'%';fade('eL2',t,K.n160);
    pop('w1',t,K.short);pop('w2',t,K.simple);pop('w3',t,K.inst);}
  if(inF){pop('fA',t,K.today);pop('fB',t,K.cust-0.4);rise('fC',t,K.msg);}
'''
page(D, CSS, SC, JS, g247="24×7", chips=("Every call", "WhatsApp follow-up", "Automatically"), endline="Every call answered.<br>Every caller followed up.")
