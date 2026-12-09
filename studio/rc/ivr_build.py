import json, subprocess, numpy as np, soundfile as sf
SR = 44100; FPS = 30
V = '/home/claude/dynamo-ai-media/fetch/out/vo/'
def load(p, trim=0.0, end=None):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V + p, '-ac', '1', '-ar', str(SR), '/tmp/_i.wav'], check=True)
    a, _ = sf.read('/tmp/_i.wav', dtype='float32'); a = a[int(trim * SR):(int(end * SR) if end else None)]
    f = int(0.01 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f); return a
# clips: (file, trim, end, start_time, spk, [(english, w0, w1)], words)
W = {
 'hook': [0.16, 0.32, 0.36, 0.48, 0.56, 1.24, 2.0, 2.16, 2.24, 2.48, 2.56, 3.28],
}
T = {}
clips = []
def add(name, f, trim, end, at, spk, caps):
    a = load(f, trim, end); clips.append((name, a, at, spk, caps, trim)); T[name] = (at, at + len(a) / SR); return at + len(a) / SR
e = add('hook', 'ivr-hook.mp3', 0.0, None, 0.10, 'V', [("Same question.", 0.16, 1.24), ("Two phone calls.", 2.0, 3.28)])
e = add('menu', 'ivr-menu.mp3', 0.05, None, 3.50, 'I', [("Namaskar.", 0.08, 0.92), ("For Hindi, press 1.", 1.12, 3.2), ("For English, press 2.", 3.44, 5.52)])
R_DIAL = round(e + 0.0, 3); R_ANS = round(R_DIAL + 0.75, 3)
e = add('ag1', 'ivr-ag1.mp3', 0.14, 4.25, R_ANS + 0.1, 'A', [("Hi! This is CoolCare AC's AI assistant.", 0.149, 4.2)])
e = add('cust', 'ivr-cust.mp3', 0.14, None, e + 0.12, 'C', [("Can you service my AC tomorrow morning?", 0.16, 3.2)])
e = add('ag2', 'ivr-ag2.mp3', 0.2, None, e + 0.12, 'A', [("Sure! I've booked you for 11 AM tomorrow.", 0.24, 4.08), ("The details are on WhatsApp.", 4.16, 6.08)])
R_END = round(e + 0.05, 3)
e = add('hold', 'ivr-hold.mp3', 0.14, None, e + 0.2, 'I', [("Your call is important to us.", 0.16, 2.88), ("Please stay on the line.", 2.92, 4.8)])
L_BACK = T['hold'][0]
e = add('cta', 'ivr-cta.mp3', 0.06, None, e + 0.15, 'V', [("Which one would your customers pick?", 0.08, 2.08), ("Comment TRIAL", 2.16, 3.68), ("for 10 free minutes!", 3.76, 5.76)])
TOTAL = round(e + 0.9, 2); N = int(TOTAL * SR)
voice = np.zeros(N, np.float32)
def put(buf, a, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(a))
    if j > i: buf[i:j] += a[:j - i] * g
def rms(a): a = a[np.abs(a) > 0.01]; return np.sqrt(np.mean(a ** 2)) if len(a) else 1
ref = rms(clips[0][1])
for name, a, at, spk, caps, trim in clips:
    g = ref / rms(a)
    if spk == 'I':  # phone-menu voice: band-limit like a phone line
        from scipy.signal import butter, lfilter
        b, aa = butter(4, [300 / (SR / 2), 3400 / (SR / 2)], 'band'); a = lfilter(b, aa, a).astype(np.float32); g = ref / rms(a) * 0.95
    put(voice, a, at, g)
# captions
def spread(text, t0, t1):
    toks = text.split(); L = sum(len(x) + 2 for x in toks); out = []; tt = t0
    for x in toks:
        d = (t1 - t0) * (len(x) + 2) / L; out.append(dict(w=x, t0=round(tt, 3), t1=round(tt + d, 3))); tt += d
    return out
allw = []
for name, a, at, spk, caps, trim in clips:
    for txt, w0, w1 in caps: allw += [dict(**x, spk=spk) for x in spread(txt, at + w0 - trim, at + w1 - trim)]
