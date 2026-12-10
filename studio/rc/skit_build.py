import json, subprocess, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
SR = 44100; FPS = 30
V = '/home/claude/dynamo-ai-media/fetch/out/vo/'
def load(p, trim=0.0, end=None):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V + p, '-ac', '1', '-ar', str(SR), '/tmp/_s.wav'], check=True)
    a, _ = sf.read('/tmp/_s.wav', dtype='float32'); a = a[int(trim * SR):(int(end * SR) if end else None)]
    f = int(0.01 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f); return a
# (file, trim, speaker, english, side, (w0, w1) speech span in file, clock)
LINES = [
 ('sk-o1.mp3', 0.2, 'O', "Neha, we missed 3 enquiries again tonight!", (0.24, 3.28), "10:47 PM"),
 ('sk-t1.mp3', 0.2, 'T', "Sir, my shift ends at 7.", (0.24, 3.6), "10:48 PM"),
 ('sk-o2.mp3', 0.06, 'O', "But customers call at night!", (0.08, 2.64), "10:48 PM"),
 ('sk-t3.mp3', 0.13, 'T', "Sir, get an AI! It takes the night calls, I'll do the follow-ups in the morning.", (0.16, 5.6), "10:49 PM"),
]
t = 0.25; clips = []; msgs = []
for f, trim, spk, eng, (w0, w1), clock in LINES:
    a = load(f, trim); clips.append((a, t)); msgs.append(dict(spk=spk, text=eng, t0=round(t + w0 - trim, 3), t1=round(t + w1 - trim, 3), clock=clock, show=round(t - 0.05, 3)))
    t += len(a) / SR + 0.22
CALL = round(t + 0.25, 3); ANS = round(CALL + 1.1, 3)
ag = load('sk-ag.mp3', 0.14); clips.append((ag, ANS + 0.1)); AG = (ANS + 0.1 + 0.149 - 0.14, ANS + 0.1 + 4.96 - 0.14)
t = ANS + 0.1 + len(ag) / SR + 0.3
o4 = load('sk-o4.mp3', 0.28); clips.append((o4, t)); msgs.append(dict(spk='O', text="Perfect! Now Neha's happy, and so is the customer.", t0=round(t + 0.02, 3), t1=round(t + 3.84 - 0.28, 3), clock="11:53 PM", show=round(t - 0.05, 3)))
t += len(o4) / SR + 0.35
CTA = round(t, 3)
cta = load('r1209-cta-hi.mp3', 6.05); clips.append((cta, CTA))
TOTAL = round(CTA + len(cta) / SR + 1.0, 2); N = int(TOTAL * SR)
voice = np.zeros(N, np.float32)
def put(buf, a, tt, g=1.0):
    i = int(tt * SR); j = min(N, i + len(a))
    if j > i: buf[i:j] += a[:j - i] * g
def rms(a): a = a[np.abs(a) > 0.01]; return np.sqrt(np.mean(a ** 2)) if len(a) else 1
ref = rms(clips[0][0])
for a, at in clips: put(voice, a, at, ref / rms(a))
def spread(text, t0, t1):
    toks = text.split(); L = sum(len(x) + 2 for x in toks); out = []; tt = t0
    for x in toks:
        d = (t1 - t0) * (len(x) + 2) / L; out.append(dict(w=x, t0=round(tt, 3), t1=round(tt + d, 3))); tt += d
    return out
for m in msgs: m['words'] = spread(m['text'], m['t0'], m['t1'])
# kinetic captions only for the call (agent) and the CTA; chat bubbles carry the rest
capw = [dict(**x, spk='A') for x in spread("Hi! This is Sharma Electronics' AI assistant. How can I help?", AG[0], AG[1])]
capw += [dict(**x, spk='V') for x in spread("Comment TRIAL for 10 free minutes!", CTA + 0.08, CTA + 3.2)]
groups = []; g = []
for w in capw:
    if g and (len(g) >= 3 or g[-1]['w'][-1] in '.,?!' or g[-1]['spk'] != w['spk']): groups.append(g); g = []
    g.append(w)
