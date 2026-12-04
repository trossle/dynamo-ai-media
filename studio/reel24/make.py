import sys; sys.path.insert(0, "/home/claude")
from storylib import *
D = "/home/claude/reel24"
LINES = [
 [("The",.08,.24),("famous",.32,.64),("red",.8,1.04),("phone",1.2,1.44),("between",1.52,1.84),("Washington",1.92,2.4),("and",2.48,2.56),("Moscow",2.72,3.36),("never",3.44,3.68),("existed.",3.8,4.9)],
 [("In",4.933,4.96),("October",5.04,5.44),("1962,",5.52,6.76),("during",6.8,6.96),("the",7.04,7.12),("Cuban",7.16,7.44),("Missile",7.52,7.68),("Crisis,",7.76,8.52),("messages",8.56,8.96),("between",9.16,9.36),("Kennedy",9.44,9.76),("and",9.84,9.92),("Khrushchev",10.0,10.48),("could",10.56,10.64),("take",10.72,10.88),("up",10.92,10.96),("to",11.04,11.2),("12",11.32,11.68),("hours",11.84,12.16),("to",12.24,12.32),("arrive.",12.44,13.32)],
 [("The",13.36,13.44),("world",13.52,13.76),("came",13.84,14.08),("close",14.16,14.4),("to",14.48,14.56),("nuclear",14.6,14.96),("war,",15.04,15.55),("and",15.573,15.6),("the",15.68,15.76),("two",15.84,16.0),("leaders",16.16,16.32),("could",16.4,16.56),("not",16.64,16.8),("reach",16.88,17.04),("each",17.12,17.2),("other",17.32,17.44),("quickly.",17.52,18.36)],
 [("So",18.4,18.72),("in",18.8,18.88),("1963,",18.92,20.21),("they",20.267,20.32),("built",20.44,20.56),("a",20.64,20.72),("direct",20.96,21.2),("line.",21.56,21.96),("Not",22.0,22.08),("a",22.16,22.24),("phone.",22.56,22.92),("Teletype",22.96,23.44),("machines.",23.52,24.44)],
 [("The",24.48,24.56),("first",24.64,24.88),("message",25.04,25.2),("from",25.28,25.36),("Washington",25.44,25.92),("was",26.0,26.08),("a",26.24,26.35),("typing",26.453,26.56),("test:",26.64,27.44),('"The',27.58,27.6),("quick",27.68,27.84),("brown",27.92,28.24),("fox",28.44,28.64),("jumped",28.72,28.96),("over",29.04,29.2),("the",29.28,29.36),("lazy",29.52,29.68),("dog's",29.76,30.08),('back."',30.24,30.96)],
 [("Because",31.04,31.28),("when",31.32,31.36),("it",31.44,31.52),("matters,",31.56,32.2),("a",32.24,32.32),("message",32.52,32.72),("can't",32.8,33.04),("wait",33.12,33.28),("12",33.36,33.6),("hours.",33.68,34.44)],
 [("Your",34.613,34.64),("customers",34.72,35.2),("can't",35.28,35.44),("wait",35.52,35.6),("either.",35.68,36.28),("Dynamo",36.32,36.72),("AI",36.8,37.12),("answers",37.2,37.6),("every",37.68,37.92),("call",38.0,38.24),("on",38.28,38.32),("the",38.4,38.56),("first",38.68,38.8),("ring,",38.88,39.31),("and",39.333,39.36),("calls",39.44,39.68),("new",39.76,39.84),("leads",40.0,40.16),("back",40.24,40.32),("within",40.4,40.56),("a",40.72,40.91),("minute.",41.093,41.32)],
 [("Try",41.493,41.52),("it",41.6,41.68),("free,",41.76,42.21),("for",42.267,42.32),("10",42.4,42.48),("minutes.",42.56,43.12)],
]
HL = {"red","never","existed","1962","12","hours","nuclear","war","1963","direct","line","not","phone","teletype","quick","brown","fox","matters","dynamo","ai","every","first","minute","free","10"}
def kf(wt):
    K = {"red": wt(0,"red"), "never": wt(0,"never"), "oct": wt(1,"October"), "msg": wt(1,"messages"), "ken": wt(1,"Kennedy"), "khr": wt(1,"Khrushchev"),
         "h12": wt(1,"12"), "arrive": wt(1,"arrive"), "world": wt(2,"world"), "war": wt(2,"war"), "leaders": wt(2,"leaders"), "quickly": wt(2,"quickly"),
         "yr": wt(3,"1963"), "direct": wt(3,"direct"), "notp": wt(3,"Not"), "tele": wt(3,"Teletype"),
         "fmsg": wt(4,"first"), "test": wt(4,"test"), "quick": wt(4,'"The'), "back": wt(4,'back."'),
         "matters": wt(5,"matters"), "wait": wt(5,"wait"), "h12b": wt(5,"12"),
         "dyn": wt(6,"Dynamo"), "247": wt(6,"every"), "first": wt(6,"first"), "hindi": wt(6,"calls"), "eng": wt(6,"leads"), "reg": wt(6,"minute")}
    return K, [K["never"], K["oct"], K["h12"], K["war"], K["yr"], K["notp"], K["quick"], K["h12b"], K["dyn"], K["first"]]
