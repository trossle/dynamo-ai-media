import sys; sys.path.insert(0, "/home/claude")
from storylib import *
from wordlines import load
D = "/home/claude/reel25"
SUB = {(1, 3): "1878,", (1, 4): "", (2, 3): "1,", (2, 4): "1878,", (2, 5): "", (4, 8): "30", (7, 4): "10"}
LINES = load(f"{D}/words.txt", SUB)
HL = {"teenage", "boys", "terrible", "swore", "pranks", "fought", "1878", "emma", "nutt", "female", "calm", "patient", "stella",
      "30", "years", "voice", "business", "dynamo", "ai", "every", "first", "free", "10"}
def kf(wt):
    K = {"boys": wt(0, "boys"), "terr": wt(0, "terrible"), "bos": wt(1, "Boston"), "swore": wt(1, "swore"), "pranks": wt(1, "pranks"), "fought": wt(1, "fought"),
         "sept": wt(2, "September"), "bell": wt(2, "Alexander"), "emma": wt(2, "Emma"), "female": wt(2, "female"),
         "calm": wt(3, "calm"), "voice": wt(3, "voice"), "hours": wt(3, "Hours"), "stella": wt(3, "Stella"),
         "stayed": wt(4, "stayed"), "sw": wt(4, "switchboard"), "y30": wt(4, "30"),
         "vb": wt(5, "voice"), "bus": wt(5, "business"),
         "dyn": wt(6, "Dynamo"), "247": wt(6, "every"), "first": wt(6, "first"), "hindi": wt(6, "Hindi"), "eng": wt(6, "English"), "reg": wt(6, "regional")}
    return K, [K["terr"], K["swore"], K["sept"], K["emma"], K["stella"], K["y30"], K["bus"], K["dyn"], K["first"]]
S, K = timeline(D, LINES, HL, kf, tail=1.8)

