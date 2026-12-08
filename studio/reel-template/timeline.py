import json, subprocess, numpy as np, soundfile as sf, os, random
os.chdir('/home/claude/dai')
SR=44100; FPS=30
def load(p):
    tmp='/tmp/_l.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ac','1','-ar',str(SR),tmp],check=True)
    a,_=sf.read(tmp,dtype='float32'); return a
hook=load('audio/reel1-hook.mp3'); cta=load('audio/reel1-cta.mp3'); call=load('audio/call4.mp3')
t=json.load(open('tx/hindi-4.json')); ws=[w for w in t['words'] if w['type']=='word']
roman=("Namaste, main Priya bol rahi hoon Dynamo Electric Scooter se. Main ek AI assistant hoon. "
"Aap scooter apne liye dekh rahe hain ya dealership ya distributorship mein interested hain? Apne liye. Okay, badhiya. "
"Aap kis shehar ya area mein scooter lena chahenge? Jaipur. Achha, aapke sabse paas hamara Dynamo Electric Vehicle Company outlet showroom hai Jaipur mein. "
"Aapka naam jaan sakte hain? Vaibhav. Achha ji, dhanyavaad. Showroom ki details aapke WhatsApp par bhejti hain aur showroom wale aapko jald call karenge. Aapka din achha rahe.").split()
assert len(roman)==len(ws),(len(roman),len(ws))
caller={29,30,42,62}
# --- trim long gaps in the call (cap 0.7 s), build new call track + word times
segs=[]; cur=[ws[0]['start']-0.25, None]
newwords=[]; out=[]; tpos=0.0
# split into chunks at gaps > 0.7
chunks=[[0]]
for i in range(1,len(ws)):
    if ws[i]['start']-ws[i-1]['end']>0.7: chunks.append([i])
    else: chunks[-1].append(i)
pieces=[]; offs={}
for ci,ch in enumerate(chunks):
    s=max(0, ws[ch[0]]['start']-(0.28 if ci==0 else 0.2)); e=ws[ch[-1]]['end']+0.2
    if ci==len(chunks)-1: e=min(len(call)/SR, ws[ch[-1]]['end']+0.35)
    if pieces: tpos+=0.3   # gap between pieces => 0.2+0.3+0.2 = 0.7 s
    seg=call[int(s*SR):int(e*SR)].copy()
    f=int(0.01*SR); seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
    pieces.append((tpos,seg))
    for i in ch: offs[i]=tpos-s
    tpos+=len(seg)/SR
CALL_LEN=tpos
callw=[dict(i=i,t0=ws[i]['start']+offs[i],t1=ws[i]['end']+offs[i],w=roman[i],dev=ws[i]['text'],spk='C' if i in caller else 'A') for i in range(len(ws))]
# --- global timeline
H0=0.15; C0=5.75; CTA_OFF=7.45
X0=C0+CALL_LEN+0.3
CTA_LEN=len(cta)/SR-CTA_OFF
TOTAL=round(X0+CTA_LEN+2.1,2)
N=int(TOTAL*SR)
voice=np.zeros(N,np.float32)
def put(buf,a,t,g=1.0):
    i=int(t*SR); j=min(N,i+len(a)); buf[i:j]+=a[:j-i]*g
put(voice,hook,H0,1.0)
callbuf=np.zeros(N,np.float32)
for tp,seg in pieces: put(callbuf,seg,C0+tp,1.0)
ctaa=cta[int(CTA_OFF*SR):]; put(voice,ctaa,X0,1.0)
# loudness match: normalise call and VO RMS (speech parts)
def rms(a): a=a[np.abs(a)>0.01]; return np.sqrt(np.mean(a**2)) if len(a) else 1
callbuf*= (rms(voice)/rms(callbuf))*0.95
# --- words for captions
def spread(text,t0,t1):
    toks=text.split(); L=sum(len(x) for x in toks); out=[]; t=t0
    for x in toks:
        d=(t1-t0)*len(x)/L; out.append(dict(w=x,t0=round(t,3),t1=round(t+d,3))); t+=d
    return out
