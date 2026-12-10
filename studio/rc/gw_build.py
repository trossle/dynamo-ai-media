import json, subprocess, numpy as np, soundfile as sf
SR = 44100; FPS = 30
V = '/home/claude/dynamo-ai-media/fetch/out/vo/'
def load(p, trim=0.0):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V + p, '-ac', '1', '-ar', str(SR), '/tmp/_g.wav'], check=True)
    a, _ = sf.read('/tmp/_g.wav', dtype='float32'); a = a[int(trim * SR):]
    f = int(0.012 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f); return a
T0 = 0.12  # VO offset (first word ~0.2 s)
vo = load('gw-vo.mp3')
TOTAL = round(T0 + len(vo) / SR + 1.6, 2); N = int(TOTAL * SR)
voice = np.zeros(N, np.float32)
def put(buf, a, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(a))
    if j > i: buf[i:j] += a[:j - i] * g
put(voice, vo, T0)
o = lambda x: round(T0 + x, 3)
def spread(text, t0, t1):
    toks = text.split(); L = sum(len(x) + 2 for x in toks); out = []; tt = t0
    for x in toks:
        d = (t1 - t0) * (len(x) + 2) / L; out.append(dict(w=x, t0=round(tt, 3), t1=round(tt + d, 3))); tt += d
    return out
caps = []
for txt, a, b in [("Business owners, listen!", 0.08, 1.72), ("Your business phone,", 1.92, 3.44), ("answered by AI...", 3.48, 4.96), ("and it's free!", 5.04, 6.16),
                  ("We're giving 5 businesses", 6.69, 8.88), ("1,000 minutes each,", 8.96, 10.24), ("plus free setup.", 10.32, 11.36), ("Entry is simple:", 11.95, 12.96),
                  ("follow Dynamo AI,", 13.0, 14.64), ("and tag 2 business owners", 14.68, 16.4), ("in the comments.", 16.42, 17.52), ("Share the reel to your story", 17.56, 19.04),
                  ("for a bonus entry!", 19.12, 20.32), ("Last date: 18 December.", 20.4, 22.32), ("So tag them now!", 22.36, 23.6)]:
    caps += [dict(**x, spk='V') for x in spread(txt, o(a), o(b))]
groups = []; g = []
for w in caps:
    if g and (len(g) >= 3 or g[-1]['w'][-1] in '.,?!:' or w['t0'] - g[-1]['t1'] > 0.5): groups.append(g); g = []
    g.append(w)
groups.append(g)
ev = dict(ring=0.0, ans=o(3.84), free=o(5.68), prize=o(6.5), five=o(7.6), k0=o(8.96), k1=o(9.6), setup=o(10.56), worth=o(10.95),
          enter=o(11.9), follow=o(13.0), following=o(14.12), tag=o(14.7), type=o(15.4), story=o(17.56), bonus=o(19.44), date=o(20.4), cta=o(22.36))
beats = [dict(t=0.0, kicker="giveaway · 12–18 Dec", head=["WIN AN AI", "RECEPTIONIST"], acc="AI"),
         dict(t=round(ev['prize'] - 0.1, 3), kicker="the prize", head=["5 WINNERS.", "FREE MINUTES."], acc="FREE"),
         dict(t=round(ev['enter'] - 0.1, 3), kicker="how to enter", head=["FOLLOW +", "TAG 2 OWNERS"], acc="TAG"),
         dict(t=round(ev['story'] - 0.1, 3), kicker="want an extra chance?", head=["SHARE FOR A", "BONUS ENTRY"], acc="BONUS"),
         dict(t=round(ev['date'] - 0.1, 3), kicker="closes 18 Dec, 11:59 PM IST", head=["TAG THEM", "NOW"], acc="NOW")]
# ---------- SFX ----------
rng = np.random.default_rng(12); sfx = np.zeros(N, np.float32)
def tone(f, d, g=0.3, a=0.004, r=0.05):
    tt = np.arange(int(d * SR)) / SR; e = np.ones(len(tt)); ai = max(1, int(a * SR)); ri = max(1, int(r * SR)); e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.linspace(1, 0, ri)
    return (np.sin(2 * np.pi * f * tt) * e * g).astype(np.float32)
def whoosh(d=0.42, g=0.15):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); a = 0.0
    for i in range(n):
        k = 0.02 + 0.5 * (i / n) ** 1.5; a += k * (x[i] - a); y[i] = a
    y -= np.convolve(y, np.ones(30) / 30, 'same'); return y * np.hanning(n).astype(np.float32) * g * 4
def mar(f, d): tt = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9) * 0.26 + np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 14) * 0.07).astype(np.float32)
# ringtone (marimba) until answered, ducked under voice
x = 0.05
while x < ev['ans'] - 0.2:
    for dt, f in [(0, 659), (0.15, 988), (0.3, 880), (0.45, 988)]:
        if x + dt < ev['ans'] - 0.1: put(sfx, mar(f, 0.3), x + dt, 0.5)
    x += 1.2