CSS = """.nv{background:radial-gradient(ellipse at 50% 38%,#10324C,#050B16 72%)}
.lab{font-weight:800;letter-spacing:6px;color:#7FD8E8;text-align:center}
.stamp{border:10px solid #3FE6F0;border-radius:24px;color:#3FE6F0;font-weight:900;letter-spacing:4px;text-align:center;background:rgba(5,11,22,.88)}
.boy{position:absolute;width:250px;text-align:center}
.cameo{width:300px;height:380px;border-radius:50%;border:10px solid #3FE6F0;background:radial-gradient(ellipse at 50% 30%,#1C4A6B,#0A1B2C);overflow:hidden;position:relative;box-shadow:0 0 60px rgba(63,230,240,.35)}
.bad{display:inline-block;padding:22px 34px;border-radius:28px;background:#0E2236;border:3px solid #2A5A80;font-size:50px;font-weight:800;color:#fff}"""
# simple operator silhouette (head + headset + shoulders)
def person(col="#CFE9F5", hair="#7FD8E8", bun=False):
    b = f'<circle cx="150" cy="60" r="34" fill="{hair}"/>' if bun else ''
    return f'''<svg width="240" height="300" viewBox="0 0 300 380">{b}<circle cx="150" cy="140" r="70" fill="{col}"/>
<path d="M150 70 A72 72 0 0 0 78 130 L78 150" fill="none" stroke="{hair}" stroke-width="30" stroke-linecap="round"/>
<path d="M80 135 A70 70 0 0 1 220 135" fill="none" stroke="#0B1B2E" stroke-width="10"/><rect x="66" y="128" width="24" height="44" rx="10" fill="#0B1B2E"/>
<path d="M78 165 Q95 215 140 212" fill="none" stroke="#0B1B2E" stroke-width="8"/><circle cx="142" cy="212" r="9" fill="#0B1B2E"/>
<path d="M30 380 C30 270 90 235 150 235 C210 235 270 270 270 380 Z" fill="{col}"/></svg>'''
BOY = lambda: person("#9FB6CC", "#5B6E82")
EMMA = person("#EEF8FB", "#3FE6F0", True)
A = f'''<div id="sA" class="sc nv">
<div id="aL" class="abs lab" style="left:0;right:0;top:240px;font-size:42px;letter-spacing:3px;opacity:0">THE FIRST TELEPHONE OPERATORS</div>
<div id="b1" class="boy" style="left:90px;top:470px;opacity:0">{BOY()}</div>
<div id="b2" class="boy" style="left:415px;top:420px;opacity:0">{BOY()}</div>
<div id="b3" class="boy" style="left:740px;top:470px;opacity:0">{BOY()}</div>
<div id="aT" class="abs lab" style="left:0;right:0;top:830px;font-size:46px;opacity:0;color:#CFE9F5">TEENAGE BOYS</div>
<div id="aSt" class="abs stamp" style="left:200px;right:200px;top:600px;padding:16px 10px;font-size:100px;opacity:0;transform:rotate(-8deg)">TERRIBLE</div></div>'''
B = f'''<div id="sB" class="sc nv">
<div id="bY" class="big" style="top:200px;font-size:150px;opacity:0"><span class="gtext">BOSTON 1878</span></div>
<div class="abs" style="left:90px;right:90px;top:480px;display:flex;flex-direction:column;gap:34px;align-items:flex-start">
<div id="bb1" class="bad" style="opacity:0">🤬 Swore at callers</div>
<div id="bb2" class="bad" style="opacity:0;margin-left:120px">😜 Played pranks</div>
<div id="bb3" class="bad" style="opacity:0;margin-left:40px">👊 Fought on the job</div></div></div>'''
C = f'''<div id="sC" class="sc" style="background:radial-gradient(ellipse at 50% 38%,#0F3A55,#050B16 72%)">
<div id="cY" class="big" style="top:170px;font-size:130px;opacity:0"><span class="gtext">SEPT 1, 1878</span></div>
<div id="cB" class="abs" style="left:0;right:0;top:340px;text-align:center;font-size:42px;color:#9FB6CC;font-weight:700;opacity:0">Alexander Graham Bell hires…</div>
<div id="cCam" class="abs" style="left:390px;top:440px;opacity:0"><div class="cameo"><div style="position:absolute;left:30px;top:70px">{EMMA}</div></div></div>
<div id="cN" class="abs" style="left:0;right:0;top:870px;text-align:center;opacity:0"><div style="font-size:96px;font-weight:900;letter-spacing:-2px">EMMA NUTT</div>
<div style="font-size:40px;font-weight:700;color:#7FD8E8;margin-top:10px">World's first female telephone operator</div></div></div>'''
D_ = f'''<div id="sD" class="sc nv">
<svg id="dWave" class="abs" style="left:0;top:220px" width="1080" height="260"><path id="dPath" fill="none" stroke="#3FE6F0" stroke-width="10" stroke-linecap="round"/></svg>
<div id="dW" class="abs" style="left:0;right:0;top:500px;display:flex;justify-content:center;gap:24px"><span id="dw1" class="chip" style="opacity:0">Calm</span><span id="dw2" class="chip" style="opacity:0">Patient</span></div>
<div class="abs" style="left:110px;right:110px;top:680px;display:flex;justify-content:space-between;align-items:flex-start">
<div id="dE" style="text-align:center;opacity:0"><div class="cameo" style="width:250px;height:316px"><div style="position:absolute;left:10px;top:50px">{EMMA}</div></div><div style="font-size:48px;font-weight:900;margin-top:16px">Emma</div></div>
<div id="dPlus" style="align-self:center;text-align:center;font-size:36px;font-weight:700;color:#9FB6CC;opacity:0">hours<br>later<br><span style="font-size:90px;color:#3FE6F0">+</span></div>
<div id="dS" style="text-align:center;opacity:0"><div class="cameo" style="width:250px;height:316px"><div style="position:absolute;left:10px;top:50px">{person("#EEF8FB", "#0BB2E0", True)}</div></div><div style="font-size:48px;font-weight:900;margin-top:16px">Stella</div></div></div></div>'''
JACKS = "".join(f'<circle cx="{70+c*80}" cy="{70+r*70}" r="16" fill="#0B1018" stroke="#7FD8E8" stroke-width="4"/>' for r in range(4) for c in range(9))
E = f'''<div id="sE" class="sc nv">
<div id="eN" class="big" style="top:180px;font-size:260px;opacity:0"><span class="gtext" id="eNum">0</span></div>
<div id="eL" class="abs lab" style="left:0;right:0;top:460px;font-size:46px;opacity:0">YEARS AT THE SWITCHBOARD</div>
<div id="eSB" class="abs" style="left:130px;top:600px;opacity:0"><svg width="820" height="560" viewBox="0 0 820 560"><rect width="820" height="400" rx="30" fill="#2E3E50"/>{JACKS}
<rect x="0" y="380" width="820" height="160" rx="20" fill="#1A2633"/>
<path id="cord1" d="M150 460 C150 300 300 300 310 140" fill="none" stroke="#3FE6F0" stroke-width="10"/><path id="cord2" d="M420 460 C430 320 600 330 630 210" fill="none" stroke="#0BB2E0" stroke-width="10"/><path id="cord3" d="M640 460 C640 360 230 300 230 280" fill="none" stroke="#1670E0" stroke-width="10"/></svg></div></div>'''
F = f'''<div id="sF" class="sc" style="background:radial-gradient(ellipse at 50% 38%,#0E3550,#050B16 70%)">
<div id="fA" class="big" style="top:330px;font-size:120px;opacity:0">The voice that<br>answers your phone</div>
<div id="fEq" class="big" style="top:640px;font-size:150px;opacity:0;color:#3FE6F0">=</div>
<div id="fB" class="big" style="top:820px;font-size:140px;opacity:0"><span class="gtext">your business.</span></div></div>'''
SC = A + B + C + D_ + E + F
JS = r'''
  const pop=(id,t,a)=>{const p=seg(t,a-0.05,a+0.25);$(id).style.opacity=p;$(id).style.transform=`scale(${p>0?back(p):0})`;return p;};
  const fade=(id,t,a)=>{$(id).style.opacity=seg(t,a-0.1,a+0.25);};
  const rise=(id,t,a)=>{const p=seg(t,a-0.1,a+0.3);$(id).style.opacity=p;$(id).style.transform=`translateY(${(1-eo(p))*80}px)`;};
  const stamp=(id,t,a,rot)=>{const s=seg(t,a-0.05,a+0.15);$(id).style.opacity=s;$(id).style.transform=`rotate(${rot}deg) scale(${s>0?2.2-1.2*eo(s):2.2})`;};
  if(inA){fade('aL',t,0.1);rise('b1',t,0.5);rise('b2',t,0.8);rise('b3',t,1.1);fade('aT',t,K.boys);
    ['b1','b2','b3'].forEach((id,i)=>{if(t>K.terr){$(id).style.filter=`grayscale(1) brightness(${0.55})`;}});stamp('aSt',t,K.terr,-8);$('sA').style.transform+=` scale(${1+0.04*t/5})`;}
  if(inB){pop('bY',t,K.bos);[['bb1','swore'],['bb2','pranks'],['bb3','fought']].forEach(([id,k])=>{const p=seg(t,K[k]-0.1,K[k]+0.2);$(id).style.opacity=p;
    $(id).style.transform=`translateX(${(1-eo(p))*-200}px) rotate(${Math.sin(t*20+id.length)*(t>K[k]+0.2&&t<K[k]+0.6?3:0)}deg)`;});}
  if(inC){pop('cY',t,K.sept);fade('cB',t,K.bell);const c=seg(t,K.bell+0.3,K.emma);$('cCam').style.opacity=c;$('cCam').style.transform=`scale(${c>0?0.7+0.3*back(c):0.7})`;rise('cN',t,K.emma);}
  if(inD){const amp=40*(1-0.7*seg(t,K.calm,K.voice));let d='M60 130';for(let x=60;x<=1020;x+=10){d+=` L${x} ${130+Math.sin(x*0.03-t*6)*amp*Math.sin((x-60)/960*Math.PI)}`;}$('dPath').setAttribute('d',d);
    pop('dw1',t,K.calm);pop('dw2',t,K.calm+0.55);rise('dE',t,S.D+0.2);fade('dPlus',t,K.hours);rise('dS',t,K.stella);}
  if(inE){fade('eL',t,K.stayed);pop('eN',t,K.stayed);const n=Math.round(30*eio(seg(t,K.stayed,K.y30)));$('eNum').textContent=n+(t>=K.y30?'+':'');
    rise('eSB',t,K.sw-0.3);['cord1','cord2','cord3'].forEach((id,i)=>{const p=seg(t,K.sw-0.2+i*0.35,K.sw+0.4+i*0.35);$(id).style.strokeDasharray=900;$(id).style.strokeDashoffset=900*(1-eo(p));});}
  if(inF){pop('fA',t,S.F+0.05);pop('fEq',t,K.bus-0.5);pop('fB',t,K.bus);}
'''
page(D, CSS, SC, JS, g247="24×7", chips=("Hindi", "English", "Regional languages"), endline="Every caller, answered calmly.")
