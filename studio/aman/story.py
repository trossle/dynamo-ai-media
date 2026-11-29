from PIL import Image, ImageDraw, ImageFont
import numpy as np, soundfile as sf
W=1080; F="/usr/share/fonts/truetype/google-fonts/Poppins-"
fb=ImageFont.truetype(F+"Bold.ttf",62)
RED={"Super","Bond","Pakka","vase!"}
caps=[("Ghar mein cricket...",0.0,2.95,220),("...aur mummy ka favourite vase!",2.95,6.0,220),
      ("Tension nahi, Super Bond hai na",6.0,11.0,1500),("Thoda dabaao...",11.0,13.6,1330),
      ("Pakka jud gaya!",13.6,16.0,1330),("Agli baar cricket bahar!",16.0,21.0,220)]
for i,(t,a,b,y) in enumerate(caps):
    im=Image.new("RGBA",(W,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    w=d.textlength(t,font=fb)
    if w>W-120:
        fb2=ImageFont.truetype(F+"Bold.ttf",int(62*(W-120)/w)); 
    else: fb2=fb
    w=d.textlength(t,font=fb2); x=(W-w)/2 if i not in (3,4) else 70
    d.rounded_rectangle((x-34,y-20,x+w+34,y+fb2.size+34),radius=28,fill=(255,255,255,242))
    cx=x
    for wd in t.split(" "):
        col=(200,30,30) if wd in RED else (25,25,25)
        d.text((cx,y),wd,font=fb2,fill=col); cx+=d.textlength(wd+" ",font=fb2)
    im.save(f"vc{i}.png")
# music: none in shot 1 (real sound), warm bed from 6 s, chime on end card at 21 s
SR=48000; D=24.0; t=np.arange(int(D*SR))/SR; mus=np.zeros_like(t)
nf=lambda m:440*2**((m-69)/12)
ch=[[50,54,57,62],[55,59,62,67],[52,55,59,64],[57,61,64,69]]
for k in range(8):
    s0=6.0+k*2.0; n=int(2.3*SR); tt=np.arange(n)/SR; e=np.clip(tt/0.3,0,1)*np.clip((2.3-tt)/0.5,0,1)
    seg=sum(np.sin(2*np.pi*nf(m)*tt) for m in ch[k%4])*0.17*e+np.sin(2*np.pi*nf(ch[k%4][0]-12)*tt)*0.22*e
    i=int(s0*SR); j=min(len(t),i+n); mus[i:j]+=seg[:j-i]
    if s0>=11:
        for b in range(4):
            ii=int((s0+b*0.5)*SR); m=int(0.15*SR); tb=np.arange(m)/SR
            if ii+m<len(t): mus[ii:ii+m]+=np.sin(2*np.pi*(60+40*np.exp(-tb*30))*tb)*np.exp(-tb*18)*(0.45 if b%2==0 else 0.2)
for m,dl in ((74,0),(78,0.08),(81,0.16)):
    ii=int((21.05+dl)*SR); n=int(1.8*SR); tb=np.arange(n)/SR; mus[ii:ii+n]+=np.sin(2*np.pi*nf(m)*tb)*np.exp(-tb*2.3)*0.28
mus*=np.clip((t-6.0)/0.8,0,1)*np.clip((D-t)/1.0,0,1)+ (t>21)*0  # fade in at 6 s
mus/=np.abs(mus).max(); sf.write("vmusic.wav",np.stack([mus,mus],1),SR)
