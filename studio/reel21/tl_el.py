import json,re,numpy as np,soundfile as sf,subprocess
from scipy.signal import resample_poly
vo=json.load(open("vo.json"))
starts=[round(0.25+v["abs"],3) for v in vo]
END=round(starts[-1]+vo[-1]["dur"]+2.6,2)
words=[]
for i,v in enumerate(vo):
    for w in v["words"]: words.append({"d":w["d"],"t":round(starts[i]+w["t"],3),"l":i})
def wt(line,sub):
    for w in words:
        if w["l"]==line and sub.lower() in w["d"].lower(): return w["t"]
    raise Exception(sub)
HL={"closest","titanic","help.","1912.","californian","ice.","only","evans,","off","bed.","iceberg,","distress","nobody","listening.","carpathia,","58","705","people.","call","answers","dynamo","ai","every","first","ring,","free,","10"}
chunks=[];cur=[]
for n,w in enumerate(words):
    cur.append(w)
    nxt=words[n+1] if n+1<len(words) else None
    if re.search(r'[,.?…]$',w["d"]) or len(cur)>=3 or (nxt and nxt["l"]!=w["l"]):
        chunks.append(cur);cur=[]
if cur: chunks.append(cur)
caps=[]
for k,c in enumerate(chunks):
    a=c[0]["t"]; b=chunks[k+1][0]["t"] if k+1<len(chunks) else starts[-1]+vo[-1]["dur"]+0.3
    lineend=starts[c[-1]["l"]]+vo[c[-1]["l"]]["dur"]+0.25
    b=min(b,lineend) if (k+1<len(chunks) and chunks[k+1][0]["l"]!=c[-1]["l"]) else b
    html=" ".join(f'<span class="y">{w["d"]}</span>' if w["d"].lower() in HL else w["d"] for w in c)
    caps.append([html,round(a-0.03,3),round(b,3)])
S={"A":0,"B":starts[1],"C":starts[2],"D":starts[3],"E":starts[4],"F":starts[5],"G":starts[6],"I":starts[7],"END":END}
K={"hook":wt(0,"Titanic"),"help":wt(0,"help."),
 "date":wt(1,"14,"),"cal":wt(1,"Californian"),"ice":wt(1,"ice."),
 "evans":wt(2,"Evans,"),"off":wt(2,"off"),"bed":wt(2,"bed."),
 "minutes":wt(3,"Minutes"),"iceberg":wt(3,"iceberg,"),"distress":wt(3,"distress"),
 "nobody":wt(4,"nobody"),"carp":wt(4,"Carpathia,"),"miles":wt(4,"58"),"raced":wt(4,"raced"),"rescued":wt(4,"rescued"),"n705":wt(4,"705"),
 "callm":wt(5,"call"),"answers":wt(5,"answers"),
 "dyn":wt(6,"Dynamo"),"ring":wt(6,"first"),"247":wt(6,"day"),"hindi":wt(6,"every"),"eng":wt(6,"ring,"),"reg":wt(6,"night.")}
PUNCH=[K["help"],K["date"],K["off"],K["iceberg"],K["nobody"],K["n705"],K["answers"],K["dyn"],K["ring"]]
# VO track
SR2=44100; N2=int(END*SR2); vtrack=np.zeros(N2)
for i in range(len(vo)):
    a,sr=sf.read(f"raw{i}.wav"); a=resample_poly(a,147,80); s=int(starts[i]*SR2); vtrack[s:s+len(a)]+=a[:N2-s]
vtrack/=np.max(np.abs(vtrack))/0.7
sf.write("vo_dry.wav",vtrack,SR2)
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","vo_dry.wav","-af","highpass=f=75,equalizer=f=160:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=4:release=90:makeup=2,aecho=0.85:0.5:22|41:0.10|0.06,alimiter=limit=0.9","vo.wav"],check=True)
env=np.zeros(int(END*30))
for i,v in enumerate(vo):
    for w in v["words"]: pass
import json as _j
for i,segs in enumerate(_j.load(open("segs_el.json"))):
    for a0,b0,_ in segs: env[int((0.25+a0)*30):int((0.25+b0)*30)]=0.2
json.dump({"S":S,"K":K,"caps":caps,"punch":PUNCH,"starts":starts,"END":END},open("timeline.json","w"),ensure_ascii=False)
np.save("voenv.npy",env)
print("END",END); print({k:round(x,2) for k,x in S.items()}); print(len(caps),"caps")
for c in caps[:6]: print(c)
