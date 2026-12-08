import sys; sys.path.insert(0, "/home/claude")
from storylib import *
from wordlines import load
D = "/home/claude/reel27"
SUB = {(1, 2): "1879.", (1, 3): "", (2, 5): "200", (2, 6): "", (4, 5): "200", (4, 6): "", (6, 9): "24×7.", (6, 10): "", (7, 4): "10"}
LINES = load(f"{D}/words.txt", SUB)
HL = {"phone", "numbers", "measles.", "measles", "1879.", "name.", "200", "four", "operators", "sick.", "number", "line.", "working,", "dynamo", "ai", "first", "24×7.", "free,", "10"}
def kf(wt):
    K = {"mea": wt(0, "measles"), "low": wt(1, "Lowell"), "yr": wt(1, "1879"), "call": wt(1, "make"), "name": wt(1, "name"),
         "subs": wt(2, "200"), "four": wt(2, "four"), "conn": wt(2, "connecting"),
         "broke": wt(3, "measles"), "doc": wt(3, "Doctor"), "fear": wt(3, "feared"), "sick": wt(3, "sick"),
         "new": wt(4, "New"), "learn": wt(4, "learn"), "time": wt(4, "time"), "so": wt(4, "suggested"), "num": wt(4, "number"), "line": wt(4, "line"),
         "keep": wt(5, "phone"), "even": wt(5, "even"),
         "dyn": wt(6, "Dynamo"), "hindi": wt(6, "every"), "eng": wt(6, "call"), "first": wt(6, "first"), "reg": wt(6, "ring"), "247": wt(6, "24")}
    return K, [K["mea"], K["yr"], K["subs"], K["broke"], K["sick"], K["num"], K["dyn"], K["first"]]
S, K = timeline(D, LINES, HL, kf, tail=1.8)

