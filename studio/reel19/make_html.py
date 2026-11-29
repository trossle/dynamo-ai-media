exec(open("/home/claude/reel19/_parts.py").read())
SEP = "#C9A46A"; INK = "#120C07"; RED = "#D2553F"
head = HEAD.replace("</style>", """
.paper{background:radial-gradient(ellipse at 50% 40%,#3A2A18,#140E08 72%)}
.serif{font-family:'DejaVu Serif',Georgia,serif}
.lab{font-family:'DejaVu Serif',Georgia,serif;font-weight:700;letter-spacing:6px;color:#C9A46A;text-align:center}
.stamp{border:10px solid #3FE6F0;border-radius:24px;color:#3FE6F0;font-weight:900;letter-spacing:6px;text-align:center;background:rgba(5,11,22,.6)}
.hand{font-family:'DejaVu Serif',Georgia,serif;font-style:italic;color:#2A1C0E}
</style>""")

PHONE = f'''<svg width="420" height="900" viewBox="0 0 420 900">
<ellipse cx="210" cy="860" rx="170" ry="34" fill="{INK}"/><path d="M90 860 C90 800 150 780 210 780 C270 780 330 800 330 860 Z" fill="{INK}"/>
<rect x="186" y="300" width="48" height="490" rx="20" fill="{INK}"/>
<path d="M120 300 C120 220 160 190 210 190 C260 190 300 220 300 300 Z" fill="{INK}"/><circle cx="210" cy="250" r="34" fill="{SEP}" opacity=".5"/>
<g id="rcv"><rect x="330" y="330" width="40" height="230" rx="16" fill="{INK}"/><path d="M310 330 L390 330 L380 300 L320 300 Z" fill="{INK}"/><path d="M330 560 C330 620 300 640 260 650" stroke="{INK}" stroke-width="10" fill="none"/></g>
<path d="M234 600 C300 620 330 600 350 560" stroke="{INK}" stroke-width="10" fill="none"/></svg>'''
BELLMAN = f'''<svg width="420" height="760" viewBox="0 0 420 760">
<path d="M150 90 C110 100 96 150 104 190 C110 220 118 236 128 250 L120 300 C150 330 200 340 236 322 L232 280 C262 262 280 230 282 192 C286 130 250 84 196 82 C180 82 164 85 150 90 Z" fill="{INK}"/>
<path d="M118 196 C110 260 120 330 176 360 C236 380 290 340 296 280 C290 300 260 312 236 300 C210 290 160 290 128 250 Z" fill="#3A2E22"/>
<path d="M60 760 L80 430 C88 372 130 350 190 350 C250 350 300 372 310 430 L330 760 Z" fill="{INK}"/></svg>'''
EDISON = f'''<svg width="300" height="600" viewBox="0 0 300 600">
<path d="M150 60 C104 60 84 98 88 140 C90 168 104 190 120 200 L114 240 C140 256 168 254 188 238 L182 200 C198 188 210 166 212 140 C216 96 194 60 150 60 Z" fill="{INK}"/>
<path d="M92 120 C96 70 130 44 168 48 C206 52 222 84 214 118 C200 96 170 86 140 90 C120 92 104 104 92 120 Z" fill="#5A4A3A"/>
<path d="M40 600 L56 300 C62 258 98 244 150 244 C202 244 238 258 244 300 L260 600 Z" fill="{INK}"/>
<path d="M120 252 L150 300 L180 252 Z" fill="#E9DCC0"/></svg>'''
BELL = f'''<svg width="260" height="260" viewBox="0 0 260 260"><path d="M130 30 C80 30 60 70 60 120 L50 180 L210 180 L200 120 C200 70 180 30 130 30 Z" fill="{SEP}"/>
<rect x="40" y="176" width="180" height="18" rx="9" fill="#8A6A3A"/><circle cx="130" cy="210" r="20" fill="#8A6A3A"/><rect x="122" y="10" width="16" height="26" rx="6" fill="#8A6A3A"/></svg>'''
SHOUT = f'''<svg width="300" height="640" viewBox="0 0 300 640"><circle cx="150" cy="120" r="70" fill="{INK}"/>
<path d="M40 640 L58 300 C64 240 104 214 150 214 C196 214 236 240 242 300 L260 640 Z" fill="{INK}"/>
<path d="M200 300 L290 220" stroke="{INK}" stroke-width="40" stroke-linecap="round"/></svg>'''
OP = f'''<svg width="220" height="420" viewBox="0 0 220 420"><circle cx="110" cy="90" r="48" fill="{INK}"/>
<path d="M60 64 C70 30 150 30 160 64" stroke="#3A2E22" stroke-width="14" fill="none"/><circle cx="62" cy="96" r="14" fill="#3A2E22"/>
<path d="M30 420 L42 210 C48 170 78 152 110 152 C142 152 172 170 178 210 L190 420 Z" fill="{INK}"/></svg>'''
ANCHOR = f'''<svg width="120" height="140" viewBox="0 0 120 140"><circle cx="60" cy="16" r="12" fill="none" stroke="{SEP}" stroke-width="8"/>
<rect x="55" y="26" width="10" height="96" fill="{SEP}"/><rect x="30" y="44" width="60" height="10" rx="5" fill="{SEP}"/>
<path d="M10 90 C14 124 40 134 60 134 C80 134 106 124 110 90" stroke="{SEP}" stroke-width="10" fill="none"/></svg>'''

