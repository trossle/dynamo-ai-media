import sys; sys.path.insert(0, "/home/claude")
from storylib import *
D = "/home/claude/reel23"
W = lambda s: [tuple([d, a, b]) for d, a, b in s]
LINES = [
 [("In",.08,.24),("1995,",.32,1.84),("",.72,1.84),("answering",1.96,2.24),("your",2.32,2.4),("mobile",2.48,2.72),("phone",2.88,3.2),("could",3.28,3.36),("cost",3.44,3.68),("you",3.8,3.92),("₹16",4.08,4.8),("a",4.88,5.04),("minute.",5.2,5.92)],
 [("On",5.96,6.0),("July",6.08,6.32),("31,",6.4,7.12),("1995,",7.16,8.4),("West",8.52,8.64),("Bengal's",8.68,9.2),("Chief",9.32,9.44),("Minister,",9.52,10.0),("Jyoti",10.08,10.32),("Basu,",10.4,10.96),("picked",11.04,11.12),("up",11.2,11.28),("a",11.32,11.36),("Nokia",11.44,11.84),("phone",11.96,12.08),("in",12.16,12.24),("Kolkata.",12.4,13.04)],
 [("He",13.12,13.2),("called",13.28,13.36),("the",13.44,13.52),("Union",13.6,13.84),("Communications",13.92,14.56),("Minister,",14.64,15.2),("Sukh",15.24,15.44),("Ram,",15.6,15.84),("in",15.92,16.0),("Delhi.",16.08,16.64),("It",16.72,16.8),("was",16.88,16.96),("India's",17.04,17.52),("first",17.68,17.84),("mobile",17.92,18.24),("phone",18.36,18.48),("call.",18.56,19.17)],
 [("At",19.227,19.28),("peak",19.36,19.52),("time,",19.6,20.04),("a",20.08,20.16),("minute",20.28,20.4),("cost",20.48,20.72),("₹16.80.",20.8,22.96)],
 [("And",23.1,23.12),("back",23.2,23.36),("then,",23.44,23.92),("even",24.04,24.16),("receiving",24.28,24.64),("a",24.72,24.8),("call",24.88,25.04),("was",25.12,25.2),("charged.",25.28,26.0)],
 [("Today,",26.24,26.5),("a",26.533,26.56),("call",26.64,26.8),("costs",26.88,27.2),("almost",27.36,27.52),("nothing.",27.84,28.19),("But",28.213,28.24),("a",28.28,28.32),("call",28.4,28.56),("nobody",28.64,29.04),("answers",29.12,29.6),("can",29.68,29.84),("still",29.92,30.16),("cost",30.28,30.4),("you",30.48,30.52),("the",30.56,30.64),("customer.",31.04,31.45)],
 [("That's",31.52,31.92),("Dynamo",32.0,32.48),("AI:",32.56,33.39),("every",33.493,33.6),("call",33.72,33.84),("answered,",33.92,34.43),("on",34.453,34.48),("the",34.56,34.64),("first",34.72,34.96),("ring,",35.04,35.4),("for",35.44,35.6),("₹4",35.68,36.24),("a",36.28,36.32),("minute.",36.4,36.88)],
 [("Try",36.96,37.12),("it",37.2,37.28),("free,",37.36,37.81),("for",37.867,37.92),("10",38.0,38.08),("minutes.",38.16,38.72)],
]
HL = {"1995","₹16","31","first","₹16.80","receiving","charged","nobody","answers","customer","dynamo","ai","every","answered","₹4","free","10"}
def kf(wt):
    K = {"yr": wt(0,"1995"), "r16": wt(0,"₹16"), "jul": wt(1,"July"), "basu": wt(1,"Jyoti"), "nokia": wt(1,"Nokia"), "kol": wt(1,"Kolkata"),
         "called": wt(2,"called"), "sukh": wt(2,"Sukh"), "delhi": wt(2,"Delhi"), "india": wt(2,"India's"), "peak": wt(3,"peak"), "rate": wt(3,"₹16.80"),
         "recv": wt(4,"receiving"), "charged": wt(4,"charged"), "today": wt(5,"Today"), "nothing": wt(5,"nothing"), "nobody": wt(5,"nobody"), "cust": wt(5,"customer"),
         "dyn": wt(6,"Dynamo"), "247": wt(6,"₹4"), "first": wt(6,"first"), "hindi": wt(6,"every"), "eng": wt(6,"answered"), "reg": wt(6,"ring")}
    return K, [K["yr"], K["r16"], K["kol"], K["delhi"], K["india"], K["rate"], K["charged"], K["cust"], K["dyn"], K["first"]]