put(sfx, tone(523, 0.12, 0.22), ev['ans']); put(sfx, tone(784, 0.25, 0.22), ev['ans'] + 0.09)  # answer chime
put(sfx, tone(80, 0.45, 0.35, 0.002, 0.4), ev['free']); put(sfx, (rng.standard_normal(int(0.25 * SR)) * np.exp(-np.arange(int(0.25 * SR)) / SR * 18) * 0.12).astype(np.float32), ev['free'])
WH = whoosh()
for b in beats[1:]: put(sfx, WH, max(0, b['t'] - 0.12))
for i in range(5): put(sfx, tone(880 + i * 110, 0.06, 0.14), ev['five'] + i * 0.12)
for i in range(10): put(sfx, tone(2000, 0.02, 0.07, 0.001, 0.015), ev['k0'] + i * (ev['k1'] - ev['k0']) / 10)
put(sfx, tone(1318, 0.18, 0.16), ev['k1']); put(sfx, tone(1760, 0.22, 0.1), ev['k1'] + 0.05)
put(sfx, tone(1046, 0.08, 0.14), ev['setup']); put(sfx, tone(1568, 0.1, 0.1), ev['setup'] + 0.05)
for k in ['follow', 'tag', 'story']: put(sfx, tone(880, 0.06, 0.14), ev[k]); put(sfx, tone(1320, 0.05, 0.08), ev[k] + 0.03)
put(sfx, tone(1200, 0.04, 0.2, 0.001, 0.03), ev['following']); put(sfx, tone(1800, 0.05, 0.12, 0.001, 0.04), ev['following'] + 0.04)
for i in range(18): put(sfx, tone(2400, 0.02, 0.07, 0.001, 0.015), ev['type'] + i * 0.075)
put(sfx, tone(1567, 0.35, 0.18, 0.003, 0.3), ev['bonus']); put(sfx, tone(2093, 0.3, 0.1, 0.003, 0.28), ev['bonus'] + 0.06)
put(sfx, tone(98, 0.5, 0.3, 0.002, 0.4), ev['date']); put(sfx, tone(98, 0.5, 0.25, 0.002, 0.4), ev['cta'])
# ---------- music: upbeat pad + kick/hat from the answer onwards ----------
tt = np.arange(N) / SR; beat = 60 / 116
chords = [[261.6, 329.6, 392], [220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7]]
pad = np.zeros(N, np.float32)
for ci in range(int(TOTAL / (beat * 8)) + 1):
    s0 = ci * beat * 8; i0 = int(s0 * SR); i1 = min(N, int((s0 + beat * 8) * SR))
    if i0 >= N: break
    seg = tt[i0:i1] - s0; ch = chords[ci % 4]
    v = sum(np.sin(2 * np.pi * fq * seg) + 0.3 * np.sin(2 * np.pi * fq * 2.003 * seg) for fq in ch) / len(ch)
    e2 = np.minimum(1, np.minimum(seg / 0.4, (beat * 8 - seg) / 0.4)); pad[i0:i1] = v * e2 * 0.05
kick = np.zeros(N, np.float32); k = np.arange(int(0.25 * SR)) / SR
kk = (np.sin(2 * np.pi * (50 + 80 * np.exp(-k * 30)) * k) * np.exp(-k * 12) * 0.32).astype(np.float32)
hat = (rng.standard_normal(int(0.04 * SR)) * np.exp(-np.arange(int(0.04 * SR)) / SR * 90) * 0.045).astype(np.float32)
x = ev['ans']
while x < TOTAL - 0.4: put(kick, kk, x); put(kick, hat, x + beat / 2); x += beat
music = pad + kick
envs = np.convolve(np.abs(voice), np.ones(int(0.15 * SR)) / int(0.15 * SR), 'same')
music *= 1 - 0.55 * np.clip(envs / 0.05, 0, 1)
sfx *= 1 - 0.3 * np.clip(envs / 0.05, 0, 1)
mix = voice + sfx + music; mix /= max(1, np.max(np.abs(mix)) / 0.95)
sf.write('/home/claude/dai/rt/public/give.wav', mix, SR)
nf = int(TOTAL * FPS)
def fenv(a):
    o_ = [float(np.sqrt(np.mean(a[int(f / FPS * SR):int((f + 1) / FPS * SR)] ** 2))) for f in range(nf)]; m = max(o_) or 1; return [round(v / m, 3) for v in o_]
json.dump(dict(total=TOTAL, fps=FPS, frames=nf, beats=beats, ev=ev, groups=groups, envMix=fenv(voice + sfx * 0.5), envVo=fenv(voice)), open('/home/claude/dai/rt/src/give.json', 'w'), ensure_ascii=False)
print('TOTAL', TOTAL, json.dumps(ev))