groups = []; g = []
for w in allw:
    if g and (len(g) >= 3 or g[-1]['w'][-1] in '.,?!' or g[-1]['spk'] != w['spk'] or w['t0'] - g[-1]['t1'] > 0.5):
        groups.append(g); g = []
    g.append(w)
groups.append(g)
ev = dict(lAns=T['menu'][0] - 0.1, press1=round(T['menu'][0] - 0.05 + 3.0, 3), hold=round(T['menu'][1] + 0.1, 3), rDial=R_DIAL, rAns=R_ANS,
          wa=round(T['ag2'][0] + 4.4, 3), rEnd=R_END, lBack=round(L_BACK, 3), cta=round(T['cta'][0], 3), comment=round(T['cta'][0] + 2.16 - 0.06, 3),
          dm=round(T['cta'][0] + 4.6, 3), booked=round(T['ag2'][0] + 2.9, 3))
beats = [dict(t=0.0, kicker="same question, two phone calls…", head=["PRESS 1", "OR JUST TALK?"], acc="TALK?"),
         dict(t=round(T['menu'][0] - 0.1, 3), kicker="business A picks up…", head=["PRESS 1", "FOR HINDI…"], acc="1"),
         dict(t=round(R_DIAL, 3), kicker="business B picks up…", head=["ANSWERED", "ON RING 1"], acc="1"),
         dict(t=round(T['ag2'][0] - 0.1, 3), kicker="one question later…", head=["BOOKED IN", "ONE CALL"], acc="BOOKED"),
         dict(t=round(L_BACK - 0.1, 3), kicker="meanwhile, business A…", head=["STILL", "ON HOLD"], acc="HOLD"),
         dict(t=round(T['cta'][0] - 0.1, 3), kicker="which one would your customers pick?", head=["COMMENT", "“TRIAL”"], acc="TRIAL")]
# --- SFX
rng = np.random.default_rng(3); sfx = np.zeros(N, np.float32); hold = np.zeros(N, np.float32)
def tone(f, d, g=0.3, a=0.005, r=0.05):
    tt = np.arange(int(d * SR)) / SR; e = np.ones(len(tt)); ai = int(a * SR); ri = int(r * SR); e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.linspace(1, 0, ri)
    return (np.sin(2 * np.pi * f * tt) * e * g).astype(np.float32)
def ringback(t0, t1, g=0.09):  # Indian ringback: 400 Hz modulated by 25 Hz, 0.4 on 0.2 off 0.4 on 2.0 off
    t = t0
    while t < t1:
        for on, off in [(0.4, 0.2), (0.4, 2.0)]:
            if t >= t1: break
            d = min(on, t1 - t); tt = np.arange(int(d * SR)) / SR
            x = (np.sin(2 * np.pi * 400 * tt) * (0.6 + 0.4 * np.sin(2 * np.pi * 25 * tt)) * g).astype(np.float32)
            put(sfx, x * np.hanning(len(x)) ** 0.1, t); t += on + off
def dtmf(t, f1=697, f2=1209): put(sfx, tone(f1, 0.15, 0.12) + tone(f2, 0.15, 0.12), t)
def whoosh(d=0.4, g=0.16):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); a = 0.0
    for i in range(n):
        k = 0.02 + 0.5 * (i / n) ** 1.5; a += k * (x[i] - a); y[i] = a
    y -= np.convolve(y, np.ones(30) / 30, 'same'); return y * np.hanning(n).astype(np.float32) * g * 4
