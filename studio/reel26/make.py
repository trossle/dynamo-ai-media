import sys; sys.path.insert(0, "/home/claude")
from storylib import *
from wordlines import load
D = "/home/claude/reel26"
SUB = {(0, 9): "18", (1, 2): "1860,", (1, 3): "", (1, 9): "1,800", (1, 10): "", (1, 17): "10", (2, 4): "10", (2, 6): "15",
       (3, 8): "7", (3, 11): "17", (4, 3): "24,", (4, 4): "1861,", (4, 5): ""}
LINES = load(f"{D}/words.txt", SUB)
HL = {"pony", "express", "legend", "18", "months", "1860", "1,800", "miles", "10", "days", "horses", "15", "fastest", "lincoln's", "7", "17", "hours",
      "1861", "telegraph", "shut", "down", "first", "dynamo", "ai", "every", "minute", "free"}
def kf(wt):
    K = {"leg": wt(0, "legend"), "months": wt(0, "18"), "april": wt(1, "April"), "riders": wt(1, "riders"), "miles": wt(1, "1,800"), "mo": wt(1, "Missouri"),
         "ca": wt(1, "California"), "days": wt(1, "10"), "changed": wt(2, "changed"), "ten": wt(2, "10"), "kept": wt(2, "kept"),
         "fast": wt(3, "fastest"), "lin": wt(3, "Lincoln"), "seven": wt(3, "7"), "hrs": wt(3, "hours"),
         "oct": wt(4, "October"), "tel": wt(4, "telegraph"), "coasts": wt(4, "coasts"), "twod": wt(4, "Two"), "shut": wt(4, "shut"),
         "cust": wt(5, "Customers"), "ansf": wt(5, "first"),
         "dyn": wt(6, "Dynamo"), "247": wt(6, "every"), "first": wt(6, "first"), "hindi": wt(6, "calls"), "eng": wt(6, "leads"), "reg": wt(6, "minute")}
    return K, [K["months"], K["miles"], K["changed"], K["seven"], K["oct"], K["shut"], K["ansf"], K["dyn"], K["first"]]
S, K = timeline(D, LINES, HL, kf, tail=1.8)