groups.append(g)
ev = dict(call=CALL, ans=ANS, agEnd=round(AG[1], 3), cta=CTA, comment=round(CTA + 0.0, 3), dm=round(CTA + 2.6, 3))
beats = [dict(t=0.0, kicker="10:47 PM · owner vs telecaller", head=["WHO PICKS UP", "AT NIGHT?"], acc="NIGHT?"),
         dict(t=msgs[1]['show'], kicker="her shift ends at 7…", head=["FAIR", "POINT"], acc="FAIR"),
         dict(t=msgs[2]['show'], kicker="but customers call late…", head=["SO WHO", "ANSWERS?"], acc="ANSWERS?"),
         dict(t=msgs[3]['show'], kicker="her idea…", head=["LET AI TAKE", "THE NIGHT"], acc="AI"),
         dict(t=round(CALL - 0.1, 3), kicker="11:52 PM, a customer calls…", head=["ANSWERED BY", "DYNAMO AI"], acc="AI"),
         dict(t=msgs[4]['show'], kicker="nobody stays up all night", head=["EVERYONE", "WINS"], acc="WINS"),
         dict(t=round(CTA - 0.1, 3), kicker="10 free minutes…", head=["COMMENT", "“TRIAL”"], acc="TRIAL")]
# SFX
rng = np.random.default_rng(5); sfx = np.zeros(N, np.float32)
def tone(f, d, g=0.3, a=0.004, r=0.05):
    tt = np.arange(int(d * SR)) / SR; e = np.ones(len(tt)); ai = max(1, int(a * SR)); ri = max(1, int(r * SR)); e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.linspace(1, 0, ri)
    return (np.sin(2 * np.pi * f * tt) * e * g).astype(np.float32)
def pop_in(at):  # whatsapp-like incoming tick
    put(sfx, tone(1046, 0.06, 0.16), at); put(sfx, tone(1568, 0.08, 0.12), at + 0.05)
def pop_out(at): put(sfx, tone(880, 0.05, 0.12), at); put(sfx, tone(660, 0.07, 0.1), at + 0.04)
for m in msgs: (pop_in if m['spk'] == 'O' else pop_out)(m['show'])
def whoosh(d=0.4, g=0.15):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); a = 0.0
    for i in range(n):
        k = 0.02 + 0.5 * (i / n) ** 1.5; a += k * (x[i] - a); y[i] = a
    y -= np.convolve(y, np.ones(30) / 30, 'same'); return y * np.hanning(n).astype(np.float32) * g * 4
WH = whoosh()
for b in beats[1:]: put(sfx, WH, max(0, b['t'] - 0.12))
def mar(f, d): tt = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9) * 0.26 + np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 14) * 0.07).astype(np.float32)
for dt, f in [(0, 659), (0.15, 988), (0.3, 880), (0.45, 988), (0.6, 659), (0.9, 659)]:
    if CALL + dt < ANS - 0.05: put(sfx, mar(f, 0.35), CALL + dt, 0.8)
put(sfx, tone(523, 0.12, 0.22), ANS); put(sfx, tone(784, 0.2, 0.22), ANS + 0.09)
put(sfx, tone(98, 0.5, 0.3, 0.002, 0.4), CTA)
for i in range(5): put(sfx, tone(2400, 0.025, 0.1, 0.001, 0.02), ev['comment'] + 0.35 + i * 0.12)
put(sfx, tone(1567, 0.35, 0.2, 0.003, 0.3), ev['dm']); put(sfx, tone(2093, 0.3, 0.1, 0.003, 0.28), ev['dm'])
# music: soft late-night pad + gentle pulse, brighter after the AI idea
tt = np.arange(N) / SR; beat = 60 / 92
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
x = msgs[3]['show']
while x < TOTAL: put(kick, kk, x); x += beat
music = pad + kick
envs = np.convolve(np.abs(voice), np.ones(int(0.15 * SR)) / int(0.15 * SR), 'same')
music *= 1 - 0.55 * np.clip(envs / 0.05, 0, 1)
mix = voice + sfx + music; mix /= max(1, np.max(np.abs(mix)) / 0.95)
sf.write('/home/claude/dai/rt/public/skit.wav', mix, SR)
nf = int(TOTAL * FPS)
o = [float(np.sqrt(np.mean(voice[int(f / FPS * SR):int((f + 1) / FPS * SR)] ** 2))) for f in range(nf)]; m = max(o) or 1
data = dict(cfg=dict(biz='Sharma Electronics', contact='Sharma Sir', div='10:47 PM', clk1='10:49', clk2='11:52', old=[['O', "Is tomorrow's stock confirmed?", '6:58 PM'], ['T', 'Yes sir, all done. Leaving now 🙏', '7:02 PM']]), total=TOTAL, fps=FPS, frames=nf, beats=beats, ev=ev, msgs=msgs, groups=groups, envMix=[round(v / m, 3) for v in o])
json.dump(data, open('/home/claude/dai/rt/src/skit.json', 'w'), ensure_ascii=False)
print('TOTAL', TOTAL, json.dumps(ev)); print([(mm['spk'], mm['show'], mm['t1']) for mm in msgs])
