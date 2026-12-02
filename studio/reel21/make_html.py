exec(open("/home/claude/reel21/_parts.py").read())
ICE="#CFE9F5"; NIGHT="#06101E"; GOLD="#FFD98A"; RED="#FF5A4E"
head = HEAD.replace("</style>", """
.night{background:linear-gradient(#030812 0%,#071a30 55%,#0a2440 100%)}
.lab{font-weight:800;letter-spacing:6px;color:#9FC3DA;text-align:center}
.stamp{border:10px solid #FF5A4E;border-radius:24px;color:#FF5A4E;font-weight:900;letter-spacing:6px;text-align:center;background:rgba(6,16,30,.85)}
</style>""")
def titanic(w=520, lit=True, i="t"):
    port="".join(f'<circle cx="{40+k*22}" cy="96" r="4.5" fill="{GOLD if lit else "#1b2a3a"}"/>' for k in range(20))
    port+="".join(f'<circle cx="{60+k*22}" cy="78" r="4" fill="{GOLD if lit else "#1b2a3a"}" opacity=".9"/>' for k in range(17))
    fun="".join(f'<rect x="{150+k*75}" y="6" width="34" height="52" fill="#0b0f16" stroke="#2a3440" stroke-width="2"/>' for k in range(4))
    return (f'<svg width="{w}" height="{w*0.26}" viewBox="0 0 520 135"><g id="{i}">{fun}'
            f'<path d="M10 62 L500 62 L470 128 L40 128 Z" fill="#0b0f16" stroke="#2a3440" stroke-width="2"/><rect x="60" y="54" width="400" height="10" fill="#141c26"/>{port}'
            f'<line x1="100" y1="62" x2="110" y2="0" stroke="#2a3440" stroke-width="3"/><line x1="440" y1="62" x2="430" y2="0" stroke="#2a3440" stroke-width="3"/></g></svg>')
def steamer(w=320, i="c", funnels=1, col="#0b0f16", lit=False):
    fun="".join(f'<rect x="{130+k*60}" y="14" width="30" height="46" fill="{col}" stroke="#2a3440" stroke-width="2"/>' for k in range(funnels))
    port="".join(f'<circle cx="{50+k*24}" cy="88" r="4" fill="{GOLD if lit else "#1b2a3a"}"/>' for k in range(10))
    return (f'<svg width="{w}" height="{w*0.4}" viewBox="0 0 320 128"><g id="{i}">{fun}<line x1="70" y1="62" x2="74" y2="0" stroke="#2a3440" stroke-width="3"/><line x1="250" y1="62" x2="246" y2="4" stroke="#2a3440" stroke-width="3"/>'
            f'<path d="M8 62 L312 62 L292 122 L28 122 Z" fill="{col}" stroke="#2a3440" stroke-width="2"/>{port}</g></svg>')