CSS = """.nv{background:radial-gradient(ellipse at 50% 38%,#10324C,#050B16 72%)}
.lab{font-weight:800;letter-spacing:5px;color:#7FD8E8;text-align:center}
.stamp{border:10px solid #3FE6F0;border-radius:24px;color:#3FE6F0;font-weight:900;letter-spacing:4px;text-align:center;background:rgba(5,11,22,.88)}
.pin{position:absolute;text-align:center;width:300px}
.pin .dot{width:56px;height:56px;border-radius:50%;margin:0 auto 14px;background:#3FE6F0;box-shadow:0 0 40px #3FE6F0}
.pin .nm{font-weight:900;font-size:40px;letter-spacing:2px}.pin .sm{font-size:30px;color:#9FB6CC;font-weight:600}"""
HORSE = '<span style="display:inline-block;transform:scaleX(-1)">🏇</span>'
# map: California (left, x=180) to Missouri (right, x=900), route y around 640
ROUTE = "M900 640 C780 560 700 720 560 620 S330 560 180 660"
STNS = "".join(f'<circle id="st{i}" cx="0" cy="0" r="12" fill="#0B1B2E" stroke="#3FE6F0" stroke-width="5" style="opacity:0"/>' for i in range(9))
MAP = f'''<svg class="abs" style="left:0;top:0" width="1080" height="1300"><path id="__ID__" d="{ROUTE}" fill="none" stroke="rgba(127,216,232,.35)" stroke-width="10" stroke-dasharray="4 22" stroke-linecap="round"/>__EXTRA__</svg>
<div class="pin" style="left:30px;top:690px"><div class="dot" style="background:#1670E0;box-shadow:0 0 40px #1670E0"></div><div class="nm">CALIFORNIA</div><div class="sm">Sacramento</div></div>
<div class="pin" style="left:750px;top:670px"><div class="dot"></div><div class="nm">MISSOURI</div><div class="sm">St. Joseph</div></div>'''
A = f'''<div id="sA" class="sc nv">
<div id="aL" class="abs lab" style="left:0;right:0;top:250px;font-size:56px;opacity:0">THE PONY EXPRESS</div>
<div id="aH" class="abs" style="left:0;top:470px;font-size:330px;line-height:1">{HORSE}</div>
<div id="aDust" class="abs" style="left:0;right:0;top:800px;height:20px;border-radius:10px;background:linear-gradient(90deg,transparent,rgba(127,216,232,.4),transparent)"></div>
<div id="aSt" class="abs stamp" style="left:230px;right:230px;top:900px;padding:16px 10px;font-size:84px;opacity:0;transform:rotate(-6deg)">18 MONTHS</div></div>'''
B = f'''<div id="sB" class="sc nv">
<div id="bY" class="big" style="top:170px;font-size:170px;opacity:0"><span class="gtext">APRIL 1860</span></div>
{MAP.replace("__ID__", "rB").replace("__EXTRA__", '<path id="rBf" d="' + ROUTE + '" fill="none" stroke="#3FE6F0" stroke-width="10" stroke-linecap="round"/>')}
<div id="bRider" class="abs" style="left:0;top:0;font-size:90px;opacity:0">🏇</div>
<div class="abs" style="left:80px;right:80px;top:960px;display:flex;justify-content:space-between">
<div id="bMi" style="opacity:0"><div class="big" style="position:static;font-size:110px;text-align:left"><span class="gtext">1,800+</span></div><div class="lab" style="font-size:34px;text-align:left">MILES</div></div>
<div id="bDy" style="opacity:0"><div class="big mono" style="position:static;font-size:110px;text-align:right">~<span id="bDn">0</span></div><div class="lab" style="font-size:34px;text-align:right">DAYS</div></div></div></div>'''
C = f'''<div id="sC" class="sc nv">
<div id="cL" class="abs lab" style="left:0;right:0;top:220px;font-size:48px;opacity:0">A FRESH HORSE EVERY</div>
<div id="cN" class="big" style="top:300px;font-size:170px;opacity:0"><span class="gtext">10–15 MILES</span></div>
{MAP.replace("__ID__", "rC").replace("__EXTRA__", STNS).replace("top:690px", "top:690px;opacity:.5").replace("top:670px", "top:670px;opacity:.5")}
<div id="cRider" class="abs" style="left:0;top:0;font-size:90px">🏇</div></div>'''
D_ = f'''<div id="sD" class="sc" style="background:radial-gradient(ellipse at 50% 38%,#0F3A55,#050B16 72%)">
<div id="dL" class="abs lab" style="left:0;right:0;top:220px;font-size:52px;opacity:0">FASTEST RUN EVER</div>
<div id="dP" class="abs" style="left:170px;right:170px;top:330px;padding:44px 50px;background:#EEF8FB;color:#0B1B2E;border-radius:12px;box-shadow:0 40px 80px rgba(0,0,0,.6);opacity:0">
<div style="font-size:30px;font-weight:700;letter-spacing:3px;color:#4C5F73">MARCH 1861</div><div style="font-size:58px;font-weight:900;line-height:1.1;margin-top:10px">Lincoln's First<br>Inaugural Address</div>
<div style="margin-top:22px;display:flex;flex-direction:column;gap:14px">''' + "".join('<span style="height:14px;border-radius:7px;background:#C9D6E0;width:%d%%"></span>' % w for w in (96, 88, 92, 70)) + '''</div></div>
<div id="dT" class="big" style="top:900px;font-size:120px;opacity:0"><span id="dD">0</span> days <span class="gtext"><span id="dH">0</span> hrs</span></div></div>'''
E = f'''<div id="sE" class="sc nv">
<div id="eY" class="big" style="top:170px;font-size:150px;opacity:0"><span class="gtext">OCT 24, 1861</span></div>
<div id="eL" class="abs lab" style="left:0;right:0;top:340px;font-size:46px;opacity:0">THE TELEGRAPH LINKS THE COASTS</div>
<svg class="abs" style="left:0;top:0" width="1080" height="1300"><path id="eWire" d="M120 620 L960 620" fill="none" stroke="#3FE6F0" stroke-width="8"/>
''' + "".join(f'<g><rect x="{150+i*110}" y="610" width="10" height="210" fill="#5B6E82"/><rect x="{125+i*110}" y="605" width="60" height="12" fill="#5B6E82"/></g>' for i in range(8)) + '''
<circle id="eSpark" cx="120" cy="620" r="22" fill="#EEF8FB" style="filter:drop-shadow(0 0 20px #3FE6F0)"/></svg>
<div class="abs" style="left:40px;top:860px;font-size:34px;font-weight:800;color:#9FB6CC">SAN FRANCISCO</div><div class="abs" style="right:40px;top:860px;font-size:34px;font-weight:800;color:#9FB6CC">NEW YORK</div>
<div id="e2" class="abs" style="left:0;right:0;top:960px;text-align:center;font-size:44px;font-weight:700;color:#CFE9F5;opacity:0">2 days later…</div>
<div id="eSt" class="abs stamp" style="left:150px;right:150px;top:560px;padding:20px 10px;font-size:76px;opacity:0;transform:rotate(-6deg)">PONY EXPRESS<br>SHUT DOWN</div></div>'''
F = f'''<div id="sF" class="sc" style="background:radial-gradient(ellipse at 50% 38%,#0E3550,#050B16 70%)">
<div id="fA" class="big" style="top:380px;font-size:120px;opacity:0">Customers go with</div>
<div id="fB" class="big" style="top:560px;font-size:130px;opacity:0"><span class="gtext">whoever<br>answers first.</span></div></div>'''
SC = A + B + C + D_ + E + F
JS = r'''
  const pop=(id,t,a)=>{const p=seg(t,a-0.05,a+0.25);$(id).style.opacity=p;$(id).style.transform=`scale(${p>0?back(p):0})`;return p;};
  const fade=(id,t,a)=>{$(id).style.opacity=seg(t,a-0.1,a+0.25);};
  const rise=(id,t,a)=>{const p=seg(t,a-0.1,a+0.3);$(id).style.opacity=p;$(id).style.transform=`translateY(${(1-eo(p))*80}px)`;};
  const stamp=(id,t,a,rot)=>{const s=seg(t,a-0.05,a+0.15);$(id).style.opacity=s;$(id).style.transform=`rotate(${rot}deg) scale(${s>0?2.2-1.2*eo(s):2.2})`;};
  const along=(pid,p)=>{const e=$(pid),L=e.getTotalLength();return e.getPointAtLength(L*p);};
  if(inA){fade('aL',t,0.1);const x=-400+1500*seg(t,0.2,S.B);$('aH').style.left=x+'px';$('aH').style.transform=`translateY(${Math.abs(Math.sin(t*9))*-30}px)`;
    $('aDust').style.opacity=0.6;stamp('aSt',t,K.months,-6);}
  if(inB){pop('bY',t,K.april);const p=eio(seg(t,K.riders,S.C-0.3));const L=$('rBf').getTotalLength();$('rBf').style.strokeDasharray=L;$('rBf').style.strokeDashoffset=L*(1-p);
    const q=along('rB',p);$('bRider').style.opacity=t>=K.riders?1:0;$('bRider').style.left=(q.x-50)+'px';$('bRider').style.top=(q.y-100+Math.abs(Math.sin(t*9))*-12)+'px';
    rise('bMi',t,K.miles);rise('bDy',t,K.days-0.4);$('bDn').textContent=Math.round(10*eio(seg(t,K.days-0.4,K.days)));}
  if(inC){fade('cL',t,K.changed-0.2);pop('cN',t,K.ten);const p=seg(t,S.C,S.D);const q=along('rC',p);
    for(let i=0;i<9;i++){const sp=along('rC',(i+0.5)/9);const s=$('st'+i);s.setAttribute('cx',sp.x);s.setAttribute('cy',sp.y);s.style.opacity=p>(i+0.5)/9-0.02?1:0.25;}
    $('cRider').style.left=(q.x-50)+'px';$('cRider').style.top=(q.y-100+Math.abs(Math.sin(t*10))*-12)+'px';}
  if(inD){fade('dL',t,K.fast-0.2);rise('dP',t,K.lin-0.1);const pd=seg(t,K.seven-0.2,K.hrs);$('dT').style.opacity=seg(t,K.seven-0.3,K.seven);
    $('dD').textContent=Math.round(7*eio(Math.min(1,pd*1.6)));$('dH').textContent=Math.round(17*eio(pd));}
  if(inE){pop('eY',t,K.oct);fade('eL',t,K.tel);const w=seg(t,K.tel,K.coasts);$('eSpark').setAttribute('cx',120+840*eio(w));$('eSpark').style.opacity=w>0&&w<1?1:0;
    $('eWire').style.strokeDasharray=840;$('eWire').style.strokeDashoffset=840*(1-eio(w));fade('e2',t,K.twod);stamp('eSt',t,K.shut,-6);}
  if(inF){pop('fA',t,K.cust);pop('fB',t,K.ansf-0.3);}
'''
page(D, CSS, SC, JS, g247="1st ring", chips=("Every call", "New leads called back", "Within a minute"), endline="Answer first. Every time.")