hookw=spread("Ek customer ne scooter showroom ko call kiya...",H0+0.0,H0+2.41)+spread("aur phone uthaya AI ne!",H0+2.83,H0+4.69)+spread("Suniye...",H0+5.06,H0+5.40)
c=X0-CTA_OFF
ctaw=spread("Ye hai Dynamo AI.",c+7.58,c+8.98)+spread("Aapke business ki har call, sirf chaar rupaye minute mein.",c+9.39,c+12.29)+spread("Comment kijiye TRIAL, aur das minute free try kijiye!",c+12.71,c+15.45)
allw=[dict(w=x['w'],t0=x['t0'],t1=x['t1'],spk='V') for x in hookw]+[dict(w=x['w'],t0=round(C0+x['t0'],3),t1=round(C0+x['t1'],3),spk=x['spk']) for x in callw]+[dict(w=x['w'],t0=x['t0'],t1=x['t1'],spk='V') for x in ctaw]
# caption groups: up to 3 words, break after punctuation or speaker change
groups=[]; g=[]
for w in allw:
    if g and (len(g)>=3 or g[-1]['w'][-1] in '.,?!' or g[-1]['spk']!=w['spk']):
        groups.append(g); g=[]
    g.append(w)
groups.append(g)
# transcript sentences for bubbles (call only)
sents=[]; s=None
for x in callw:
    if s is None or s['spk']!=x['spk'] or s['done']:
        if s: sents.append(s)
        s=dict(spk=x['spk'],words=[],t0=C0+x['t0'],done=False)
    s['words'].append(x['w']); s['t1']=C0+x['t1']
    if x['w'][-1] in '.?': s['done']=True
sents.append(s)
for s in sents: s['text']=' '.join(s['words']); del s['words']; del s['done']
def ct(i): return round(C0+callw[i]['t0'],3)
beats=[
 dict(t=0.0, kicker="ek customer ne showroom ko call kiya...", head=["PHONE UTHAYA","AI NE"], acc="AI"),
 dict(t=C0, kicker="pehle hi second mein bata diya...", head=["“MAIN EK","AI HOON”"], acc="AI"),
 dict(t=ct(15)-0.1, kicker="phir sahi sawaal...", head=["LEAD","QUALIFY KIYA"], acc="QUALIFY"),
 dict(t=ct(43)-0.1, kicker="customer bola: Jaipur...", head=["NEAREST SHOWROOM","BATA DIYA"], acc="SHOWROOM"),
 dict(t=ct(57)-0.1, kicker="naam bhi note kar liya...", head=["LEAD","SAVE HO GAYA"], acc="SAVE"),
 dict(t=ct(66)-0.1, kicker="aur call khatam hote hi...", head=["DETAILS","WHATSAPP PAR"], acc="WHATSAPP"),
 dict(t=round(c+7.45,3), kicker="ye hai...", head=["DYNAMO AI"], acc="AI"),
 dict(t=round(c+12.6,3), kicker="10 minute free try...", head=["COMMENT","“TRIAL”"], acc="TRIAL"),
 dict(t=round(X0+CTA_LEN+0.05,3), kicker="roz aise real calls...", head=["FOLLOW KARO"], acc="FOLLOW"),
]
ev=dict(answer=round(H0+2.9,3), callStart=C0, callEnd=round(C0+CALL_LEN,3), cta=X0,
        interest=ct(29), city=ct(42), loc=ct(53), lead=ct(62), wa=ct(70), logo=round(c+7.58,3), chips=round(c+9.39,3), comment=round(c+12.71,3), dm=round(c+14.2,3), follow=round(X0+CTA_LEN+0.05,3))
# --- SFX + music
rng=np.random.default_rng(7)
sfx=np.zeros(N,np.float32)
def env(n,a=0.005,r=0.2):
    e=np.ones(n); ai=int(a*SR); ri=int(r*SR); e[:ai]=np.linspace(0,1,ai); e[-ri:]*=np.linspace(1,0,ri); return e
def tone(f,d,g=0.3,a=0.005,r=0.1):
    tt=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*tt)*env(len(tt),a,r)*g).astype(np.float32)
def whoosh(d=0.45,g=0.18):
    n=int(d*SR); x=rng.standard_normal(n).astype(np.float32)
    # band sweep via simple one-pole lowpass with moving cutoff
    y=np.zeros(n,np.float32); a=0.0
    for i in range(n):
        k=0.02+0.5*(i/n)**1.5; a+=k*(x[i]-a); y[i]=a
    y-=np.convolve(y,np.ones(30)/30,'same')
    return y*np.hanning(n).astype(np.float32)*g*4
W=whoosh()
def mixs(*xs):
    n=max(len(x) for x in xs); o=np.zeros(n,np.float32)
    for x in xs: o[:len(x)]+=x
    return o
