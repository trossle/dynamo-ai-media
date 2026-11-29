exec(open("/home/claude/reel20/_parts.py").read())
SEP = "#C9A46A"; INK = "#120C07"; RED = "#D2553F"; PAPER = "#E9DCC0"
head = HEAD.replace("</style>", """
.paper{background:radial-gradient(ellipse at 50% 40%,#3A2A18,#140E08 72%)}
.serif{font-family:'DejaVu Serif',Georgia,serif}
.lab{font-family:'DejaVu Serif',Georgia,serif;font-weight:700;letter-spacing:6px;color:#C9A46A;text-align:center}
.stamp{border:10px solid #C9A46A;border-radius:24px;color:#C9A46A;font-weight:900;letter-spacing:6px;text-align:center;background:rgba(20,14,8,.88)}
</style>""")

def pigeon(i, w=220):
    return (f'<svg width="{w}" height="{w*0.7}" viewBox="0 0 220 154" style="overflow:visible">'
            f'<path d="M40 90 C60 70 110 66 150 76 L190 60 L200 66 L176 86 C190 96 196 108 190 116 C150 124 90 120 40 104 L10 112 L18 96 Z" fill="{INK}"/>'
            f'<g id="w{i}" style="transform-origin:110px 82px"><path d="M80 82 C90 40 130 10 170 4 C150 30 134 60 120 86 Z" fill="#2A1E12"/></g>'
            f'<rect x="96" y="100" width="34" height="22" rx="4" fill="{PAPER}"/></svg>')

def pole(x, y):
    return f'<rect x="{x-5}" y="{y}" width="10" height="120" fill="{INK}"/><rect x="{x-28}" y="{y+10}" width="56" height="8" fill="{INK}"/>'

def mapsvg(gap_mark=True):
    s = '<svg class="abs" style="left:0;top:0" width="1080" height="1400" viewBox="0 0 1080 1400">'
    s += f'<path d="M60 380 C260 300 480 340 620 420 C760 500 900 480 1030 430 L1030 1180 C860 1240 640 1220 440 1160 C260 1110 120 1150 60 1180 Z" fill="rgba(201,164,106,.10)" stroke="{SEP}" stroke-width="4" stroke-dasharray="14 10"/>'
    # Berlin -> Aachen wire (right side), Brussels -> Paris (left side)
    s += f'<line id="wireR" x1="930" y1="560" x2="740" y2="760" stroke="{SEP}" stroke-width="8"/>'
    s += f'<line id="wireL" x1="380" y1="820" x2="160" y2="1060" stroke="{SEP}" stroke-width="8"/>'
    for (x, y, n, idn) in [(930, 560, "BERLIN", "mB"), (740, 760, "AACHEN", "mA"), (380, 820, "BRUSSELS", "mR"), (160, 1060, "PARIS", "mP")]:
        s += f'<g id="{idn}" style="opacity:0"><circle cx="{x}" cy="{y}" r="22" fill="{SEP}"/><text x="{x}" y="{y-40}" text-anchor="middle" font-family="DejaVu Serif" font-weight="700" font-size="40" letter-spacing="4" fill="{SEP}">{n}</text></g>'
    s += f'<line id="gapLine" x1="740" y1="760" x2="380" y2="820" stroke="{RED}" stroke-width="8" stroke-dasharray="20 18" opacity="0"/>'
    s += '</svg>'
    return s

TRAIN = f'''<svg width="420" height="200" viewBox="0 0 420 200"><rect x="20" y="70" width="220" height="80" rx="10" fill="{INK}"/><rect x="180" y="20" width="60" height="60" rx="8" fill="{INK}"/>
<rect x="60" y="30" width="34" height="44" fill="{INK}"/><rect x="250" y="80" width="150" height="70" rx="8" fill="#2A1E12"/>
{"".join(f'<circle cx="{x}" cy="168" r="24" fill="none" stroke="{INK}" stroke-width="10"/>' for x in (60, 150, 210, 300, 370))}</svg>'''
MAN = f'''<svg width="320" height="700" viewBox="0 0 320 700"><path d="M86 80 Q160 30 234 80 L246 98 L74 98 Z" fill="{INK}"/><rect x="62" y="92" width="196" height="16" rx="8" fill="{INK}"/>
<path d="M160 108 C126 108 108 136 112 168 C114 192 126 208 140 216 L132 256 C164 272 186 266 200 252 L194 214 C208 202 216 182 216 160 C218 130 196 108 160 108 Z" fill="{INK}"/>
<path d="M118 190 C118 240 140 262 160 266 C184 262 204 240 204 190 C196 214 180 222 160 222 C140 222 124 214 118 190 Z" fill="#3A2E22"/>
<path d="M50 700 L68 360 C74 300 112 272 160 272 C208 272 246 300 252 360 L270 700 Z" fill="{INK}"/></svg>'''

