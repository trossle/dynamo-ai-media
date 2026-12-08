# align.py <mp3> <out words.txt> <script.txt>: script.txt = one scene line per row, spans separated by " / "
import sys, re, subprocess, numpy as np
mp3, out, scr = sys.argv[1:4]
raw = subprocess.run(["ffmpeg","-loglevel","error","-i",mp3,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
x = np.frombuffer(raw, np.float32); hop = 160
rms = np.sqrt(np.convolve(x**2, np.ones(400)/400, 'same')[::hop]); db = 20*np.log10(rms+1e-9)
voiced = db > -38
# spans: voiced runs merged across gaps < 0.28s
idx = np.where(voiced)[0]; spans=[]; s=idx[0]; p=idx[0]
for i in idx[1:]:
    if i-p > 28: spans.append((s,p)); s=i
    p=i
spans.append((s,p)); spans=[(a/100,b/100) for a,b in spans if (b-a)>8]
rows = [r.split(" / ") for r in open(scr).read().strip().split("\n")]
pieces = [pc for r in rows for pc in r]
print(len(spans), "spans", len(pieces), "pieces"); assert len(spans)==len(pieces), spans
def syl(w):
    w=re.sub(r"[^a-z]","",w.lower()) or "a"; n=len(re.findall(r"[aeiouy]+",w)); 
    if w.endswith("e") and n>1: n-=1
    return max(1,n)
k=0; L=[]
for r in rows:
    line=[]
    for pc in r:
        a,b = spans[k]; k+=1
        ws = pc.split(); wts=[syl(w)+0.6+(0.8 if re.search(r"[,.:?]$",w) else 0) for w in ws]
        tot=sum(wts); t=a
        for w,wt in zip(ws,wts):
            d=(b-a)*wt/tot; line.append(f"{w} {round(t,3)} {round(t+d*0.85,3)}"); t+=d
    L.append("|".join(line))
open(out,"w").write("\n".join(L)+"\n"); print(open(out).read())