def pop(g=0.25): return mixs(tone(880,0.07,g,0.002,0.05),tone(1320,0.05,g*0.5,0.002,0.04))
def ding(): return mixs(tone(1567,0.35,0.22,0.003,0.3),tone(2093,0.3,0.12,0.003,0.28))
def tick(): return tone(2400,0.025,0.12,0.001,0.02)
# ringtone (iPhone-like marimba pattern) 0..answer
def mar(f,d): tt=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*tt)*np.exp(-tt*9)*0.28+np.sin(2*np.pi*2*f*tt)*np.exp(-tt*14)*0.08).astype(np.float32)
pat=[(0,659),(0.15,988),(0.3,880),(0.45,988),(0.6,659),(0.9,659),(1.05,988),(1.2,880),(1.35,988),(1.5,659)]
for k in range(2):
    for dt,f in pat:
        tt=0.1+k*1.4+dt
        if tt<ev['answer']-0.05: put(sfx,mar(f,0.35),tt,0.9)
put(sfx,tone(523,0.12,0.25),ev['answer'],1); put(sfx,tone(784,0.2,0.25),ev['answer']+0.09,1)
for b in beats[1:]: put(sfx,W,max(0,b['t']-0.15),1)
for s in sents: put(sfx,pop(0.12),s['t0'],1)
put(sfx,ding(),ev['wa']+0.15,1); put(sfx,pop(0.2),ev['loc'],1); put(sfx,ding()*0.6,ev['lead'],1)
# riser into logo
n=int(1.2*SR); tt=np.arange(n)/SR; f=200+800*(tt/1.2)**2
put(sfx,(np.sin(2*np.pi*np.cumsum(f)/SR)*0.05*(tt/1.2)).astype(np.float32),ev['logo']-1.2,1)
put(sfx,tone(98,0.6,0.35,0.002,0.5),ev['logo'],1)
for i,ch in enumerate("TRIAL"): put(sfx,tick(),ev['comment']+0.35+i*0.12,1)
put(sfx,pop(0.2),ev['comment']+1.1,1); put(sfx,ding()*0.8,ev['dm'],1); put(sfx,pop(0.22),ev['follow']+0.8,1)
# music bed: pad + soft pulse, 100 bpm, A minor-ish
tt=np.arange(N)/SR; bpm=100; beat=60/bpm
chords=[[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7],[164.8,207.7,246.9]]
pad=np.zeros(N,np.float32)
for ci in range(int(TOTAL/(beat*8))+1):
    s0=ci*beat*8; s1=s0+beat*8; i0=int(s0*SR); i1=min(N,int(s1*SR))
    if i0>=N: break
    seg=tt[i0:i1]-s0; ch=chords[ci%4]
    v=sum(np.sin(2*np.pi*fq*seg)+0.3*np.sin(2*np.pi*fq*2.003*seg) for fq in ch)/len(ch)
    e=np.minimum(1,np.minimum(seg/0.6,(beat*8-seg)/0.6)); pad[i0:i1]=v*e*0.06
kick=np.zeros(N,np.float32)
k=np.arange(int(0.25*SR))/SR; kk=(np.sin(2*np.pi*(50+80*np.exp(-k*30))*k)*np.exp(-k*12)*0.35).astype(np.float32)
hat=(rng.standard_normal(int(0.04*SR))*np.exp(-np.arange(int(0.04*SR))/SR*90)*0.04).astype(np.float32)
x=0.0
while x<TOTAL:
    put(kick,kk,x,1); put(kick,hat,x+beat/2,1); x+=beat
music=pad+kick
# duck music under speech
sp=np.abs(voice+callbuf); win=int(0.15*SR)
envs=np.convolve(sp,np.ones(win)/win,'same'); duck=1-0.55*np.clip(envs/0.05,0,1)
music*=duck
music[:int(ev['answer']*SR)]*=0.35  # quieter under the ringtone
mix=voice+callbuf+sfx+music
mix/=max(1,np.max(np.abs(mix))/0.95)
sf.write('build/mix.wav',mix,SR)
# envelope per frame for the visuals (whole mix speech) and call-only
nf=int(TOTAL*FPS)
def fenv(a):
    out=[]
    for f in range(nf):
        s=a[int(f/FPS*SR):int((f+1)/FPS*SR)]; out.append(float(np.sqrt(np.mean(s**2))) if len(s) else 0)
    m=max(out) or 1; return [round(v/m,3) for v in out]
data=dict(total=TOTAL,fps=FPS,frames=nf,beats=beats,ev=ev,groups=[[dict(w=w['w'],t0=w['t0'],t1=w['t1'],spk=w['spk']) for w in g] for g in groups],
          sents=sents,envMix=fenv(voice+callbuf+sfx*0.5),envCall=fenv(callbuf))
json.dump(data,open('reel1/src/data.json','w'),ensure_ascii=False)
print('TOTAL',TOTAL,'CALL_LEN',round(CALL_LEN,2),'frames',nf); print(json.dumps(ev)); print([ (b['t'],b['head']) for b in beats])