S, K = timeline(D, LINES, HL, kf, tail=1.6)

CSS = """.nv{background:radial-gradient(ellipse at 50% 38%,#10324C,#050B16 72%)}
.mono{font-family:'DejaVu Sans Mono',monospace}
.lab{font-weight:800;letter-spacing:6px;color:#7FD8E8;text-align:center}
.stamp{border:10px solid #3FE6F0;border-radius:24px;color:#3FE6F0;font-weight:900;letter-spacing:4px;text-align:center;background:rgba(5,11,22,.88)}
.city{position:absolute;width:300px;text-align:center}
.city .dot{width:70px;height:70px;border-radius:50%;margin:0 auto 18px;background:#3FE6F0;box-shadow:0 0 40px #3FE6F0}
.city .nm{font-weight:900;font-size:46px;letter-spacing:3px}"""
PHONE = '''<svg width="460" height="400" viewBox="0 0 560 504"><path d="M70 470 L120 220 C130 180 160 168 200 168 L360 168 C400 168 430 180 440 220 L490 470 Z" fill="#5B6E82"/>
<path d="M70 470 L490 470 L480 496 L80 496 Z" fill="#3B4A5A"/><circle cx="280" cy="318" r="130" fill="#D7E3EC"/><circle cx="280" cy="318" r="46" fill="#5B6E82"/>
<path d="M40 120 C40 60 100 40 150 60 L410 60 C460 40 520 60 520 120 L520 150 C520 170 480 176 470 150 L440 110 L120 110 L90 150 C80 176 40 170 40 150 Z" fill="#5B6E82" stroke="#3B4A5A" stroke-width="6"/></svg>'''
A = f'''<div id="sA" class="sc nv">
<div id="aQ" class="abs lab" style="left:0;right:0;top:250px;font-size:56px;opacity:0">THE "RED PHONE"</div>
<div id="aSub" class="abs" style="left:0;right:0;top:340px;text-align:center;font-size:40px;color:#9FB6CC;opacity:0">Washington ⇄ Moscow</div>
<div id="aP" class="abs" style="left:310px;top:520px">{PHONE}</div>
<div id="aSt" class="abs stamp" style="left:300px;right:300px;top:700px;padding:16px 10px;font-size:110px;opacity:0;transform:rotate(-8deg)">MYTH</div></div>'''
B = f'''<div id="sB" class="sc nv">
<div id="bY" class="big" style="top:170px;font-size:170px;opacity:0"><span class="gtext">OCT 1962</span></div>
<div class="city" style="left:60px;top:520px"><div class="dot"></div><div class="nm">WASHINGTON</div><div id="bK" style="font-size:36px;color:#CFE9F5;opacity:0">Kennedy</div></div>
<div class="city" style="left:720px;top:520px"><div class="dot" style="background:#1670E0;box-shadow:0 0 40px #1670E0"></div><div class="nm">MOSCOW</div><div id="bH" style="font-size:36px;color:#CFE9F5;opacity:0">Khrushchev</div></div>
<div class="abs" style="left:250px;right:250px;top:552px;border-top:6px dashed rgba(127,216,232,.35)"></div>
<div id="bEnv" class="abs" style="left:240px;top:500px;font-size:90px;opacity:0">✉️</div>
<div id="bClk" class="abs mono" style="left:0;right:0;top:860px;text-align:center;font-size:150px;font-weight:700;opacity:0">00:00</div>
<div id="bHr" class="abs lab" style="left:0;right:0;top:1050px;font-size:44px;opacity:0">UP TO 12 HOURS</div></div>'''
C = f'''<div id="sC" class="sc" style="background:radial-gradient(ellipse at 50% 38%,#0F2A44,#03070F 72%)">
<div id="cPulse" class="abs" style="left:140px;top:240px;width:800px;height:800px;border-radius:50%"></div>
<div id="cW" class="abs stamp" style="left:110px;right:110px;top:470px;padding:22px 10px;font-size:64px;opacity:0;transform:rotate(-4deg)">CLOSE TO<br>NUCLEAR WAR</div>
<div class="abs" style="left:90px;right:90px;top:860px;display:flex;justify-content:space-between;align-items:center">
<span id="cL1" class="chip" style="opacity:0">Kennedy</span><span id="cX" style="font-size:80px;font-weight:900;color:#9FB6CC;opacity:0">· · · ✕ · · ·</span><span id="cL2" class="chip" style="opacity:0">Khrushchev</span></div></div>'''
TT = '''<div class="abs" style="left:0;top:0;width:640px;height:380px;border-radius:40px 40px 30px 30px;background:linear-gradient(170deg,#2E3E50,#141D29);box-shadow:0 40px 80px rgba(0,0,0,.6)"></div>
<div class="abs" style="left:60px;top:-150px;width:520px;height:220px;background:#EEF8FB;border-radius:6px;box-shadow:0 10px 30px rgba(0,0,0,.4)"></div>
<div class="abs" style="left:40px;top:60px;width:560px;height:60px;border-radius:30px;background:#0B1018"></div>
<div class="abs" style="left:50px;top:160px;width:540px;display:grid;grid-template-columns:repeat(10,1fr);gap:12px">''' + "".join('<span style="height:40px;border-radius:50%;background:#D7E3EC"></span>' for _ in range(30)) + '</div>'
D_ = f'''<div id="sD" class="sc nv">
<div id="dY" class="big" style="top:170px;font-size:200px;opacity:0"><span class="gtext">1963</span></div>
<div id="dLine" class="abs lab" style="left:0;right:0;top:420px;font-size:46px;opacity:0">A DIRECT LINE</div>
<div id="dTT" class="abs" style="left:220px;top:760px;opacity:0">{TT}</div>
<div id="dSt" class="abs stamp" style="left:200px;right:200px;top:560px;padding:16px 10px;font-size:66px;opacity:0;transform:rotate(-5deg)">NOT A PHONE</div></div>'''
E = f'''<div id="sE" class="sc nv">
<div id="eLab" class="abs lab" style="left:0;right:0;top:220px;font-size:42px;opacity:0">FIRST MESSAGE · WASHINGTON → MOSCOW</div>
<div id="ePaper" class="abs mono" style="left:110px;right:110px;top:330px;min-height:640px;padding:50px 54px;background:#EEF8FB;color:#0B1B2E;border-radius:10px;box-shadow:0 40px 80px rgba(0,0,0,.6);font-size:58px;font-weight:700;line-height:1.35;opacity:0"><span id="eTxt"></span><span id="eCur">▌</span></div></div>'''
F = f'''<div id="sF" class="sc" style="background:radial-gradient(ellipse at 50% 38%,#0E3550,#050B16 70%)">
<div id="fA" class="big mono" style="top:360px;font-size:180px;font-weight:700;opacity:0">12 hrs</div>
<div id="fStrike" class="abs" style="left:200px;top:450px;height:16px;width:0;background:#3FE6F0;border-radius:8px;transform:rotate(-8deg)"></div>
<div id="fB" class="big" style="top:700px;font-size:110px;opacity:0">When it matters,<br><span class="gtext">answer now.</span></div></div>'''
SC = A + B + C + D_ + E + F
JS = r'''
  const pop=(id,t,a)=>{const p=seg(t,a-0.05,a+0.25);$(id).style.opacity=p;$(id).style.transform=`scale(${p>0?back(p):0})`;return p;};
  const fade=(id,t,a)=>{$(id).style.opacity=seg(t,a-0.1,a+0.25);};
  const stamp=(id,t,a,rot)=>{const s=seg(t,a-0.05,a+0.15);$(id).style.opacity=s;$(id).style.transform=`rotate(${rot}deg) scale(${s>0?2.2-1.2*eo(s):2.2})`;};
  if(inA){fade('aQ',t,K.red-0.3);fade('aSub',t,K.red+0.6);$('aP').style.opacity=1-0.6*seg(t,K.never,K.never+0.3);stamp('aSt',t,K.never,-8);$('sA').style.transform+=` scale(${1+0.04*t/5})`;}
  if(inB){pop('bY',t,K.oct);fade('bK',t,K.ken);fade('bH',t,K.khr);const e=seg(t,K.msg,S.C-0.2);$('bEnv').style.opacity=t>=K.msg?1:0;$('bEnv').style.left=(240+500*e)+'px';
    const h=12*eio(seg(t,K.msg,K.arrive));$('bClk').style.opacity=seg(t,K.msg,K.msg+0.3);const hh=Math.floor(h),mm=Math.floor((h-hh)*60);$('bClk').textContent=String(hh).padStart(2,'0')+':'+String(mm).padStart(2,'0');fade('bHr',t,K.h12);}
  if(inC){const pl=0.5+0.5*Math.sin((t-S.C)*7);$('cPulse').style.background=`radial-gradient(circle,rgba(63,230,240,${0.10+0.12*pl}),transparent 65%)`;stamp('cW',t,K.war-0.4,-4);
    fade('cL1',t,K.leaders);fade('cL2',t,K.leaders+0.15);fade('cX',t,K.quickly-0.4);}
  if(inD){pop('dY',t,K.yr);fade('dLine',t,K.direct);const tt=seg(t,K.direct,K.direct+0.6);$('dTT').style.opacity=tt;$('dTT').style.transform=`translateY(${(1-eo(tt))*120}px)`;stamp('dSt',t,K.notp,-5);
    $('dSt').style.opacity=seg(t,K.notp-0.05,K.notp+0.15)*(1-seg(t,K.tele+0.2,K.tele+0.5));}
  if(inE){fade('eLab',t,S.E+0.1);fade('ePaper',t,S.E+0.2);const msg="THE QUICK BROWN FOX JUMPED OVER THE LAZY DOG'S BACK 1234567890";
    const n=Math.floor(msg.length*seg(t,K.quick,K.back+0.9));$('eTxt').textContent=msg.slice(0,n);$('eCur').style.opacity=(Math.floor(t*4)%2)?1:0.2;}
  if(inF){pop('fA',t,S.F+0.05);$('fStrike').style.width=(680*eo(seg(t,K.matters-0.2,K.matters+0.2)))+'px';pop('fB',t,K.matters+0.1);}
'''
page(D, CSS, SC, JS, g247="24×7", chips=("First ring", "Leads called back", "Within a minute"))
