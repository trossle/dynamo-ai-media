exec(open("/home/claude/reel22/_parts.py").read())
SEP="#C9A46A"; INK="#120C07"; RED="#D9382C"; PAPER="#E9DCC0"
head = HEAD.replace("</style>", """
.paper{background:radial-gradient(ellipse at 50% 40%,#3A2A18,#140E08 72%)}
.serif{font-family:'DejaVu Serif',Georgia,serif}
.lab{font-family:'DejaVu Serif',Georgia,serif;font-weight:700;letter-spacing:6px;color:#C9A46A;text-align:center}
.stamp{border:10px solid #C9A46A;border-radius:24px;color:#C9A46A;font-weight:900;letter-spacing:6px;text-align:center;background:rgba(20,14,8,.88)}
.bub{position:absolute;padding:26px 44px;border-radius:44px;background:#fff;color:#120C07;font-weight:900;font-size:92px;box-shadow:0 30px 60px rgba(0,0,0,.5)}
</style>""")
def phone(i, w=560):
    holes="".join(f'<circle cx="{280+92*__import__("math").cos(a)}" cy="{318+92*__import__("math").sin(a)}" r="20" fill="#2a0c08"/>' for a in [(-0.5+k*0.52) for k in range(10)])
    return (f'<svg width="{w}" height="{w*0.9}" viewBox="0 0 560 504" style="overflow:visible">'
            f'<path d="M70 470 L120 220 C130 180 160 168 200 168 L360 168 C400 168 430 180 440 220 L490 470 Z" fill="{RED}"/>'
            f'<path d="M70 470 L490 470 L480 496 L80 496 Z" fill="#8E1C14"/>'
            f'<g id="{i}dial"><circle cx="280" cy="318" r="130" fill="#F2E6CF"/><circle cx="280" cy="318" r="128" fill="none" stroke="#B52A20" stroke-width="6"/>{holes}<circle cx="280" cy="318" r="46" fill="{RED}"/></g>'
            f'<g id="{i}hand"><path d="M40 120 C40 60 100 40 150 60 L410 60 C460 40 520 60 520 120 L520 150 C520 170 480 176 470 150 L440 110 L120 110 L90 150 C80 176 40 170 40 150 Z" fill="{RED}" stroke="#8E1C14" stroke-width="6"/></g></svg>')
