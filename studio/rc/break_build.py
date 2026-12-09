import json, subprocess, numpy as np, soundfile as sf
SR = 44100; FPS = 30
V = '/home/claude/dynamo-ai-media/fetch/out/vo/'
def load(p, trim=0.0, end=None, full=False):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p if full else V + p, '-ac', '1', '-ar', str(SR), '/tmp/_b.wav'], check=True)
    a, _ = sf.read('/tmp/_b.wav', dtype='float32'); a = a[int(trim * SR):(int(end * SR) if end else None)]
    f = int(0.012 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f); return a
b1 = load('br-1.mp3', 0.06); b2 = load('br-2.mp3', 0.12); b3 = load('br-3.mp3', 0.06)
tx = json.load(open('/home/claude/dynamo-ai-media/studio/reel-template/tx/hindi-2.json')); ws = [w for w in tx['words'] if w['type'] == 'word']
cs, ce = ws[0]['start'] - 0.12, ws[8]['end'] + 0.12
call = load('/home/claude/dynamo-ai-media/studio/raw/hindi-2-neha-real-estate.mp3', cs, ce, full=True)
T1 = 0.1; T_CALL = round(T1 + len(b1) / SR + 0.15, 3); T2 = round(T_CALL + len(call) / SR + 0.2, 3); T3 = round(T2 + len(b2) / SR + 0.2, 3)
TOTAL = round(T3 + len(b3) / SR + 1.3, 2); N = int(TOTAL * SR)
voice = np.zeros(N, np.float32); callbuf = np.zeros(N, np.float32)
def put(buf, a, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(a))
    if j > i: buf[i:j] += a[:j - i] * g
def rms(a): a = a[np.abs(a) > 0.01]; return np.sqrt(np.mean(a ** 2)) if len(a) else 1
put(voice, b1, T1); put(voice, b2, T2); put(voice, b3, T3)
put(callbuf, call, T_CALL, rms(b1) / rms(call) * 0.95)
def spread(text, t0, t1):
    toks = text.split(); L = sum(len(x) + 2 for x in toks); out = []; tt = t0
    for x in toks:
        d = (t1 - t0) * (len(x) + 2) / L; out.append(dict(w=x, t0=round(tt, 3), t1=round(tt + d, 3))); tt += d
    return out
caps = []
def cap(text, base, trim, w0, w1, spk='V'): caps.extend(dict(**x, spk=spk) for x in spread(text, base + w0 - trim, base + w1 - trim))
cap("Break our AI.", T1, 0.06, 0.08, 2.16); cap("First, listen to a real call...", T1, 0.06, 2.55, 4.24)
cap("Hi, I'm Neha from Dynamo AI.", T_CALL, cs, ws[0]['start'], ws[8]['end'], 'A')
for txt, a, b in [("Now it's your turn.", 0.137, 1.52), ("Be the toughest customer...", 1.6, 3.6), ("Haggle,", 3.68, 4.48), ("get angry,", 4.52, 5.12), ("or switch language mid-call.", 5.16, 6.8),
                  ("We'll try the best comment on a real call,", 6.88, 9.68), ("and post the result right here!", 9.72, 11.6)]: cap(txt, T2, 0.12, a, b)
cap("So comment below...", T3, 0.06, 0.08, 1.36); cap("Your call could be in the next reel!", T3, 0.06, 1.44, 3.52)
groups = []; g = []
for w in caps:
    if g and (len(g) >= 3 or g[-1]['w'][-1] in '.,?!' or g[-1]['spk'] != w['spk'] or w['t0'] - g[-1]['t1'] > 0.5): groups.append(g); g = []
    g.append(w)
groups.append(g)
r2 = lambda x: round(T2 + x - 0.12, 3)
ev = dict(crack=round(T1 + 1.16 - 0.06, 3), call=T_CALL, callEnd=round(T_CALL + len(call) / SR, 3), turn=T2, c1=r2(2.6), c2=r2(3.68), c3=r2(4.9),
          how=r2(6.88), s1=r2(7.52), s2=r2(8.56), s3=r2(10.08), end=T3, type=round(T3 + 0.4, 3))
beats = [dict(t=0.0, kicker="we dare you…", head=["BREAK", "OUR AI"], acc="BREAK"),
         dict(t=round(T_CALL - 0.1, 3), kicker="first, a real call…", head=["MEET", "NEHA"], acc="NEHA"),
         dict(t=round(T2 - 0.1, 3), kicker="now it's your turn…", head=["BE THE TOUGHEST", "CUSTOMER"], acc="TOUGHEST"),
         dict(t=round(ev['how'] - 0.1, 3), kicker="how it works", head=["WE CALL.", "YOU WATCH."], acc="CALL."),
         dict(t=round(T3 - 0.1, 3), kicker="comment below…", head=["YOUR CALL,", "NEXT REEL"], acc="NEXT")]