A = f'''<!-- A: hook -->
<div id="sA" class="sc paper">
  <div id="aNews" class="abs" style="left:150px;top:520px;width:780px;height:640px;background:{PAPER};border-radius:8px;box-shadow:0 40px 80px rgba(0,0,0,.6);transform:rotate(-4deg);padding:40px">
    <div class="serif" style="font-size:96px;font-weight:900;color:{INK};text-align:center;border-bottom:6px double {INK};letter-spacing:6px">THE NEWS</div>
    {"".join(f'<div style="height:12px;border-radius:6px;background:#8A7A64;margin-top:34px;width:{w}%"></div>' for w in (100, 92, 97, 80, 95, 70, 88))}</div>
  <div id="aPig" class="abs" style="left:-300px;top:200px;filter:drop-shadow(0 0 40px rgba(233,220,192,.55))">{pigeon(0, 360)}</div>
</div>'''
B = f'''<!-- B: the map -->
<div id="sB" class="sc">
  <div id="bYr" class="big serif" style="top:60px;font-size:170px;color:{SEP};opacity:0">1850</div>
  <div id="bTag" class="abs lab" style="left:520px;top:960px;font-size:36px;opacity:0;width:500px">TELEGRAPH →</div>
</div>'''
C = f'''<!-- C: no wire, train -->
<div id="sC" class="sc">
  <div id="cSt" class="abs stamp serif" style="left:250px;right:250px;top:300px;padding:24px 10px;font-size:90px;color:{RED};border-color:{RED};transform:rotate(-6deg);opacity:0">NO WIRE</div>
  <div id="cTrain" class="abs" style="left:700px;top:1120px">{TRAIN}</div>
  <canvas id="cSmoke" class="abs" width="1080" height="1400" style="left:0;top:0"></canvas>
</div>'''
D = f'''<!-- D: Reuter's pigeons -->
<div id="sD" class="sc">
  <div id="dMan" class="abs" style="left:720px;top:700px;opacity:0;transform-origin:0 100%">{MAN}</div>
  <div id="dName" class="abs lab" style="left:560px;top:1320px;font-size:30px;width:500px;opacity:0">PAUL JULIUS REUTER</div>
  {"".join(f'<div id="dP{i}" class="abs" style="left:780px;top:700px;opacity:0">{pigeon(i+1, 170)}</div>' for i in range(3))}
  <div id="dTrain" class="abs" style="left:300px;top:1180px;transform:scale(.6);transform-origin:0 0">{TRAIN}</div>
  <div id="dPr" class="abs lab" style="left:560px;top:230px;font-size:40px;width:480px;opacity:0">STOCK PRICES</div>
  <div id="dFast" class="abs stamp serif" style="left:240px;right:240px;top:300px;padding:20px 10px;font-size:70px;transform:rotate(-5deg);opacity:0">FASTER</div>
</div>'''
E = f'''<!-- E: clients first, Reuters began -->
<div id="sE" class="sc paper">
  <div id="eDesk" class="abs" style="left:90px;right:90px;top:820px;height:40px;background:#4A3624;border-radius:10px"></div>
  {"".join(f'<div id="eSlip{i}" class="abs" style="left:{170+i*260}px;top:640px;width:220px;height:170px;background:{PAPER};border-radius:6px;transform:rotate({(i-1)*6}deg);opacity:0;padding:20px"><div class="serif" style="font-size:30px;font-weight:900;color:{INK}">PRICES</div>{"".join(f"<div style=\'height:8px;background:#8A7A64;margin-top:16px;width:{w}%\'></div>" for w in (90, 70, 85))}</div>' for i in range(3))}
  <div id="eSt" class="abs stamp serif" style="left:160px;right:160px;top:300px;padding:24px 10px;font-size:84px;transform:rotate(-6deg);opacity:0">FIRST WITH<br>THE NEWS</div>
  <div id="eR" class="big serif" style="top:1000px;font-size:120px;color:{SEP};opacity:0;letter-spacing:8px">REUTERS</div>
  <div id="eY" class="big lab" style="top:1150px;font-size:40px;opacity:0">AACHEN · 1850</div>
</div>'''
F = f'''<!-- F: first to answer often wins -->
<div id="sF" class="sc" style="background:radial-gradient(ellipse at 50% 35%,#0E3550,#050B16 70%)">
  <div id="fT" class="big" style="top:170px;font-size:84px;line-height:1.1;opacity:0">A customer calls.<br><span class="gtext">Who answers first?</span></div>
  {"".join(f'<div id="fL{i}" class="card" style="top:{480+i*230}px;opacity:0;display:flex;align-items:center;justify-content:space-between;padding:34px 44px"><div style="font-size:50px;font-weight:900">{n}</div><div id="fS{i}" style="font-size:40px;font-weight:800;color:#9FB6CC">Ringing…</div></div>' for i, n in enumerate(["Business A", "Business B", "Business C"]))}
</div>'''