A = f'''<div id="sA" class="sc paper">
<div id="a911" class="big serif" style="top:170px;font-size:230px;color:{SEP};opacity:0;letter-spacing:10px">911</div>
<svg id="aRing" class="abs" style="left:0;top:0" width="1080" height="1400"></svg>
<div id="aP" class="abs" style="left:260px;top:600px">{phone("a")}</div>
<div id="aBub" class="bub" style="left:600px;top:470px;opacity:0">Hello?</div></div>'''
SIGNS=[("POLICE","#3A6EA5"),("FIRE","#B03A2E"),("AMBULANCE","#E9DCC0")]
B = f'''<div id="sB" class="sc paper">
<div id="bY" class="big serif" style="top:170px;font-size:190px;color:{SEP};opacity:0">1968</div>
{"".join(f'<div id="bS{k}" class="abs" style="left:140px;right:140px;top:{460+k*190}px;opacity:0;display:flex;justify-content:space-between;align-items:center;padding:28px 44px;border-radius:24px;background:{PAPER};color:{INK}"><span class="serif" style="font-size:58px;font-weight:900;letter-spacing:4px">{n}</span><span class="serif" style="font-size:58px;font-weight:900;color:#8A7A64">? ? ?</span></div>' for k,(n,c) in enumerate(SIGNS))}
<div id="bNo" class="abs stamp serif" style="left:150px;right:150px;top:1050px;padding:20px 10px;font-size:62px;color:{RED};border-color:{RED};opacity:0;transform:rotate(-5deg)">NO SINGLE NUMBER</div></div>'''
C = f'''<div id="sC" class="sc paper">
<div id="cT" class="abs lab" style="left:0;right:0;top:220px;font-size:44px;opacity:0">THE RACE TO 911</div>
<div id="cA" class="abs" style="left:100px;right:100px;top:420px;opacity:0"><div class="serif" style="font-size:60px;font-weight:900;color:{PAPER}">AT&amp;T</div>
<div style="margin-top:18px;height:46px;border-radius:23px;background:rgba(233,220,192,.15)"><div id="cAb" style="height:100%;width:0;border-radius:23px;background:#8A7A64"></div></div></div>
<div id="cB" class="abs" style="left:100px;right:100px;top:700px;opacity:0"><div class="serif" style="font-size:60px;font-weight:900;color:{PAPER}">Haleyville, Alabama</div>
<div class="serif" style="font-size:34px;color:{SEP};margin-top:6px">a small phone company</div>
<div style="margin-top:18px;height:46px;border-radius:23px;background:rgba(233,220,192,.15)"><div id="cBb" style="height:100%;width:0;border-radius:23px;background:{RED}"></div></div></div>
<div id="cWin" class="abs stamp serif" style="left:260px;right:260px;top:1030px;padding:18px 10px;font-size:64px;opacity:0;transform:rotate(-5deg)">FIRST!</div></div>'''
D = f'''<div id="sD" class="sc paper">
<div id="dCal" class="abs" style="left:290px;top:330px;width:500px;height:520px;border-radius:24px;background:{PAPER};box-shadow:0 40px 80px rgba(0,0,0,.6);overflow:hidden">
<div style="height:120px;background:{RED};display:flex;align-items:center;justify-content:center" class="serif"><span id="dMon" style="font-size:54px;font-weight:900;color:#fff;letter-spacing:6px">BUILDING 911</span></div>
<div id="dDay" class="serif" style="text-align:center;font-size:280px;font-weight:900;color:{INK};line-height:400px">9</div></div>
<div id="dWk" class="abs stamp serif" style="left:160px;right:160px;top:930px;padding:18px 10px;font-size:58px;opacity:0;transform:rotate(-5deg)">LESS THAN A WEEK</div>
<div id="dPh" class="abs" style="left:300px;top:640px;opacity:0;transform:scale(.85);transform-origin:50% 0">{phone("d",480)}</div>
<div id="dDig" class="big serif" style="top:150px;font-size:200px;color:{SEP};letter-spacing:20px;opacity:0"></div></div>'''
E = f'''<div id="sE" class="sc paper">
<div id="eSign" class="abs serif" style="left:250px;right:250px;top:200px;padding:20px;border:8px solid {SEP};border-radius:16px;text-align:center;font-size:72px;font-weight:900;color:{SEP};letter-spacing:12px;opacity:0">POLICE</div>
<div id="eSub" class="abs lab" style="left:0;right:0;top:360px;font-size:34px;opacity:0">HALEYVILLE · FEB 16, 1968</div>
<svg id="eRing" class="abs" style="left:0;top:0" width="1080" height="1400"></svg>
<div id="eP" class="abs" style="left:260px;top:640px">{phone("e")}</div>
<div id="eN" class="abs lab" style="left:0;right:0;top:1180px;font-size:34px;opacity:0;color:{PAPER}">CONGRESSMAN TOM BEVILL</div>
<div id="eBub" class="bub" style="left:560px;top:480px;opacity:0">Hello.</div></div>'''
PHONE_IC = '<svg width="200" height="200" viewBox="0 0 24 24"><path d="M5 4 H8.5 L10.5 9 L8.2 10.4 A11 11 0 0 0 13.6 15.8 L15 13.5 L20 15.5 V19 A2 2 0 0 1 18 21 A15 15 0 0 1 3 6 A2 2 0 0 1 5 4 Z" fill="#fff"/></svg>'
F = f'''<div id="sF" class="sc" style="background:radial-gradient(ellipse at 50% 38%,#0E3550,#050B16 70%)">
<div id="fOne" class="big" style="top:200px;font-size:130px;opacity:0">One number.</div>
<svg id="fW" class="abs" style="left:0;top:0" width="1080" height="1400"></svg>
<div id="fP" class="abs" style="left:390px;top:520px;width:300px;height:300px;border-radius:50%;background:#123049;border:4px solid #2A5A80;display:flex;align-items:center;justify-content:center">{PHONE_IC}</div>
<div id="fS" class="big" style="top:920px;font-size:76px;letter-spacing:-1px;color:#9FB6CC">Ringing…</div></div>'''
I2 = I.replace("Never let a call go dark.", "Someone always answers.")
body = '<div id="stage" class="abs" style="inset:0">\n' + A + B + C + D + E + F + G + I2 + '</div>\n'
js_new = r'''
  const waves=(svg,x,y,t0,t,col,maxr)=>{let h='';if(t>=t0)for(let k=0;k<4;k++){const p=((t-t0)*0.9+k/4)%1;const r=40+p*maxr;h+=`<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${col}" stroke-width="${8*(1-p)+2}" opacity="${(1-p)*0.8}"/>`;}$(svg).innerHTML=h;};
  const ring=(id,t,on)=>{$(id).style.transform=on?`rotate(${Math.sin(t*55)*4}deg) translateY(${Math.abs(Math.sin(t*55))*-6}px)`:'none';};
  const lift=(id,p)=>{$(id).style.transform=`translate(${p*40}px,${-p*90}px) rotate(${p*-14}deg)`;};
  if(inA){const n=seg(t,K.n911-0.1,K.n911+0.25);$('a911').style.opacity=n;$('a911').style.transform=`scale(${n>0?back(n):0})`;
    const up=seg(t,K.hello0-0.5,K.hello0-0.1);ring('aP',t,up<=0);lift('ahand',eo(up));if(up<=0)waves('aRing',540,760,0,t,'rgba(233,220,192,.55)',420);else $('aRing').innerHTML='';
    const b=seg(t,K.hello0-0.05,K.hello0+0.2);$('aBub').style.opacity=b;$('aBub').style.transform=`scale(${b>0?back(b):0})`;$('sA').style.transform+=` scale(${1+0.04*t/5})`;}
  if(inB){const y=seg(t,K.yr-0.1,K.yr+0.25);$('bY').style.opacity=y;$('bY').style.transform=`scale(${y>0?back(y):0})`;
    [0,1,2].forEach(k=>{const q=seg(t,K.yr+0.4+k*0.3,K.yr+0.7+k*0.3);$('bS'+k).style.opacity=q;$('bS'+k).style.transform=`translateX(${(1-eo(q))*(k%2?300:-300)}px)`;});
    const s=seg(t,K.single-0.1,K.single+0.12);$('bNo').style.opacity=s;$('bNo').style.transform=`rotate(-5deg) scale(${s>0?2.2-1.2*eo(s):2.2})`;}
  if(inC){$('cT').style.opacity=seg(t,S.C,S.C+0.3);$('cA').style.opacity=seg(t,K.att-0.1,K.att+0.3);$('cB').style.opacity=seg(t,K.small-0.2,K.small+0.2);
    const ra=seg(t,K.att,S.D);$('cAb').style.width=(55*ra)+'%';const rb=seg(t,K.haley,S.D-0.6);$('cBb').style.width=(100*eio(rb))+'%';
    const w=seg(t,K.beat+0.6,K.beat+0.8);$('cWin').style.opacity=w;$('cWin').style.transform=`rotate(-5deg) scale(${w>0?2.2-1.2*eo(w):2.2})`;}
  if(inD){const flip=seg(t,K.built-0.2,K.week);const day=1+Math.floor(5.99*flip);const ph2=t>=K.feb-0.2;
    $('dDay').textContent=ph2?'16':String(day);$('dMon').textContent=ph2?'FEB 1968':'DAY';$('dDay').style.fontSize=ph2?'280px':'300px';
    const w=seg(t,K.week-0.1,K.week+0.12);$('dWk').style.opacity=ph2?0:w;$('dWk').style.transform=`rotate(-5deg) scale(${w>0?2.2-1.2*eo(w):2.2})`;
    const cal=ph2?1-seg(t,K.speaker-0.35,K.speaker):1;$('dCal').style.opacity=cal;$('dCal').style.transform=`scale(${ph2&&t<K.feb+0.3?1+0.1*Math.sin((t-K.feb)*20):1})`;
    const ph=seg(t,K.speaker-0.1,K.speaker+0.4);$('dPh').style.opacity=ph;
    const d0=K.dial;const digs=t<d0?'':t<d0+0.45?'9':t<d0+0.8?'9 1':'9 1 1';$('dDig').textContent=digs;$('dDig').style.opacity=t>=d0?1:0;
    const rot=t<d0?0:t<d0+0.45?-260*Math.sin(Math.PI*(t-d0)/0.45):t<d0+0.8?-60*Math.sin(Math.PI*(t-d0-0.45)/0.35):t<d0+1.15?-60*Math.sin(Math.PI*(t-d0-0.8)/0.35):0;
    $('ddial').style.transformOrigin='280px 318px';$('ddial').style.transform=`rotate(${rot}deg)`;}
  if(inE){$('eSign').style.opacity=seg(t,K.station-0.1,K.station+0.3);$('eSub').style.opacity=seg(t,K.station+0.2,K.station+0.5);
    const up=seg(t,K.bevill-0.1,K.bevill+0.4);const ringing=t>=K.red&&up<=0;ring('eP',t,ringing);if(ringing)waves('eRing',540,800,K.red,t,'rgba(217,56,44,.7)',440);else $('eRing').innerHTML='';
    lift('ehand',eo(up));$('eN').style.opacity=seg(t,K.bevill-0.1,K.bevill+0.3);
    const b=seg(t,K.hello-0.05,K.hello+0.2);$('eBub').style.opacity=b;$('eBub').style.transform=`scale(${b>0?back(b):0})`;}
  if(inF){const o=seg(t,K.one-0.1,K.one+0.25);$('fOne').style.opacity=o;$('fOne').style.transform=`scale(${o>0?back(o):0})`;
    const a=t>=K.always+0.3;if(!a)waves('fW',540,670,S.F,t,'rgba(159,182,204,.6)',380);else $('fW').innerHTML='';
    $('fP').style.background=a?'linear-gradient(120deg,#12D8D0,#0BB2E0 45%,#1670E0)':'#123049';$('fP').style.transform=`rotate(${a?0:Math.sin(t*40)*8}deg) scale(${a?1+0.08*Math.exp(-(t-K.always-0.3)*5):1})`;
    $('fS').textContent=a?'Answered ✓':'Ringing…';$('fS').style.color=a?'#3FE6F0':'#9FB6CC';}
'''
scr = SCR.replace("const i=seg(t,a,a+0.22)", "const i=a<=0?1:seg(t,a,a+0.22)")
a = scr.index("  if(inA){"); b = scr.index("  if(inG){")
scr = scr[:a] + js_new + scr[b:]
scr = scr.replace("const a=t>=K.first;", "const a=t>=K.ring;").replace("seg(t,K.first,K.first+0.3)", "seg(t,K.ring,K.ring+0.3)")
scr = scr.replace("const wB=$('windB').getContext('2d'),smD=$('smokeD').getContext('2d');", "")
scr = scr.replace("stars('starsA',260,1200);stars('starsE',220,1100);", "")
html = head + body + '<div id="cap" class="abs"></div>\n<div id="vig"></div>\n<canvas id="grain" width="270" height="480"></canvas>\n' + scr
open("/home/claude/reel22/reel.html", "w").write(html); print("ok")
