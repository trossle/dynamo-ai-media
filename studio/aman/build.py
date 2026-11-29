from PIL import Image, ImageDraw, ImageFont
import numpy as np, soundfile as sf
W=1080; F="/usr/share/fonts/truetype/google-fonts/Poppins-"
RED={"Super","Bond","pakka!","vroom!","nikal"}
caps=[("Naya toy...",0,1.6,200),("...aur wheel nikal gaya!",1.6,5,200),("1-2 boond Super Bond",5,10,140),
      ("Thoda dabaao...",10,12.6,90),("...ho gaya pakka!",12.6,15,90),("Phir se vroom vroom!",15,20,200)]
for i,(t,a,b,y) in enumerate(caps):
    fb=ImageFont.truetype(F+"Bold.ttf",64); im=Image.new("RGBA",(W,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    w=d.textlength(t,font=fb)
    if w>W-140: fb=ImageFont.truetype(F+"Bold.ttf",int(64*(W-140)/w)); w=d.textlength(t,font=fb)
    x=(W-w)/2; d.rounded_rectangle((x-34,y-20,x+w+34,y+fb.size+34),radius=28,fill=(255,255,255,242))
    cx=x
    for wd in t.split(" "):
        d.text((cx,y),wd,font=fb,fill=(200,30,30) if wd in RED else (25,25,25)); cx+=d.textlength(wd+" ",font=fb)
    im.save(f"jc{i}.png")
SR=48000; D=23.0; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(3)
mus=np.zeros(N); sfx=np.zeros(N)
nf=lambda m:440*2**((m-69)/12)
def add(buf,x,st,g=1.0):
    i=int(st*SR); j=min(N,i+len(x)); 
    if i<N: buf[i:j]+=x[:j-i]*g
def pl(f,L=0.35,dec=6,h=((1,1),(2,.35),(3,.12))):
    tt=np.arange(int(L*SR))/SR; return sum(g*np.sin(2*np.pi*f*k*tt) for k,g in h)*np.exp(-tt*dec)*np.clip(tt/0.004,0,1)
def nz(L,lp=None):
    x=rng.standard_normal(int(L*SR))
    if lp: k=int(SR/lp); x=np.convolve(x,np.ones(k)/k,'same')
    return x
# room tone
sfx+=nz(D,800)*0.004
# A: playful pluck melody until pop
mel=[72,76,79,76,74,77,81,77]
for k in range(7):
    if k*0.22<1.6: add(mus,pl(nf(mel[k%8])),k*0.22,0.22)
add(mus,pl(nf(48),0.6,4),0,0.2); add(mus,pl(nf(55),0.6,4),0.88,0.18)
# pop + boing + rattle
add(sfx,nz(0.03)*np.exp(-np.arange(int(0.03*SR))/SR*120),1.62,0.6)
tt=np.arange(int(0.35*SR))/SR; add(sfx,np.sin(2*np.pi*np.cumsum(420-260*tt/0.35)/SR)*np.exp(-tt*9),1.63,0.25)
for k in range(9): add(sfx,nz(0.012,4000)*np.exp(-np.arange(int(0.012*SR))/SR*300),1.75+k*0.08,0.25*(1-k/10))
# sad descending
for k,m in enumerate([67,65,62]): add(mus,pl(nf(m),0.9,2.5,((1,1),(2,.2))),2.4+k*0.6,0.16)
# B: pad + whooshes + drips
def pad(st,L,ch,g):
    tt=np.arange(int(L*SR))/SR; e=np.clip(tt/0.6,0,1)*np.clip((L-tt)/0.6,0,1)
    add(mus,sum(np.sin(2*np.pi*nf(m)*tt) for m in ch)*e,st,g)
pad(5.0,5.2,[57,60,64],0.05)
def whoosh(st,L=0.6,g=0.25):
    x=nz(L,2500); e=np.sin(np.linspace(0,np.pi,len(x)))**2; add(sfx,x*e,st,g)
whoosh(5.0); whoosh(8.7)
for st in (6.95,8.15):
    tt=np.arange(int(0.25*SR))/SR; add(sfx,np.sin(2*np.pi*np.cumsum(1400-700*tt/0.25)/SR)*np.exp(-tt*22),st,0.35)
# C: press click, claps, warm music returns
add(sfx,nz(0.02,6000)*np.exp(-np.arange(int(0.02*SR))/SR*200),11.2,0.5)
for st in (14.0,14.28,14.56,14.84):
    add(sfx,nz(0.05,5000)*np.exp(-np.arange(int(0.05*SR))/SR*60),st,0.35)
ch=[[60,64,67],[65,69,72],[67,71,74],[64,67,72]]
for k in range(5):
    pad(12.4+k*2.0,2.2,ch[k%4],0.07)
    for b in range(4):
        st=12.4+k*2.0+b*0.5
        if st<20.3: add(mus,pl(nf(ch[k%4][b%3]+12),0.25,8),st,0.12); add(mus,pl(nf(ch[k%4][0]-12),0.3,7),st,0.2 if b%2==0 else 0.08)
# D: toy roll whir
x=nz(2.4,1800); x*=np.sin(np.linspace(0,np.pi,len(x))); add(sfx,x*(1+0.5*np.sin(2*np.pi*14*np.arange(len(x))/SR)),15.6,0.12)
# end chime
for m,dl in ((74,0),(78,0.08),(81,0.16)): add(mus,pl(nf(m),1.8,2.3,((1,1),(2,.15))),20.05+dl,0.26)
mix=mus+sfx; mix*=np.clip((D-t)/0.8,0,1); mix/=np.abs(mix).max()*1.05
sf.write("jmix.wav",np.stack([mix,mix],1),SR)