def berg(w=200, h=180, fill=ICE):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 200 180"><path d="M0 180 L40 70 L70 96 L110 10 L150 80 L200 180 Z" fill="{fill}"/><path d="M110 10 L130 180 L200 180 L150 80 Z" fill="#9CC4DD"/></svg>'
RADIO = f'''<svg width="720" height="560" viewBox="0 0 720 560">
<rect x="20" y="120" width="680" height="380" rx="26" fill="#3A2617" stroke="#5a3d26" stroke-width="6"/>
<rect x="60" y="160" width="600" height="300" rx="16" fill="#1a120b"/>
{"".join(f'<circle cx="{150+k*140}" cy="250" r="54" fill="#2a1d12" stroke="#c9a46a" stroke-width="6"/><line x1="{150+k*140}" y1="250" x2="{150+k*140+30}" y2="222" stroke="#c9a46a" stroke-width="6" stroke-linecap="round"/>' for k in range(4))}
<circle id="radLamp" cx="360" cy="390" r="34" fill="#4CFF9A"/><circle id="radGlow" cx="360" cy="390" r="80" fill="rgba(76,255,154,.25)"/>
<rect x="520" y="360" width="90" height="60" rx="10" fill="#2a1d12" stroke="#c9a46a" stroke-width="4"/><rect id="radSw" x="548" y="330" width="34" height="60" rx="8" fill="#c9a46a" style="transform-origin:565px 390px"/>
<path d="M200 120 C200 30 520 30 520 120" fill="none" stroke="#111" stroke-width="22"/><rect x="170" y="100" width="60" height="80" rx="20" fill="#111"/><rect x="490" y="100" width="60" height="80" rx="20" fill="#111"/>
</svg>'''
PHONE_IC = '<svg width="200" height="200" viewBox="0 0 24 24"><path d="M5 4 H8.5 L10.5 9 L8.2 10.4 A11 11 0 0 0 13.6 15.8 L15 13.5 L20 15.5 V19 A2 2 0 0 1 18 21 A15 15 0 0 1 3 6 A2 2 0 0 1 5 4 Z" fill="#fff"/></svg>'
A = f'''<div id="sA" class="sc night"><canvas id="starsA" class="abs" width="1080" height="1100" style="left:0;top:0"></canvas>
<div class="abs" style="left:0;right:0;top:1050px;bottom:0;background:linear-gradient(#0a2440,#030812)"></div>
<div id="aT" class="abs" style="left:10px;top:860px">{titanic(720,True,"tA")}</div>
<div id="aC" class="abs" style="left:790px;top:950px">{steamer(260,"cA")}</div>
<svg id="aW" class="abs" style="left:0;top:0" width="1080" height="1300"></svg>
<div id="aQ" class="abs lab" style="left:730px;top:900px;width:350px;font-size:27px;letter-spacing:3px;opacity:0">SS CALIFORNIAN</div>
<div id="aL" class="abs lab" style="left:60px;top:780px;width:640px;font-size:34px;opacity:0">RMS TITANIC</div></div>'''
B = f'''<div id="sB" class="sc night"><canvas id="starsB" class="abs" width="1080" height="1100" style="left:0;top:0"></canvas>
<div class="abs" style="left:0;right:0;top:980px;bottom:0;background:linear-gradient(#0a2440,#030812)"></div>
<div id="bD" class="big" style="top:210px;font-size:120px;letter-spacing:-3px;opacity:0">APRIL 14, <span class="gtext">1912</span></div>
<div id="bC" class="abs" style="left:190px;top:790px">{steamer(700,"cB")}</div>
{"".join(f'<div id="bI{k}" class="abs" style="left:{x}px;top:{y}px;opacity:0;transform:scale({s})">{berg()}</div>' for k,(x,y,s) in enumerate([(40,860,1.0),(840,880,0.8),(110,1010,0.6),(780,1020,0.55),(450,1060,0.5)]))}
<div id="bL" class="abs lab" style="left:0;right:0;top:760px;font-size:36px;opacity:0">SS CALIFORNIAN · STOPPED FOR THE NIGHT</div></div>'''
C = f'''<div id="sC" class="sc" style="background:radial-gradient(ellipse at 50% 40%,#2a1d12,#080503 75%)">
<div id="cRad" class="abs" style="left:180px;top:420px">{RADIO}</div>
<div id="cN" class="abs lab" style="left:0;right:0;top:250px;font-size:32px;letter-spacing:4px;color:#E8D3A8;opacity:0">CYRIL EVANS · 20 · ONLY RADIO OPERATOR</div>
<div id="cOff" class="abs stamp" style="left:330px;right:330px;top:1040px;padding:16px 10px;font-size:90px;opacity:0;transform:rotate(-6deg)">OFF</div>
<div id="cDark" class="abs" style="inset:0;background:#000;opacity:0"></div>
<div id="cZ" class="abs" style="left:640px;top:300px;font-size:90px;font-weight:900;color:#9FC3DA;opacity:0">z z z</div></div>'''
D = f'''<div id="sD" class="sc night"><canvas id="starsD" class="abs" width="1080" height="1100" style="left:0;top:0"></canvas>
<div class="abs" style="left:0;right:0;top:1040px;bottom:0;background:linear-gradient(#0a2440,#030812)"></div>
<div id="dB" class="abs" style="left:700px;top:820px">{berg(300,280)}</div>
<div id="dT" class="abs" style="left:-60px;top:860px;transform-origin:80% 100%">{titanic(760,True,"tD")}</div>
<svg id="dW" class="abs" style="left:0;top:0" width="1080" height="1300"></svg>
<div id="dS" class="abs stamp" style="left:250px;right:250px;top:260px;padding:20px 10px;font-size:84px;opacity:0;transform:rotate(-5deg)">SOS</div>
<div id="dM" class="abs lab" style="left:0;right:0;top:420px;font-size:56px;color:#FF8A7E;opacity:0;letter-spacing:14px">· · · — — — · · ·</div></div>'''
E = f'''<div id="sE" class="sc night"><canvas id="starsE" class="abs" width="1080" height="1100" style="left:0;top:0"></canvas>
<div class="abs" style="left:0;right:0;top:1040px;bottom:0;background:linear-gradient(#0a2440,#030812)"></div>
<div id="eC1" class="abs" style="left:240px;top:840px">{steamer(600,"cE")}</div>
<svg id="eW" class="abs" style="left:0;top:0" width="1080" height="1300"></svg>
<div id="eNo" class="abs stamp" style="left:120px;right:120px;top:300px;padding:20px 10px;font-size:76px;opacity:0;transform:rotate(-5deg)">NOBODY LISTENING</div>
<div id="eC2" class="abs" style="left:-320px;top:860px;opacity:0">{steamer(560,"pE",1,"#0d1622",True)}</div>
{"".join(f'<div id="eI{k}" class="abs" style="left:{x}px;top:{y}px;opacity:0;transform:scale({s})">{berg()}</div>' for k,(x,y,s) in enumerate([(120,940,0.55),(520,980,0.5),(860,930,0.6)]))}
<div id="eLab" class="abs lab" style="left:0;right:0;top:760px;font-size:38px;opacity:0">RMS CARPATHIA · <span style="color:#3FE6F0">58 MILES AWAY</span></div>
<div id="eN" class="big" style="top:250px;font-size:230px;opacity:0"><span id="eNum" class="gtext">0</span></div>
<div id="eR" class="abs lab" style="left:0;right:0;top:500px;font-size:48px;color:#CFE9F5;opacity:0">PEOPLE RESCUED</div></div>'''
F = f'''<div id="sF" class="sc" style="background:radial-gradient(ellipse at 50% 38%,#0E3550,#050B16 70%)">
<svg id="fW" class="abs" style="left:0;top:0" width="1080" height="1400"></svg>
<div id="fP" class="abs" style="left:390px;top:480px;width:300px;height:300px;border-radius:50%;background:#123049;border:4px solid #2A5A80;display:flex;align-items:center;justify-content:center">{PHONE_IC}</div>
<div id="fS" class="big" style="top:880px;font-size:76px;letter-spacing:-1px;color:#9FB6CC">Ringing…</div></div>'''
body = '<div id="stage" class="abs" style="inset:0">\n' + A + B + C + D + E + F + G + I + '</div>\n'
js_new = r'''
  const waves=(svg,x,y,t0,t,col,maxr,clipx)=>{let h='';for(let k=0;k<4;k++){const p=((t-t0)*0.9+k/4)%1;if(t<t0)continue;const r=40+p*maxr;h+=`<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${col}" stroke-width="${8*(1-p)+2}" opacity="${(1-p)*0.9}"/>`;}$(svg).innerHTML=h;};
  if(inA){const z=1+0.05*t/5;$('sA').style.transform+=` scale(${z})`;waves('aW',150,860,0.3,t,'rgba(255,214,120,.9)',620);
    $('aL').style.opacity=seg(t,0.4,0.9);$('aQ').style.opacity=seg(t,K.hook,K.hook+0.4);
    const h=seg(t,K.help-0.1,K.help+0.3);$('aC').style.filter=`brightness(${1-0.5*h})`;}
  if(inB){const d=seg(t,K.date-0.1,K.date+0.25);$('bD').style.opacity=d;$('bD').style.transform=`scale(${d>0?back(d):0})`;
    $('bL').style.opacity=seg(t,K.cal,K.cal+0.4);$('bC').style.transform=`translateY(${Math.sin(t*1.4)*5}px)`;
    [0,1,2,3,4].forEach(k=>{const q=seg(t,K.ice-0.6+k*0.12,K.ice-0.2+k*0.12);$('bI'+k).style.opacity=q;$('bI'+k).style.marginTop=((1-eo(q))*60+Math.sin(t*1.2+k)*6)+'px';});}
  if(inC){$('cN').style.opacity=seg(t,K.evans-0.2,K.evans+0.3);const off=t>=K.off+0.25;
    $('radLamp').setAttribute('fill',off?'#123':'#4CFF9A');$('radGlow').setAttribute('opacity',off?0:0.6+0.4*Math.sin(t*9));
    $('radSw').style.transform=`rotate(${off?-40:0}deg)`;const o=seg(t,K.off+0.2,K.off+0.35);$('cOff').style.opacity=o;$('cOff').style.transform=`rotate(-6deg) scale(${o>0?2.2-1.2*eo(o):2.2})`;
    const dk=seg(t,K.bed-0.4,K.bed+0.4);$('cDark').style.opacity=0.55*dk;$('cZ').style.opacity=dk;$('cZ').style.transform=`translateY(${-30*Math.sin(t*2)}px)`;$('sC').style.transform+=` scale(${1+0.04*(t-S.C)/5})`;}
  if(inD){const hit=K.iceberg;const p=seg(t,S.D,hit);$('dT').style.left=(-260+260*eo(p))+'px';
    const sh=t>hit&&t<hit+0.5?Math.sin(t*90)*10*Math.exp(-(t-hit)*6):0;$('dT').style.transform=`translateX(${sh}px) rotate(${t>hit?Math.min(4,(t-hit)*1.2):0}deg)`;
    if(t>=K.distress-0.3)waves('dW',$('dT').offsetLeft+150,860,K.distress-0.3,t,'rgba(255,90,78,.95)',760);else $('dW').innerHTML='';
    const s=seg(t,K.distress-0.1,K.distress+0.12);$('dS').style.opacity=s;$('dS').style.transform=`rotate(-5deg) scale(${s>0?2.2-1.2*eo(s):2.2})`;$('dM').style.opacity=seg(t,K.distress+0.3,K.distress+0.6)*(0.6+0.4*Math.sin(t*10));}
  if(inE){const part2=t>=K.carp-0.15;
    $('eC1').style.opacity=part2?0:1;$('eW').style.display=part2?'none':'block';if(!part2)waves('eW',-200,700,S.E,t,'rgba(255,90,78,.8)',1500);
    const n=seg(t,K.nobody-0.1,K.nobody+0.12);$('eNo').style.opacity=part2?0:n;$('eNo').style.transform=`rotate(-5deg) scale(${n>0?2.2-1.2*eo(n):2.2})`;
    const c2=seg(t,K.carp-0.15,K.carp+0.3);$('eC2').style.opacity=c2;const mv=seg(t,K.carp,K.rescued);$('eC2').style.left=(-320+640*eo(mv))+'px';
    $('eLab').style.opacity=part2?seg(t,K.miles-0.2,K.miles+0.2)*(1-seg(t,K.rescued-0.3,K.rescued)):0;
    [0,1,2].forEach(k=>{$('eI'+k).style.opacity=part2?seg(t,K.raced-0.4,K.raced):0;});
    const r=seg(t,K.rescued,K.n705+0.6);$('eN').style.opacity=seg(t,K.rescued-0.1,K.rescued+0.2);$('eNum').textContent=Math.round(705*eo(r));$('eR').style.opacity=seg(t,K.rescued+0.2,K.rescued+0.5);
    if(t>K.n705+0.6)$('eN').style.transform=`scale(${1+0.02*Math.sin(t*6)})`;}
  if(inF){const a=t>=K.answers;if(!a)waves('fW',540,630,S.F,t,'rgba(159,182,204,.6)',380);else $('fW').innerHTML='';
    $('fP').style.background=a?'linear-gradient(120deg,#12D8D0,#0BB2E0 45%,#1670E0)':'#123049';$('fP').style.transform=`rotate(${a?0:Math.sin(t*40)*8}deg) scale(${a?1+0.08*Math.exp(-(t-K.answers)*5):1})`;
    $('fS').textContent=a?'Answered ✓':'Ringing…';$('fS').style.color=a?'#3FE6F0':'#9FB6CC';}
'''
scr = SCR.replace("const i=seg(t,a,a+0.22)", "const i=a<=0?1:seg(t,a,a+0.22)")
a = scr.index("  if(inA){"); b = scr.index("  if(inG){")
scr = scr[:a] + js_new + scr[b:]
scr = scr.replace("const a=t>=K.first;", "const a=t>=K.ring;").replace("seg(t,K.first,K.first+0.3)", "seg(t,K.ring,K.ring+0.3)")
scr = scr.replace("const wB=$('windB').getContext('2d'),smD=$('smokeD').getContext('2d');", "")
scr = scr.replace("stars('starsA',260,1200);stars('starsE',220,1100);", "stars('starsA',260,1100);stars('starsB',200,1000);stars('starsD',220,1100);stars('starsE',220,1100);")
html = head + body + '<div id="cap" class="abs"></div>\n<div id="vig"></div>\n<canvas id="grain" width="270" height="480"></canvas>\n' + scr
open("/home/claude/reel21/reel.html", "w").write(html); print("ok")