CSS = """.nv{background:radial-gradient(ellipse at 50% 38%,#10324C,#050B16 72%)}
.lab{font-weight:800;letter-spacing:5px;color:#7FD8E8;text-align:center}
.stamp{border:10px solid #3FE6F0;border-radius:24px;color:#3FE6F0;font-weight:900;letter-spacing:4px;text-align:center;background:rgba(5,11,22,.88)}
.op{width:190px;text-align:center}.op .hd{width:150px;height:150px;border-radius:50%;margin:0 auto;background:#0E2236;border:5px solid #3FE6F0;display:flex;align-items:center;justify-content:center;font-size:90px}
.op .nm{margin-top:12px;font-size:28px;font-weight:800;letter-spacing:3px;color:#9FB6CC}
.nc{height:84px;border-radius:18px;background:#EEF8FB;color:#0B1B2E;display:flex;align-items:center;padding:0 28px;font-size:40px;font-weight:800;gap:20px}
.nc .bar{height:16px;border-radius:8px;background:#C9D6E0;flex:1}"""
# A: hook, phone with dial + MEASLES stamp
DIGS = "".join(f'<div class="dg" style="position:absolute;left:{540+330*__import__("math").cos(i*0.628-1.57)-45:.0f}px;top:{720+330*__import__("math").sin(i*0.628-1.57)-45:.0f}px;width:90px;height:90px;border-radius:50%;background:#0E2236;border:4px solid #2A5A80;font-size:54px;font-weight:900;display:flex;align-items:center;justify-content:center;opacity:0">{(i+1)%10}</div>' for i in range(10))
A = f'''<div id="sA" class="sc nv">
<div id="aL" class="abs lab" style="left:0;right:0;top:250px;font-size:56px;opacity:0">WHY PHONE NUMBERS EXIST</div>
{DIGS}<div id="aP" class="abs" style="left:390px;top:570px;width:300px;height:300px;display:flex;align-items:center;justify-content:center"><svg width="260" height="260" viewBox="0 0 24 24" fill="none" stroke="#3FE6F0" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" style="filter:drop-shadow(0 0 30px rgba(63,230,240,.6))"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg></div>
<div id="aSt" class="abs stamp" style="left:250px;right:250px;top:1110px;padding:16px 10px;font-size:96px;opacity:0;transform:rotate(-6deg)">MEASLES</div></div>'''
# B: Lowell 1879 + operator asked for a name
B = f'''<div id="sB" class="sc nv">
<div id="bP" class="abs lab" style="left:0;right:0;top:200px;font-size:46px;opacity:0">LOWELL, MASSACHUSETTS</div>
<div id="bY" class="big" style="top:280px;font-size:230px;opacity:0"><span class="gtext">1879</span></div>
<div id="bO" class="abs" style="left:120px;top:640px;opacity:0"><div class="op"><div class="hd">👩</div><div class="nm">OPERATOR</div></div></div>
<div id="bQ" class="abs" style="left:360px;right:90px;top:640px;padding:34px 38px;border-radius:40px 40px 40px 10px;background:#EEF8FB;color:#0B1B2E;font-size:50px;font-weight:800;line-height:1.2;opacity:0">"Connect me to<br>the general store,<br>please."</div>
<div id="bN" class="abs" style="left:0;right:0;top:1030px;text-align:center;font-size:52px;font-weight:800;color:#CFE9F5;opacity:0">No numbers. Just <span class="gtext">names.</span></div></div>'''
# C: 200+ subscribers, 4 operators
DOTS = "".join(f'<span class="sd" style="width:30px;height:30px;border-radius:50%;background:#2A5A80;opacity:0"></span>' for i in range(200))
OPS = "".join(f'<div class="op" id="o{i}" style="opacity:0"><div class="hd">👩</div><div class="nm">NO NAME</div></div>' for i in range(4)).replace("NO NAME", "OPERATOR")
C = f'''<div id="sC" class="sc nv">
<div id="cN" class="big" style="top:150px;font-size:150px;opacity:0"><span class="gtext">200+</span></div>
<div id="cL" class="abs lab" style="left:0;right:0;top:310px;font-size:42px;opacity:0">SUBSCRIBERS</div>
<div class="abs" style="left:90px;right:90px;top:400px;display:flex;flex-wrap:wrap;gap:12px;justify-content:center">{DOTS}</div>
<div id="c4" class="abs lab" style="left:0;right:0;top:880px;font-size:48px;opacity:0">JUST 4 OPERATORS</div>
<div class="abs" style="left:60px;right:60px;top:960px;display:flex;justify-content:space-between">{OPS}</div></div>'''
# D: measles hits, Dr Parker
OPSD = "".join(f'<div class="op" id="p{i}"><div class="hd" id="ph{i}">👩</div><div class="nm">OPERATOR</div></div>' for i in range(4))
D_ = f'''<div id="sD" class="sc nv">
<div id="dM" class="big" style="top:200px;font-size:150px;opacity:0">MEASLES</div>
<div id="dM2" class="abs lab" style="left:0;right:0;top:360px;font-size:42px;opacity:0">BREAKS OUT IN LOWELL</div>
<div id="dDoc" class="abs" style="left:150px;right:150px;top:470px;padding:30px 36px;border-radius:30px;background:#EEF8FB;color:#0B1B2E;display:flex;align-items:center;gap:26px;opacity:0">
<span style="font-size:96px">🩺</span><div><div style="font-size:28px;font-weight:800;letter-spacing:3px;color:#4C5F73">THE TOWN DOCTOR</div><div style="font-size:48px;font-weight:900;line-height:1.1">Dr. Moses<br>Greeley Parker</div></div></div>
<div class="abs" style="left:60px;right:60px;top:880px;display:flex;justify-content:space-between">{OPSD}</div>
<div id="dQ" class="abs" style="left:0;right:0;top:1180px;text-align:center;font-size:56px;font-weight:800;color:#CFE9F5;opacity:0">What if all 4 fall sick?</div></div>'''
# E: names -> numbers
ROWS = "".join(f'<div class="nc" id="n{i}" style="opacity:0"><span id="nn{i}" style="width:120px;color:#1670E0">?</span><span class="bar" style="max-width:{w}px"></span></div>' for i, w in enumerate((420, 300, 520, 360, 460)))
E = f'''<div id="sE" class="sc nv">
<div id="eA" class="big" style="top:170px;font-size:110px;opacity:0">200 names?</div>
<div id="eB" class="abs lab" style="left:0;right:0;top:300px;font-size:42px;opacity:0">NO TIME TO LEARN THEM</div>
<div class="abs" style="left:150px;right:150px;top:420px;display:flex;flex-direction:column;gap:22px">{ROWS}</div>
<div id="eC" class="big" style="top:1010px;font-size:120px;opacity:0"><span class="gtext">Give every line<br>a number.</span></div></div>'''
F = f'''<div id="sF" class="sc" style="background:radial-gradient(ellipse at 50% 38%,#0E3550,#050B16 70%)">
<div id="fA" class="big" style="top:360px;font-size:118px;opacity:0">A phone line should<br>keep working,</div>
<div id="fB" class="big" style="top:640px;font-size:118px;opacity:0"><span class="gtext">even when<br>people can't.</span></div></div>'''
SC = A + B + C + D_ + E + F
JS = r'''
  const pop=(id,t,a)=>{const p=seg(t,a-0.05,a+0.25);$(id).style.opacity=p;$(id).style.transform=`scale(${p>0?back(p):0})`;return p;};
  const fade=(id,t,a)=>{$(id).style.opacity=seg(t,a-0.1,a+0.25);};
  const rise=(id,t,a)=>{const p=seg(t,a-0.1,a+0.3);$(id).style.opacity=p;$(id).style.transform=`translateY(${(1-eo(p))*80}px)`;};
  const stamp=(id,t,a,rot)=>{const s=seg(t,a-0.05,a+0.15);$(id).style.opacity=s;$(id).style.transform=`rotate(${rot}deg) scale(${s>0?2.2-1.2*eo(s):2.2})`;};
  if(inA){fade('aL',t,0.1);document.querySelectorAll('.dg').forEach((e,i)=>{const p=seg(t,0.2+i*0.12,0.5+i*0.12);e.style.opacity=p;e.style.transform=`scale(${p>0?back(p):0})`;});
    $('aP').style.transform=`rotate(${Math.sin(t*40)*6*(t<1.5?1:0)}deg)`;stamp('aSt',t,K.mea,-6);}
  if(inB){fade('bP',t,K.low);pop('bY',t,K.yr);rise('bO',t,K.call-0.2);rise('bQ',t,K.call);pop('bN',t,K.name);}
  if(inC){pop('cN',t,K.subs);fade('cL',t,K.subs);document.querySelectorAll('.sd').forEach((e,i)=>{e.style.opacity=seg(t,K.subs+i*0.006,K.subs+i*0.006+0.2);});
    fade('c4',t,K.four);for(let i=0;i<4;i++){const p=seg(t,K.four+i*0.12,K.four+i*0.12+0.3);$('o'+i).style.opacity=p;$('o'+i).style.transform=`scale(${p>0?back(p):0})`;}}
  if(inD){pop('dM',t,K.broke);fade('dM2',t,K.broke+0.2);rise('dDoc',t,K.doc);
    for(let i=0;i<4;i++){const s=t>=K.fear+i*0.35;$('ph'+i).textContent=s?'🤒':'👩';$('p'+i).style.filter=`grayscale(${s?0.7:0}) brightness(${s?0.75:1})`;}
    pop('dQ',t,K.sick);}
  if(inE){pop('eA',t,K.new);fade('eB',t,K.learn);for(let i=0;i<5;i++){rise('n'+i,t,K.new+0.2+i*0.12);$('nn'+i).textContent=t>=K.num+i*0.12?'No. '+(i+1):'?';}
    pop('eC',t,K.so);}
  if(inF){pop('fA',t,K.keep);pop('fB',t,K.even);}
'''
page(D, CSS, SC, JS, g247="24×7", chips=("Every call", "Answered", "First ring"), endline="Every call answered.")