A = f'''<!-- A: hook -->
<div id="sA" class="sc paper">
  <div id="aRings" class="abs" style="inset:0"></div>
  <div id="aPh" class="abs" style="left:330px;top:300px;transform-origin:210px 860px">{PHONE}</div>
  <div id="aHello" class="big serif" style="top:120px;font-size:190px;color:{SEP};opacity:0;letter-spacing:4px">Hello?</div>
</div>'''
B = f'''<!-- B: Bell wanted Ahoy -->
<div id="sB" class="sc paper">
  <div class="abs" style="left:40px;top:40px;right:40px;height:1300px;border:14px double {SEP};border-radius:40px;opacity:.55"></div>
  <div id="bMan" class="abs" style="left:60px;top:470px;transform-origin:0 0">{BELLMAN}</div>
  <div id="bName" class="abs lab" style="left:40px;top:1250px;font-size:30px;opacity:0;width:760px;text-align:left">ALEXANDER GRAHAM BELL</div>
  <div id="bBub" class="abs" style="left:470px;top:280px;width:520px;height:340px;border-radius:60px;background:#E9DCC0;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 30px 60px rgba(0,0,0,.5)">
    <div class="serif" style="font-size:150px;font-weight:900;color:{INK};letter-spacing:2px">Ahoy!</div>
    <div class="abs" style="left:-40px;bottom:30px;width:0;height:0;border-top:40px solid transparent;border-bottom:10px solid transparent;border-right:70px solid #E9DCC0"></div></div>
  <div id="bAnc" class="abs" style="left:680px;top:700px;opacity:0">{ANCHOR}</div>
</div>'''
C = f'''<!-- C: Edison's letter, 1877 -->
<div id="sC" class="sc paper">
  <div id="cYr" class="big serif" style="top:40px;font-size:170px;color:{SEP};opacity:0">1877</div>
  <div id="cEd" class="abs" style="left:10px;top:560px;opacity:0;width:300px">{EDISON}</div>
  <div id="cName" class="abs lab" style="left:40px;top:1290px;font-size:32px;width:300px;opacity:0">T. A. EDISON</div>
  <div id="cLet" class="abs" style="left:330px;top:300px;width:660px;height:860px;background:#E9DCC0;border-radius:10px;box-shadow:0 40px 80px rgba(0,0,0,.6);transform:rotate(4deg);opacity:0;padding:70px 60px">
    <div class="hand" style="font-size:54px">Friend David,</div>
    <div id="cLines">{"".join(f'<div class="cl" style="height:6px;border-radius:3px;background:#6B5A44;margin-top:{56}px;width:{w}%"></div>' for w in (96, 88, 94, 70, 90, 60))}</div>
    <div id="cSig" class="hand" style="font-size:66px;text-align:right;margin-top:70px;opacity:0">Edison</div></div>
  <div id="cPitt" class="abs lab" style="left:330px;top:1210px;font-size:40px;width:660px;opacity:0">→ PITTSBURGH</div>
</div>'''
D = f'''<!-- D: no bell needed, hello carries -->
<div id="sD" class="sc paper">
  <div id="dBell" class="abs" style="left:410px;top:60px;transform-origin:130px 20px">{BELL}</div>
  <div id="dX" class="abs" style="left:420px;top:20px;font-size:280px;font-weight:900;color:{RED};opacity:0;line-height:1">✕</div>
  <div id="dMan" class="abs" style="left:40px;top:620px">{SHOUT}</div>
  <div id="dWaves" class="abs" style="inset:0"></div>
  <div id="dHello" class="abs serif" style="left:330px;top:520px;font-size:130px;font-weight:900;color:{SEP};opacity:0">Hello!</div>
  <div id="dRule" class="abs" style="left:330px;top:1080px;width:680px;opacity:0">
    <div style="height:10px;background:{SEP};border-radius:5px"></div>
    <div style="display:flex;justify-content:space-between">{"".join(f'<div style="width:6px;height:{50 if k%5==0 else 26}px;background:{SEP}"></div>' for k in range(21))}</div>
    <div class="lab" style="font-size:56px;margin-top:16px">10–20 FEET</div></div>
</div>'''
E = f'''<!-- E: hello won, hello girls -->
<div id="sE" class="sc paper">
  <div id="eAhoy" class="big serif" style="top:70px;font-size:110px;color:#7A6A54;opacity:0">Ahoy<div id="eStrike" class="abs" style="left:300px;top:58px;height:12px;width:0;background:{RED}"></div></div>
  <div id="eSt" class="abs stamp serif" style="left:200px;right:200px;top:230px;padding:24px 10px;font-size:140px;color:{SEP};border-color:{SEP};background:rgba(20,14,8,.85);transform:rotate(-6deg);opacity:0">HELLO</div>
  <div id="eBoard" class="abs" style="left:70px;right:70px;top:620px;height:360px;background:#4A3624;border:10px solid {SEP};border-radius:20px;opacity:0">
    {"".join(f'<div class="abs" style="left:{40+(k%12)*76}px;top:{40+(k//12)*90}px;width:26px;height:26px;border-radius:50%;background:#1A120A;border:4px solid {SEP}"></div>' for k in range(36))}</div>
  {"".join(f'<div id="eOp{i}" class="abs" style="left:{90+i*300}px;top:880px;opacity:0">{OP}</div>' for i in range(3))}
  <div id="eGirls" class="abs lab" style="left:0;right:0;top:1300px;font-size:52px;opacity:0;z-index:3">“HELLO GIRLS”</div>
</div>'''
F = f'''<!-- F: today, waiting for hello -->
<div id="sF" class="sc" style="background:radial-gradient(ellipse at 50% 35%,#0E3550,#050B16 70%)">
  <div id="fRings" class="abs" style="inset:0"></div>
  <div id="fCard" class="card" style="top:300px;opacity:0">
    <div style="display:flex;align-items:center;gap:26px">
      <span id="fIc" style="width:110px;height:110px;border-radius:50%;flex-shrink:0;display:flex;align-items:center;justify-content:center;background:#1F4060">__PH__</span>
      <div><div style="font-size:32px;color:#9FB6CC;font-weight:700">Calling your business</div><div id="fState" style="font-size:52px;font-weight:900;margin-top:6px">Ringing…</div></div></div></div>
  <div id="fBub" class="abs" style="left:150px;top:640px;padding:34px 54px;border-radius:50px;background:#1F4060;font-size:80px;font-weight:900;opacity:0">“Hello…?”</div>
  <div id="fMiss" class="abs" style="left:0;right:0;top:930px;display:flex;justify-content:center;opacity:0"><span style="padding:26px 54px;border-radius:999px;border:5px solid #FF6B78;color:#FF6B78;font-size:60px;font-weight:900">Missed call</span></div>
</div>'''

