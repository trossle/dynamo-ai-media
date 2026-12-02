import asyncio, sys
sys.path.insert(0, "/home/claude/regreel")
from reg import *
CALLS = [("Hindi", "Namaste, 2BHK ka price kya hai?", "Namaste! 2BHK ki price list abhi WhatsApp kar rahi hoon."),
         ("English", "Hi, is the clinic open on Sunday?", "Yes, Sunday 10 to 2. Shall I book a slot for you?"),
         ("Tamil", "Vanakkam, demo class eppo?", "Vanakkam! Saturday 5 mani-ku demo class irukku.")]
B = ""
for i, (lang, q, a) in enumerate(CALLS):
    B += f'''<div id="q{i}" style="opacity:0;align-self:flex-start;max-width:820px">
<div style="font-size:26px;font-weight:600;color:#9FB6CC;margin:0 0 8px 14px">Caller · {lang}</div>
<div style="padding:24px 30px;border-radius:34px 34px 34px 10px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.14);font-size:38px;font-weight:600;line-height:1.3">{q}</div></div>
<div id="a{i}" style="opacity:0;align-self:flex-end;max-width:820px;text-align:right">
<div style="font-size:26px;font-weight:600;color:#7FF3EE;margin:0 14px 8px 0">Dynamo AI · {lang}</div>
<div style="padding:24px 30px;border-radius:34px 34px 10px 34px;background:{GRADH};color:#04263F;font-size:38px;font-weight:700;line-height:1.3;text-align:left">{a}</div></div>'''
R7 = dict(name="Dynamo-AI-Reel-Every-Language", dur=14.0, events=[0.2, 1.3, 2.4, 3.3, 4.6, 5.5, 6.8, 7.7, 10.6],
  html=f'''<div class="abs" style="inset:0;background:{NAVYBG}"></div>{HEADER("#FFFFFF","g7")}
<div id="h1" class="abs" style="left:84px;right:84px;top:290px;font-size:92px;font-weight:700;letter-spacing:-4px;line-height:1.04;opacity:0">Your callers speak<br><span style="background:{GRADH};-webkit-background-clip:text;background-clip:text;color:transparent">different languages.</span></div>
<div id="tag" class="abs" style="left:84px;top:520px;font-size:30px;font-weight:600;color:#9FB6CC;opacity:0">Example calls</div>
<div id="stack" class="abs" style="left:84px;right:84px;top:590px;display:flex;flex-direction:column;gap:22px">{B}</div>''' + END.replace("__ENDLINE__", "Hindi, English and<br>regional languages."),
  js="""const Q=[1.3,3.3,5.5];window.render=function(t){pop('h1',t,0.2);pop('tag',t,1.0,0,20);
Q.forEach((a,i)=>{pop('q'+i,t,a,-80,0);pop('a'+i,t,a+1.1,80,0);});
const s=seg(t,7.6,8.6);$('stack').style.transform=`translateY(${-eo(s)*0}px)`;endc(t,10.6);}""")
if __name__ == "__main__": asyncio.run(render(R7))