WH = whoosh()
def click(t): put(sfx, tone(1200, 0.03, 0.12, 0.001, 0.02), t); put(sfx, tone(600, 0.04, 0.1, 0.001, 0.03), t)
def ding(t): put(sfx, tone(1567, 0.35, 0.2, 0.003, 0.3), t); put(sfx, tone(2093, 0.3, 0.1, 0.003, 0.28), t)
ringback(0.25, ev['lAns'] - 0.05)
click(ev['lAns']); dtmf(ev['press1'])
ringback(ev['rDial'] + 0.05, ev['rAns'] - 0.05, 0.1); click(ev['rAns']); put(sfx, tone(523, 0.1, 0.2), ev['rAns'] + 0.02); put(sfx, tone(784, 0.18, 0.2), ev['rAns'] + 0.11)
ding(ev['wa']); click(ev['rEnd'])
for b in beats[1:]: put(sfx, WH, max(0, b['t'] - 0.12))
put(sfx, tone(98, 0.6, 0.3, 0.002, 0.5), ev['cta'])
for i in range(5): put(sfx, tone(2400, 0.025, 0.1, 0.001, 0.02), ev['comment'] + 0.35 + i * 0.12)
ding(ev['dm'])
# hold music: tinny melody loop, band-limited, on the left line from hold to the end of the hold message
mel = [523, 659, 784, 659, 587, 698, 880, 698, 523, 659, 784, 1047, 988, 784, 659, 587]
t = ev['hold']
from scipy.signal import butter, lfilter
while t < T['hold'][1]:
    for f in mel:
        if t >= T['hold'][1]: break
        put(hold, tone(f, 0.28, 0.07, 0.01, 0.12) + tone(f / 2, 0.28, 0.04, 0.01, 0.12), t); t += 0.3
b, aa = butter(4, [400 / (SR / 2), 3000 / (SR / 2)], 'band'); hold = lfilter(b, aa, hold).astype(np.float32)
# during the right-hand call the held line is "in the background": quieter
hm = np.ones(N, np.float32); hm[int(ev['rDial'] * SR):int(T['hold'][0] * SR)] = 0.22
hold *= hm
# music bed
tt = np.arange(N) / SR; beat = 60 / 100
chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7], [164.8, 207.7, 246.9]]
pad = np.zeros(N, np.float32)
for ci in range(int(TOTAL / (beat * 8)) + 1):
    s0 = ci * beat * 8; i0 = int(s0 * SR); i1 = min(N, int((s0 + beat * 8) * SR))
    if i0 >= N: break
    seg = tt[i0:i1] - s0; ch = chords[ci % 4]
    v = sum(np.sin(2 * np.pi * fq * seg) + 0.3 * np.sin(2 * np.pi * fq * 2.003 * seg) for fq in ch) / len(ch)
    e2 = np.minimum(1, np.minimum(seg / 0.6, (beat * 8 - seg) / 0.6)); pad[i0:i1] = v * e2 * 0.05
kick = np.zeros(N, np.float32); k = np.arange(int(0.25 * SR)) / SR
kk = (np.sin(2 * np.pi * (50 + 80 * np.exp(-k * 30)) * k) * np.exp(-k * 12) * 0.3).astype(np.float32)
x = 0.0
while x < TOTAL: put(kick, kk, x); x += beat
music = pad + kick
# music only on the right-hand (Dynamo) part and the CTA; silence-ish under the IVR for contrast
mm = np.full(N, 0.25, np.float32); mm[int(ev['rAns'] * SR):int(T['hold'][0] * SR)] = 1.0; mm[int(T['cta'][0] * SR):] = 1.0
from scipy.ndimage import uniform_filter1d
mm = uniform_filter1d(mm, int(0.3 * SR))
sp = np.abs(voice); envs = np.convolve(sp, np.ones(int(0.15 * SR)) / int(0.15 * SR), 'same')
music *= mm * (1 - 0.55 * np.clip(envs / 0.05, 0, 1))
mix = voice + sfx + hold + music
mix /= max(1, np.max(np.abs(mix)) / 0.95)
sf.write('/home/claude/dai/rt/public/ivr.wav', mix, SR)
nf = int(TOTAL * FPS)
def fenv(a):
    o = [float(np.sqrt(np.mean(a[int(f / FPS * SR):int((f + 1) / FPS * SR)] ** 2))) for f in range(nf)]; m = max(o) or 1; return [round(v / m, 3) for v in o]
data = dict(total=TOTAL, fps=FPS, frames=nf, beats=beats, ev=ev, groups=groups, envMix=fenv(voice + sfx * 0.5))
json.dump(data, open('/home/claude/dai/rt/src/ivr.json', 'w'), ensure_ascii=False)
print('TOTAL', TOTAL); print(json.dumps(ev)); print({k: (round(a, 2), round(b, 2)) for k, (a, b) in T.items()})