G2 = (G.replace("Incoming call · 11:42 PM", "New lead · just now")
       .replace("Answered by Dynamo AI · first ring · 0:01", "Called back by Dynamo AI · 0:42")
       .replace('<span class="gtext">24×7</span>', '<span class="gtext">&lt;1 min</span>')
       .replace(">Hindi<", ">First ring<").replace(">English<", ">New leads<").replace(">Regional languages<", ">Called back fast<"))
I2 = I.replace("Never let a call go dark.", "Be first to answer.")
MAPL = f'<div id="mapL" class="sc paper">{mapsvg()}</div>'
body = '<div id="stage" class="abs" style="inset:0">\n' + A + MAPL + B + C + D + E + F + G2 + I2 + '</div>\n'

js_new = r'''
  if(inA){const p=seg(t,0,K.pig0);const x=-150+560*eo(p),y=230+Math.sin(t*3)*24-60*p;$('aPig').style.left=x+'px';$('aPig').style.top=y+'px';
    $('w0').style.transform=`rotate(${Math.sin(t*16)*28}deg)`;const s=seg(t,K.pig0-0.1,K.pig0+0.25);$('aPig').style.transform=`scale(${1+0.25*(s>0?back(s)-1+1:0)})`;
    $('aNews').style.transform=`rotate(${-4+Math.sin(t*1.2)*1}deg) translateY(${Math.sin(t*1.5)*6}px)`;$('sA').style.transform+=` scale(${1+0.03*t/4})`;}
  $('mapL').style.display=(t>=S.B&&t<S.E)?'block':'none';
  const mapOn=(t0)=>{[['mB','berlin'],['mA','aachen'],['mR','brussels'],['mP','paris']].forEach(([id,k])=>{$(id).style.opacity=t0?1:seg(t,K[k]-0.15,K[k]+0.2);});};
  if(inB){const y=seg(t,K.yrs-0.1,K.yrs+0.25);$('bYr').style.opacity=y;$('bYr').style.transform=`scale(${y>0?back(y):0})`;mapOn(false);
    const wr=seg(t,K.berlin,K.aachen+0.2);$('wireR').setAttribute('x2',930-190*eo(wr));$('wireR').setAttribute('y2',560+200*eo(wr));
    const wl=seg(t,K.paris,K.brussels+0.2);$('wireL').setAttribute('x1',160+220*eo(wl));$('wireL').setAttribute('y1',1060-240*eo(wl));
    $('bTag').style.opacity=seg(t,K.berlin,K.berlin+0.3)*0.9;}
  if(inC){mapOn(true);const g=seg(t,K.between-0.1,K.between+0.4);$('gapLine').style.opacity=g*(0.6+0.4*Math.sin(t*8));
    const st=seg(t,K.nowire-0.1,K.nowire+0.12);$('cSt').style.opacity=st;$('cSt').style.transform=`rotate(-6deg) scale(${st>0?2.2-1.2*eo(st):2.2})`;
    const tr=seg(t,K.train-0.6,S.D);const x=760-260*tr;$('cTrain').style.left=x+'px';
    const c=$('cSmoke').getContext('2d');c.clearRect(0,0,1080,1400);sd=9;for(let i=0;i<14;i++){const age=((t*0.8+rnd())%1);c.fillStyle=`rgba(200,190,170,${0.35*(1-age)})`;c.beginPath();c.arc(x+90+age*120,1130-age*220,14+age*40,0,6.283);c.fill();}}
  if(inD){mapOn(true);const m=seg(t,K.reuter-0.15,K.reuter+0.3);$('dMan').style.opacity=m;$('dName').style.opacity=m;$('dMan').style.transform=`scale(.75) translateX(${(1-eo(m))*200}px)`;
    $('dPr').style.opacity=seg(t,K.prices-0.1,K.prices+0.3);
    [0,1,2].forEach(i=>{const p=seg(t,K.pig3-0.3+i*0.25,S.E-0.2+i*0.1);const x=780-480*eio(p)+i*40,y=700-180*Math.sin(p*3.14)-i*60;$('dP'+i).style.left=x+'px';$('dP'+i).style.top=y+'px';$('dP'+i).style.opacity=p>0&&p<1?1:0;$('dP'+i).style.transform='scaleX(-1)';$('w'+(i+1)).style.transform=`rotate(${Math.sin(t*18+i)*30}deg)`;});
    $('dTrain').style.left=(380-160*seg(t,S.D,S.E))+'px';
    const f=seg(t,K.faster-0.1,K.faster+0.12);$('dFast').style.opacity=f;$('dFast').style.transform=`rotate(-5deg) scale(${f>0?2.2-1.2*eo(f):2.2})`;}
  if(inE){[0,1,2].forEach(i=>{const q=seg(t,K.clients-0.2+i*0.15,K.clients+0.2+i*0.15);$('eSlip'+i).style.opacity=q;$('eSlip'+i).style.marginTop=((1-eo(q))*-400)+'px';});
    const st=seg(t,K.firstn-0.1,K.firstn+0.12);$('eSt').style.opacity=st;$('eSt').style.transform=`rotate(-6deg) scale(${st>0?2.2-1.2*eo(st):2.2})`;
    const r=seg(t,K.began-0.1,K.began+0.3);$('eR').style.opacity=r;$('eR').style.transform=`scale(${r>0?back(r):0})`;$('eY').style.opacity=seg(t,K.began+0.2,K.began+0.5);}
  if(inF){const ti=seg(t,S.F,S.F+0.4);$('fT').style.opacity=ti;$('fT').style.transform=`translateY(${(1-eo(ti))*40}px)`;
    [0,1,2].forEach(i=>{const q=seg(t,S.F+0.3+i*0.15,S.F+0.6+i*0.15);$('fL'+i).style.opacity=q;$('fL'+i).style.transform=`translateX(${(1-eo(q))*-300}px) translateX(${t<K.firstA?Math.sin(t*60+i)*3:0}px)`;});
    const w=t>=K.firstA;$('fS1').textContent=w?'Answered first ✓':'Ringing…';$('fS1').style.color=w?'#3FE6F0':'#9FB6CC';$('fL1').style.boxShadow=w?'0 0 0 4px #3FE6F0,0 30px 80px rgba(63,230,240,.25)':'';
    [0,2].forEach(i=>{$('fS'+i).textContent=t>=K.wins?'Too late':'Ringing…';$('fS'+i).style.color=t>=K.wins?'#FF6B6B':'#9FB6CC';});}
'''
scr = SCR.replace("const i=seg(t,a,a+0.22)", "const i=a<=0?1:seg(t,a,a+0.22)")
a = scr.index("  if(inA){"); b = scr.index("  if(inG){")
scr = scr[:a] + js_new + scr[b:]
scr = scr.replace("const a=t>=K.first;", "const a=t>=K.ring;").replace("seg(t,K.first,K.first+0.3)", "seg(t,K.ring,K.ring+0.3)")
scr = scr.replace("const wB=$('windB').getContext('2d'),smD=$('smokeD').getContext('2d');", "")
scr = scr.replace("stars('starsA',260,1200);stars('starsE',220,1100);", "")
html = head + body + '<div id="cap" class="abs"></div>\n<div id="vig"></div>\n<canvas id="grain" width="270" height="480"></canvas>\n' + scr
open("/home/claude/reel20/reel.html", "w").write(html)
print("ok")