S, K = timeline(D, LINES, HL, kf)

CSS = """.nv{background:radial-gradient(ellipse at 50% 38%,#10324C,#050B16 72%)}
.mono{font-family:'DejaVu Sans Mono',monospace}
.lab{font-weight:800;letter-spacing:6px;color:#7FD8E8;text-align:center}
.stamp{border:10px solid #3FE6F0;border-radius:24px;color:#3FE6F0;font-weight:900;letter-spacing:4px;text-align:center;background:rgba(5,11,22,.88)}
.lcd{background:#9FC7B0;color:#11241A;border-radius:14px;box-shadow:inset 0 0 0 6px #6E9480}"""
def brick(i, scale=1.0):
    # a generic 1990s handset (no brand marks)
    return f'''<div id="{i}" class="abs" style="width:300px;height:620px;transform-origin:50% 100%">
<div class="abs" style="left:200px;top:-120px;width:34px;height:150px;border-radius:14px;background:#1B2533"></div>
<div class="abs" style="inset:0;border-radius:60px 60px 70px 70px;background:linear-gradient(160deg,#3A4656,#151C27);box-shadow:0 40px 80px rgba(0,0,0,.6),inset 0 2px 0 rgba(255,255,255,.15)"></div>
<div class="abs" style="left:120px;top:40px;width:60px;height:10px;border-radius:5px;background:#0B1018"></div>
<div id="{i}lcd" class="abs lcd mono" style="left:40px;top:80px;width:220px;height:170px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:700;font-size:34px;line-height:1.15;text-align:center"></div>
<div class="abs" style="left:40px;top:290px;width:220px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px">{"".join('<span style="height:46px;border-radius:14px;background:#0F151F;box-shadow:inset 0 2px 0 rgba(255,255,255,.08)"></span>' for _ in range(12))}</div></div>'''
A = f'''<div id="sA" class="sc nv">
<div id="aY" class="big" style="top:180px;font-size:230px;opacity:0"><span class="gtext">1995</span></div>
<svg id="aRing" class="abs" style="left:0;top:0" width="1080" height="1400"></svg>
<div class="abs" style="left:390px;top:560px">{brick("aP")}</div>
<div id="aTag" class="abs" style="left:0;right:0;top:1230px;text-align:center;opacity:0"><span class="chip">Incoming call · you pay too</span></div></div>'''
B = f'''<div id="sB" class="sc nv">
<div id="bCal" class="abs" style="left:300px;top:200px;width:480px;height:440px;border-radius:24px;background:#EEF8FB;box-shadow:0 40px 80px rgba(0,0,0,.6);overflow:hidden;opacity:0">
<div style="height:110px;background:linear-gradient(120deg,#12D8D0,#0BB2E0 45%,#1670E0);display:flex;align-items:center;justify-content:center;font-size:52px;font-weight:900;color:#04263F;letter-spacing:6px">JULY 1995</div>
<div style="text-align:center;font-size:250px;font-weight:900;color:#0B1B2E;line-height:330px">31</div></div>
<div id="bCard" class="card" style="top:720px;opacity:0"><div style="font-size:30px;color:#9FB6CC;font-weight:700">Calling from Kolkata</div>
<div style="font-size:60px;font-weight:900;margin-top:6px">Jyoti Basu</div><div style="font-size:34px;color:#CFE9F5;margin-top:4px">Chief Minister, West Bengal</div></div>
<div id="bPin" class="abs" style="left:0;right:0;top:1040px;text-align:center;opacity:0"><span class="chip">📍 Kolkata</span></div></div>'''
C = f'''<div id="sC" class="sc nv">
<svg class="abs" style="left:0;top:0" width="1080" height="1400"><path id="cArc" d="M760 980 Q 520 360 300 560" fill="none" stroke="#3FE6F0" stroke-width="10" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/></svg>
<div class="abs" style="left:720px;top:940px;width:80px;height:80px;border-radius:50%;background:#3FE6F0;box-shadow:0 0 40px #3FE6F0"></div>
<div class="abs lab" style="left:600px;top:1040px;width:320px;font-size:44px">KOLKATA</div>
<div id="cD" class="abs" style="left:260px;top:520px;width:80px;height:80px;border-radius:50%;background:#1670E0;box-shadow:0 0 40px #1670E0;opacity:0"></div>
<div id="cDl" class="abs" style="left:80px;top:630px;width:440px;opacity:0"><div class="lab" style="font-size:44px">DELHI</div><div style="text-align:center;font-size:40px;font-weight:700;color:#CFE9F5;margin-top:8px">Sukh Ram</div><div style="text-align:center;font-size:30px;color:#9FB6CC">Communications Minister</div></div>
<div id="cSt" class="abs stamp" style="left:120px;right:120px;top:200px;padding:20px 10px;font-size:58px;opacity:0;transform:rotate(-4deg)">INDIA'S FIRST<br>MOBILE CALL</div></div>'''
D_ = f'''<div id="sD" class="sc nv">
<div id="dLab" class="abs lab" style="left:0;right:0;top:300px;font-size:46px;opacity:0">PEAK RATE · 1995</div>
<div id="dNum" class="big" style="top:440px;font-size:260px;letter-spacing:-10px">₹0.00</div>
<div id="dPer" class="big" style="top:740px;font-size:90px;color:#9FB6CC;opacity:0">per minute</div>
<div class="abs" style="left:140px;right:140px;top:940px;height:40px;border-radius:20px;background:rgba(255,255,255,.1)"><div id="dBar" style="height:100%;width:0;border-radius:20px;background:linear-gradient(120deg,#12D8D0,#0BB2E0 45%,#1670E0)"></div></div></div>'''
E = f'''<div id="sE" class="sc nv">
<div class="abs" style="left:390px;top:300px">{brick("eP")}</div>
<svg id="eRing" class="abs" style="left:0;top:0" width="1080" height="1400"></svg>
<div id="eSt" class="abs stamp" style="left:130px;right:130px;top:1000px;padding:20px 10px;font-size:62px;opacity:0;transform:rotate(-5deg)">INCOMING = CHARGED</div></div>'''
F = f'''<div id="sF" class="sc" style="background:radial-gradient(ellipse at 50% 38%,#0E3550,#050B16 70%)">
<div id="fT" class="big" style="top:200px;font-size:120px;opacity:0">Today</div>
<div id="fPh" class="abs" style="left:330px;top:400px;width:420px;height:760px;border-radius:70px;background:#0B1520;border:8px solid #2A5A80;box-shadow:0 40px 90px rgba(0,0,0,.6);padding:60px 34px">
<div style="font-size:30px;color:#9FB6CC;font-weight:700;text-align:center">Your business line</div>
<div id="fSt" style="margin-top:40px;font-size:54px;font-weight:900;text-align:center">Ringing…</div>
<div id="fX" style="margin:60px auto 0;width:180px;height:180px;border-radius:50%;background:#123049;display:flex;align-items:center;justify-content:center;font-size:120px;color:#fff;font-weight:900">✕</div>
<div id="fC" style="margin-top:50px;font-size:34px;color:#CFE9F5;text-align:center;opacity:0">Customer called<br>someone else</div></div></div>'''
SC = A + B + C + D_ + E + F
JS = r'''
  const waves=(svg,x,y,t0,t,col,maxr)=>{let h='';if(t>=t0)for(let k=0;k<4;k++){const p=((t-t0)*0.9+k/4)%1;const r=40+p*maxr;h+=`<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${col}" stroke-width="${8*(1-p)+2}" opacity="${(1-p)*0.8}"/>`;}$(svg).innerHTML=h;};
  const pop=(id,t,a,sc=true)=>{const p=seg(t,a-0.05,a+0.25);$(id).style.opacity=p;if(sc)$(id).style.transform=`scale(${p>0?back(p):0})`;return p;};
  const stamp=(id,t,a,rot)=>{const s=seg(t,a-0.05,a+0.15);$(id).style.opacity=s;$(id).style.transform=`rotate(${rot}deg) scale(${s>0?2.2-1.2*eo(s):2.2})`;};
  const shake=(id,t,on)=>{$(id).style.transform=on?`rotate(${Math.sin(t*55)*4}deg)`:'none';};
  if(inA){pop('aY',t,K.yr);const ringing=t<K.r16+1.2;shake('aP',t,ringing);if(ringing)waves('aRing',540,840,0.2,t,'rgba(63,230,240,.5)',420);else $('aRing').innerHTML='';
    const m=seg(t,K.r16,K.r16+1.0);$('aPlcd').innerHTML=t<K.r16?'INCOMING<br>CALL':`₹${(16*m).toFixed(2)}<br><span style="font-size:24px">per min</span>`;
    $('aTag').style.opacity=seg(t,K.r16+0.3,K.r16+0.6);$('sA').style.transform+=` scale(${1+0.04*t/5})`;}
  if(inB){pop('bCal',t,K.jul);const c=seg(t,K.basu-0.1,K.basu+0.3);$('bCard').style.opacity=c;$('bCard').style.transform=`translateY(${(1-eo(c))*80}px)`;
    pop('bPin',t,K.kol);}
  if(inC){const p=eio(seg(t,K.called,K.sukh+0.2));$('cArc').style.strokeDashoffset=1400*(1-p);$('cD').style.opacity=seg(t,K.sukh,K.sukh+0.2);
    $('cDl').style.opacity=seg(t,K.sukh,K.sukh+0.3);stamp('cSt',t,K.india,-4);}
  if(inD){$('dLab').style.opacity=seg(t,K.peak-0.2,K.peak+0.2);const r=eio(seg(t,K.peak,K.rate+0.3));$('dNum').innerHTML='<span class="gtext">₹'+(16.8*r).toFixed(2)+'</span>';
    $('dPer').style.opacity=seg(t,K.rate,K.rate+0.3);$('dBar').style.width=(100*r)+'%';}
  if(inE){const ringing=t<K.charged;shake('eP',t,ringing);if(ringing)waves('eRing',540,580,S.E,t,'rgba(63,230,240,.5)',380);else $('eRing').innerHTML='';
    $('ePlcd').innerHTML=t<K.recv?'INCOMING<br>CALL':'RECEIVING<br>IS BILLED';stamp('eSt',t,K.charged,-5);}
  if(inF){pop('fT',t,K.today);const miss=t>=K.nobody+0.3;$('fSt').textContent=miss?'No answer':'Ringing…';$('fSt').style.color=miss?'#9FB6CC':'#fff';
    $('fPh').style.transform=miss?'none':`rotate(${Math.sin(t*50)*2}deg)`;$('fX').style.opacity=seg(t,K.nobody+0.2,K.nobody+0.5);$('fC').style.opacity=seg(t,K.cust-0.3,K.cust);}
'''
page(D, CSS, SC, JS, g247="₹4/min")
