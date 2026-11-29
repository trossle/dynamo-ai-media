# Build vo.json + raw*.wav (silent, correct length) from ElevenLabs segment timings, so tl.py runs unchanged.
import json, sys, numpy as np, soundfile as sf
D = sys.argv[1]; SEGS = json.load(open(sys.argv[2]))   # [[ [start,end,"display text"], ...] per line]
out = []; SR = 24000
for i, segs in enumerate(SEGS):
    l0 = segs[0][0]; dur = round(segs[-1][1] - l0, 3); words = []
    for a, b, txt in segs:
        toks = txt.split(" "); tot = sum(len(t.split("|")[-1]) + 1.5 for t in toks); t = a - l0
        for tk in toks:
            d = tk.split("|")[0]; s = tk.split("|")[-1]
            words.append({"d": d, "t": round(t, 3)}); t += (b - a) * (len(s) + 1.5) / tot
    out.append({"i": i, "dur": dur, "words": words, "abs": l0})
    sf.write(f"{D}/raw{i}.wav", np.zeros(int(dur * SR)), SR)
json.dump(out, open(f"{D}/vo.json", "w"), ensure_ascii=False, indent=1); print([o["abs"] for o in out])
