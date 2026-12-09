import json, subprocess, numpy as np, soundfile as sf
SR = 44100; FPS = 30
V = '/home/claude/dynamo-ai-media/fetch/out/vo/'
def load(p, trim=0.0):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V + p, '-ac', '1', '-ar', str(SR), '/tmp/_p.wav'], check=True)
    a, _ = sf.read('/tmp/_p.wav', dtype='float32'); a = a[int(trim * SR):]
    f = int(0.012 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f); return a
p1 = load('ht-1.mp3', 0.2); p2 = load('ht-2.mp3', 0.06); p3 = load('ht-3.mp3', 0.12)
T1 = 0.1; T2 = round(T1 + len(p1) / SR + 0.15, 3); T3 = round(T2 + len(p2) / SR + 0.15, 3)
TOTAL = round(T3 + len(p3) / SR + 1.4, 2); N = int(TOTAL * SR)
voice = np.zeros(N, np.float32)
def put(buf, a, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(a))
    if j > i: buf[i:j] += a[:j - i] * g
put(voice, p1, T1); put(voice, p2, T2); put(voice, p3, T3)
def spread(text, t0, t1):
    toks = text.split(); L = sum(len(x) + 2 for x in toks); out = []; tt = t0
    for x in toks:
        d = (t1 - t0) * (len(x) + 2) / L; out.append(dict(w=x, t0=round(tt, 3), t1=round(tt + d, 3))); tt += d
    return out
caps = []
def cap(text, base, trim, a, b): caps.extend(dict(**x, spk='V') for x in spread(text, base + a - trim, base + b - trim))
cap("9:47 PM...", T1, 0.2, 0.24, 3.0); cap("A call comes in at your shop.", T1, 0.2, 3.76, 5.92)
for txt, a, b in [("What would you do?", 0.08, 1.12), ("One: call back in the morning.", 1.68, 4.24), ("Two: let it go, they'll call again.", 4.32, 6.96), ("Or three: it gets answered right then.", 7.04, 9.92)]: cap(txt, T2, 0.06, a, b)
cap("Be honest, comment:", T3, 0.12, 0.16, 1.68); cap("1, 2 or 3?", T3, 0.12, 1.76, 3.92)
groups = []; g = []
for w in caps:
    if g and (len(g) >= 3 or g[-1]['w'][-1] in '.,?!:' or w['t0'] - g[-1]['t1'] > 0.5): groups.append(g); g = []
    g.append(w)
groups.append(g)
ev = dict(flip=round(T1 + 1.92 - 0.2, 3), ring=round(T1 + 3.76 - 0.2, 3), q=T2, o1=round(T2 + 1.68 - 0.06, 3), o2=round(T2 + 4.32 - 0.06, 3), o3=round(T2 + 7.28 - 0.06, 3), end=T3,
          b1=round(T3 + 1.76 - 0.12, 3), b2=round(T3 + 2.52 - 0.12, 3), b3=round(T3 + 3.28 - 0.12, 3))
beats = [dict(t=0.0, kicker="9:47 PM, the shutter is down…", head=["YOUR SHOP", "GETS A CALL"], acc="CALL"),
         dict(t=round(T2 - 0.1, 3), kicker="what do you do?", head=["PICK", "ONE"], acc="ONE"),
         dict(t=round(T3 - 0.1, 3), kicker="be honest…", head=["COMMENT", "YOUR ANSWER"], acc="ANSWER")]
rng = np.random.default_rng(11); sfx = np.zeros(N, np.float32)
def tone(f, d, g=0.3, a=0.004, r=0.05):
    tt = np.arange(int(d * SR)) / SR; e = np.ones(len(tt)); ai = max(1, int(a * SR)); ri = max(1, min(len(tt) - 1, int(r * SR))); ai = min(ai, len(tt) - ri); e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.linspace(1, 0, ri)
    return (np.sin(2 * np.pi * f * tt) * e * g).astype(np.float32)
def whoosh(d=0.4, g=0.15):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); a = 0.0
    for i in range(n):
        k = 0.02 + 0.5 * (i / n) ** 1.5; a += k * (x[i] - a); y[i] = a
    y -= np.convolve(y, np.ones(30) / 30, 'same'); return y * np.hanning(n).astype(np.float32) * g * 4
WH = whoosh()
# clock ticks before the flip
for i in range(6): put(sfx, tone(1800, 0.02, 0.06, 0.001, 0.015), 0.15 + i * 0.3)
put(sfx, tone(1200, 0.04, 0.14), ev['flip']); put(sfx, tone(600, 0.06, 0.12), ev['flip'] + 0.03)
def mar(f, d): tt = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9) * 0.26 + np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 14) * 0.07).astype(np.float32)
pat = [(0, 659), (0.15, 988), (0.3, 880), (0.45, 988), (0.6, 659), (0.9, 659), (1.05, 988), (1.2, 880), (1.35, 988), (1.5, 659)]
for k in range(2):
    for dt, f in pat:
        if ev['ring'] + k * 1.4 + dt < T2 - 0.05: put(sfx, mar(f, 0.35), ev['ring'] + k * 1.4 + dt, 0.6)
for b in beats[1:]: put(sfx, WH, max(0, b['t'] - 0.12))
for k in ['o1', 'o2', 'o3', 'b1', 'b2', 'b3']: put(sfx, tone(880, 0.06, 0.15), ev[k]); put(sfx, tone(1320, 0.05, 0.08), ev[k] + 0.03)
tt = np.arange(N) / SR; beat = 60 / 96
chords = [[196, 233.1, 293.7], [174.6, 220, 261.6], [155.6, 196, 233.1], [174.6, 220, 261.6]]
pad = np.zeros(N, np.float32)
for ci in range(int(TOTAL / (beat * 8)) + 1):
    s0 = ci * beat * 8; i0 = int(s0 * SR); i1 = min(N, int((s0 + beat * 8) * SR))
    if i0 >= N: break
    seg = tt[i0:i1] - s0; ch = chords[ci % 4]
    v = sum(np.sin(2 * np.pi * fq * seg) + 0.25 * np.sin(2 * np.pi * fq * 2.003 * seg) for fq in ch) / len(ch)
    e2 = np.minimum(1, np.minimum(seg / 0.6, (beat * 8 - seg) / 0.6)); pad[i0:i1] = v * e2 * 0.055
kick = np.zeros(N, np.float32); k = np.arange(int(0.25 * SR)) / SR
kk = (np.sin(2 * np.pi * (50 + 80 * np.exp(-k * 30)) * k) * np.exp(-k * 12) * 0.3).astype(np.float32)
x = T2
while x < TOTAL: put(kick, kk, x); x += beat
music = pad + kick
envs = np.convolve(np.abs(voice), np.ones(int(0.15 * SR)) / int(0.15 * SR), 'same'); music *= 1 - 0.55 * np.clip(envs / 0.05, 0, 1)
mix = voice + sfx + music; mix /= max(1, np.max(np.abs(mix)) / 0.95)
sf.write('/home/claude/dai/rt/public/poll.wav', mix, SR)
nf = int(TOTAL * FPS)
o = [float(np.sqrt(np.mean(voice[int(f / FPS * SR):int((f + 1) / FPS * SR)] ** 2))) for f in range(nf)]; m = max(o) or 1
json.dump(dict(total=TOTAL, fps=FPS, frames=nf, beats=beats, ev=ev, groups=groups, envMix=[round(v / m, 3) for v in o]), open('/home/claude/dai/rt/src/poll.json', 'w'), ensure_ascii=False)
print('TOTAL', TOTAL, json.dumps(ev))