rng = np.random.default_rng(9); sfx = np.zeros(N, np.float32)
def tone(f, d, g=0.3, a=0.004, r=0.05):
    tt = np.arange(int(d * SR)) / SR; e = np.ones(len(tt)); ai = max(1, int(a * SR)); ri = max(1, int(r * SR)); e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.linspace(1, 0, ri)
    return (np.sin(2 * np.pi * f * tt) * e * g).astype(np.float32)
def noise(d, g, decay): n = int(d * SR); return (rng.standard_normal(n) * np.exp(-np.arange(n) / SR * decay) * g).astype(np.float32)
def whoosh(d=0.4, g=0.15):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); a = 0.0
    for i in range(n):
        k = 0.02 + 0.5 * (i / n) ** 1.5; a += k * (x[i] - a); y[i] = a
    y -= np.convolve(y, np.ones(30) / 30, 'same'); return y * np.hanning(n).astype(np.float32) * g * 4
WH = whoosh()
# glass crack hit + sub boom
put(sfx, noise(0.5, 0.35, 14), ev['crack']); put(sfx, tone(60, 0.5, 0.4, 0.002, 0.45), ev['crack']); put(sfx, noise(0.08, 0.3, 60), ev['crack'] + 0.12)
for b in beats[1:]: put(sfx, WH, max(0, b['t'] - 0.12))
for k in ['c1', 'c2', 'c3', 's1', 's2', 's3']: put(sfx, tone(880, 0.06, 0.15), ev[k]); put(sfx, tone(1320, 0.05, 0.08), ev[k] + 0.03)
for i in range(22): put(sfx, tone(2400, 0.02, 0.07, 0.001, 0.015), ev['type'] + 0.2 + i * 0.075)
put(sfx, tone(98, 0.5, 0.3, 0.002, 0.4), T3)
tt = np.arange(N) / SR; beat = 60 / 112
chords = [[220, 261.6, 329.6], [196, 246.9, 293.7], [174.6, 220, 261.6], [196, 246.9, 293.7]]
pad = np.zeros(N, np.float32)
for ci in range(int(TOTAL / (beat * 8)) + 1):
    s0 = ci * beat * 8; i0 = int(s0 * SR); i1 = min(N, int((s0 + beat * 8) * SR))
    if i0 >= N: break
    seg = tt[i0:i1] - s0; ch = chords[ci % 4]
    v = sum(np.sin(2 * np.pi * fq * seg) + 0.3 * np.sin(2 * np.pi * fq * 2.003 * seg) for fq in ch) / len(ch)
    e2 = np.minimum(1, np.minimum(seg / 0.5, (beat * 8 - seg) / 0.5)); pad[i0:i1] = v * e2 * 0.055
kick = np.zeros(N, np.float32); k = np.arange(int(0.25 * SR)) / SR
kk = (np.sin(2 * np.pi * (50 + 80 * np.exp(-k * 30)) * k) * np.exp(-k * 12) * 0.32).astype(np.float32)
hat = (rng.standard_normal(int(0.04 * SR)) * np.exp(-np.arange(int(0.04 * SR)) / SR * 90) * 0.04).astype(np.float32)
x = ev['crack']
while x < TOTAL: put(kick, kk, x); put(kick, hat, x + beat / 2); x += beat
music = pad + kick
envs = np.convolve(np.abs(voice + callbuf), np.ones(int(0.15 * SR)) / int(0.15 * SR), 'same')
music *= 1 - 0.55 * np.clip(envs / 0.05, 0, 1)
music[int(T_CALL * SR):int(ev['callEnd'] * SR)] *= 0.4
mix = voice + callbuf + sfx + music; mix /= max(1, np.max(np.abs(mix)) / 0.95)
sf.write('/home/claude/dai/rt/public/break.wav', mix, SR)
nf = int(TOTAL * FPS)
def fenv(a):
    o = [float(np.sqrt(np.mean(a[int(f / FPS * SR):int((f + 1) / FPS * SR)] ** 2))) for f in range(nf)]; m = max(o) or 1; return [round(v / m, 3) for v in o]
json.dump(dict(total=TOTAL, fps=FPS, frames=nf, beats=beats, ev=ev, groups=groups, envMix=fenv(voice + callbuf + sfx * 0.5), envCall=fenv(callbuf)), open('/home/claude/dai/rt/src/break.json', 'w'), ensure_ascii=False)
print('TOTAL', TOTAL, json.dumps(ev))