G2 = G.replace("Incoming call · 11:42 PM", "Incoming call · new customer").replace("Answered by Dynamo AI · first ring · 0:01", "“Hello! How can I help you?”")
I2 = I.replace("Never let a call go dark.", "Every call deserves a hello.")
body = '<div id="stage" class="abs" style="inset:0">\n' + A + B + C + D + E + F + G2 + I2 + '</div>\n'

js_new = r'''
  if(inA){const r=t<K.hello0;const v=r?Math.sin(t*60)*5*(Math.sin(t*6)>0?1:0):0;$('aPh').style.transform=`rotate(${v*0.4}deg) translateX(${v}px)`;
    let w='';if(r){for(let k=0;k<3;k++){const q=((t)*0.9+k/3)%1;w+=`<div class="abs" style="left:${540-120-q*360}px;top:${560-120-q*360}px;width:${240+q*720}px;height:${240+q*720}px;border-radius:50%;border:6px solid rgba(201,164,106,${(1-q)*0.45})"></div>`;}}$('aRings').innerHTML=w;
    const h=seg(t,K.hello0-0.1,K.hello0+0.25);$('aHello').style.opacity=h;$('aHello').style.transform=`scale(${h>0?back(h):0})`;
    $('sA').style.transform+=` scale(${1+0.03*t/4})`;}
  if(inB){const m=seg(t,S.B,S.B+0.4);$('bMan').style.transform=`translateX(${(1-eo(m))*-300}px) scale(1.35)`;$('bName').style.opacity=seg(t,K.bell1-0.1,K.bell1+0.3);
    const b=seg(t,K.ahoy-0.15,K.ahoy+0.2);$('bBub').style.opacity=b;$('bBub').style.transform=`scale(${b>0?back(b):0}) rotate(${Math.sin(t*3)*1.5}deg)`;
    const a=seg(t,K.ahoy+0.1,K.ahoy+0.5);$('bAnc').style.opacity=a;$('bAnc').style.transform=`rotate(${Math.sin(t*2.5)*10}deg)`;}
  if(inC){const y=seg(t,K.yrs-0.1,K.yrs+0.25);$('cYr').style.opacity=y;$('cYr').style.transform=`scale(${y>0?back(y):0})`;
    const e=seg(t,K.edison-0.1,K.edison+0.3);$('cEd').style.opacity=e;$('cName').style.opacity=e;$('cEd').style.transform=`translateY(${(1-eo(e))*80}px)`;
    const l=seg(t,K.wrote-0.3,K.wrote+0.1);$('cLet').style.opacity=l;$('cLet').style.transform=`rotate(${4-2*eo(l)}deg) translateY(${(1-eo(l))*120}px)`;
    document.querySelectorAll('#cLines .cl').forEach((el,i)=>{const p=seg(t,K.wrote+i*0.18,K.wrote+0.2+i*0.18);el.style.transform=`scaleX(${p})`;el.style.transformOrigin='0 0';});
    $('cSig').style.opacity=seg(t,K.pitt-0.6,K.pitt-0.2);const p=seg(t,K.pitt-0.1,K.pitt+0.3);$('cPitt').style.opacity=p;$('cPitt').style.transform=`translateX(${(1-eo(p))*-60}px)`;}
  if(inD){const x=seg(t,K.bell3-0.1,K.bell3+0.15);$('dX').style.opacity=x;$('dX').style.transform=`scale(${x>0?back(x):0})`;$('dBell').style.transform=`rotate(${t<K.bell3?Math.sin(t*30)*10:0}deg)`;$('dBell').style.opacity=1-0.5*x;
    const h=seg(t,K.hello3-0.1,K.hello3+0.25);$('dHello').style.opacity=h;$('dHello').style.transform=`scale(${h>0?back(h):0})`;
    let w='';if(t>K.hello3){for(let k=0;k<4;k++){const q=((t-K.hello3)*0.8+k/4)%1;w+=`<div class="abs" style="left:${200+q*700}px;top:${780-60-q*80}px;width:${40+q*60}px;height:${120+q*160}px;border-right:8px solid rgba(201,164,106,${(1-q)*0.8});border-radius:0 50% 50% 0"></div>`;}}$('dWaves').innerHTML=w;
    const r=seg(t,K.ft10-0.1,K.ft10+0.35);$('dRule').style.opacity=r;$('dRule').style.transform=`scaleX(${0.3+0.7*eo(r)})`;$('dRule').style.transformOrigin='0 0';}
  if(inE){$('eAhoy').style.opacity=seg(t,S.E,S.E+0.3);$('eStrike').style.width=(560*eo(seg(t,K.won-0.3,K.won)))+'px';$('eStrike').style.left='240px';
    const st=seg(t,K.won-0.05,K.won+0.12);$('eSt').style.opacity=st;$('eSt').style.transform=`rotate(-6deg) scale(${st>0?2.2-1.2*eo(st):2.2})`;
    const b=seg(t,K.ops-0.2,K.ops+0.2);$('eBoard').style.opacity=b;[0,1,2].forEach(i=>{const q=seg(t,K.ops+i*0.12,K.ops+0.3+i*0.12);$('eOp'+i).style.opacity=q;$('eOp'+i).style.transform=`translateY(${(1-eo(q))*100}px)`;});
    const g=seg(t,K.girls-0.1,K.girls+0.25);$('eGirls').style.opacity=g;$('eGirls').style.transform=`scale(${g>0?back(g):0})`;}
  if(inF){const c=seg(t,S.F,S.F+0.4);$('fCard').style.opacity=c;$('fCard').style.transform=`translateY(${(1-eo(c))*60}px) translateX(${t<K.nobody?Math.sin(t*60)*3:0}px)`;
    let w='';if(t<K.nobody){for(let k=0;k<3;k++){const q=((t-S.F)*0.9+k/3)%1;w+=`<div class="abs" style="left:${200-q*200}px;top:${300-q*200}px;width:${680+q*400}px;height:${200+q*400}px;border-radius:120px;border:5px solid rgba(63,230,240,${(1-q)*0.35})"></div>`;}}$('fRings').innerHTML=w;
    const b=seg(t,K.hello5-0.15,K.hello5+0.2);$('fBub').style.opacity=b*(1-0.5*seg(t,K.nobody,K.nobody+0.3));$('fBub').style.transform=`scale(${b>0?back(b):0})`;
    const m=seg(t,K.nobody-0.05,K.nobody+0.2);$('fMiss').style.opacity=m;$('fMiss').style.transform=`scale(${m>0?back(m):0.8})`;
    $('fState').textContent=m>0.5?'No answer':'Ringing…';$('fState').style.color=m>0.5?'#FF6B78':'#fff';}
'''
scr = SCR.replace("const i=seg(t,a,a+0.22)", "const i=a<=0?1:seg(t,a,a+0.22)")
a = scr.index("  if(inA){"); b = scr.index("  if(inG){")
scr = scr[:a] + js_new + scr[b:]
scr = scr.replace("const a=t>=K.first;", "const a=t>=K.ring;").replace("seg(t,K.first,K.first+0.3)", "seg(t,K.ring,K.ring+0.3)")
scr = scr.replace("const wB=$('windB').getContext('2d'),smD=$('smokeD').getContext('2d');", "")
scr = scr.replace("stars('starsA',260,1200);stars('starsE',220,1100);", "")
html = head + body + '<div id="cap" class="abs"></div>\n<div id="vig"></div>\n<canvas id="grain" width="270" height="480"></canvas>\n' + scr
open("/home/claude/reel19/reel.html", "w").write(html)
print("ok")
