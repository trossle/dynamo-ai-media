# Generic real-call reel builder (based on studio/reel-template/timeline.py)
# usage: python3 build.py <config.py>   -> writes rt/public/mix.wav + rt/src/data.json
import json, subprocess, sys, os, runpy, numpy as np, soundfile as sf
SR = 44100; FPS = 30
C = runpy.run_path(sys.argv[1])['CFG']
VOW = json.load(open('/home/claude/dai/vo_words.json'))

def load(p):
    tmp = '/tmp/_l.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-ac', '1', '-ar', str(SR), tmp], check=True)
    a, _ = sf.read(tmp, dtype='float32'); return a

hook = load(C['hook_mp3']); cta = load(C['cta_mp3']); call = load(C['call_mp3'])
t = json.load(open(C['tx'])); ws = [w for w in t['words'] if w['type'] == 'word']

# ---- cut the call into kept pieces: list of (first_idx, last_idx, speaker, english)
pieces = []; tpos = 0.0; GAP = C.get('gap', 0.15); PAD = 0.14
lines = []  # (spk, english, t0, t1) in call-local time
for k, pc in enumerate(C['pieces']):
    i0, i1, spk, eng = pc[:4]; pre = pc[4] if len(pc) > 4 else PAD; post = pc[5] if len(pc) > 5 else PAD
    s = max(0, ws[i0]['start'] - pre); e = ws[i1]['end'] + post
    if pieces: tpos += GAP
    seg = call[int(s * SR):int(e * SR)].copy()
    f = int(0.012 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    pieces.append((tpos, seg))
    off = tpos - s
    # english may be split into sub-sentences with "|" mapped to word idx boundaries given in C['splits']
    subs = eng.split('|')
    if len(subs) == 1:
        lines.append((spk, eng, ws[i0]['start'] + off, ws[i1]['end'] + off))
    else:
        bnds = [i0] + C['splits'][k] + [i1 + 1]
        for j, sub in enumerate(subs):
            a, b = bnds[j], bnds[j + 1] - 1
            lines.append((spk, sub.strip(), ws[a]['start'] + off, ws[b]['end'] + off))
    tpos += len(seg) / SR
CALL_LEN = tpos

H0 = 0.12
hw = VOW[C['hook_words']]; cw = VOW[C['cta_words']]
C0 = round(H0 + hw[-1][2] + 0.05, 3)  # call starts right after the hook
X0 = round(C0 + CALL_LEN + 0.35, 3)
CTA_LEN = len(cta) / SR
TAIL = C.get('tail', 1.25)
TOTAL = round(X0 + CTA_LEN + TAIL, 2)
N = int(TOTAL * SR)
voice = np.zeros(N, np.float32); callbuf = np.zeros(N, np.float32)
def put(buf, a, tt, g=1.0):
    i = int(tt * SR); j = min(N, i + len(a))
    if j > i: buf[i:j] += a[:j - i] * g
put(voice, hook, H0)
for tp, seg in pieces: put(callbuf, seg, C0 + tp)
put(voice, cta, X0)
def rms(a): a = a[np.abs(a) > 0.01]; return np.sqrt(np.mean(a ** 2)) if len(a) else 1
callbuf *= (rms(voice) / rms(callbuf)) * C.get('call_gain', 0.95)

# ---- captions (English, word by word)
def spread(text, t0, t1):
    toks = text.split(); L = sum(len(x) + 2 for x in toks); out = []; tt = t0
    for x in toks:
        d = (t1 - t0) * (len(x) + 2) / L; out.append(dict(w=x, t0=round(tt, 3), t1=round(tt + d, 3))); tt += d
    return out
def vo_caps(words, base, eng):
    # eng: list of (english text, first VO word idx, last VO word idx)
    out = []
    for txt, a, b in eng: out += spread(txt, base + words[a][1], base + words[b][2])
    return out
allw = [dict(**x, spk='V') for x in vo_caps(hw, H0, C['hook_en'])]
for spk, eng, a, b in lines: allw += [dict(**x, spk=spk) for x in spread(eng, C0 + a, C0 + b)]
allw += [dict(**x, spk='V') for x in vo_caps(cw, X0, C['cta_en'])]
groups = []; g = []
for w in allw:
    if g and (len(g) >= 3 or g[-1]['w'][-1] in '.,?!' or g[-1]['spk'] != w['spk'] or w['t0'] - g[-1]['t1'] > 0.5):
        groups.append(g); g = []
    g.append(w)
groups.append(g)
sents = [dict(spk=s, text=e, t0=round(C0 + a, 3), t1=round(C0 + b, 3)) for s, e, a, b in lines]
def lt(i): return sents[i]['t0']
def le(i): return sents[i]['t1']
cw_t = lambda i: round(X0 + cw[i][1], 3)
ev = dict(answer=round(H0 + hw[C['answer_idx']][1], 3), reveal=round(H0 + hw[C['reveal_idx']][1], 3), callStart=C0, callEnd=round(C0 + CALL_LEN, 3), cta=X0,
          logo=cw_t(0), chips=cw_t(C['cta_idx']['chips']), comment=cw_t(C['cta_idx']['comment']),
          dm=cw_t(C['cta_idx']['dm']), follow=round(X0 + CTA_LEN + 0.1, 3))
rows = [dict(label=r[0], value=r[1], at=round(le(r[2]) + 0.15, 3)) for r in C['rows']]
ev['wa'] = round(le(C['wa_line']) - 0.6, 3)
beats = [dict(t=0.0, **C['beats'][0])]
for b in C['beats'][1:-3]:
    beats.append(dict(t=round(C0 if b['at'] == 'call' else lt(b['at']) - 0.1, 3), kicker=b['kicker'], head=b['head'], acc=b['acc']))
beats.append(dict(t=round(ev['logo'] - 0.1, 3), **C['beats'][-3]))
beats.append(dict(t=round(ev['comment'] - 0.1, 3), **C['beats'][-2]))
beats.append(dict(t=round(ev['follow'], 3), **C['beats'][-1]))

# ---- SFX + music
rng = np.random.default_rng(7); sfx = np.zeros(N, np.float32)
def env(n, a=0.005, r=0.2):
    e = np.ones(n); ai = max(1, int(a * SR)); ri = max(1, int(r * SR)); e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.linspace(1, 0, ri); return e
def tone(f, d, g=0.3, a=0.005, r=0.1):
    tt = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * tt) * env(len(tt), a, r) * g).astype(np.float32)
def whoosh(d=0.45, g=0.18):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); a = 0.0
    for i in range(n):
        k = 0.02 + 0.5 * (i / n) ** 1.5; a += k * (x[i] - a); y[i] = a
    y -= np.convolve(y, np.ones(30) / 30, 'same'); return y * np.hanning(n).astype(np.float32) * g * 4
W = whoosh()
def mixs(*xs):
    n = max(len(x) for x in xs); o = np.zeros(n, np.float32)
    for x in xs: o[:len(x)] += x
    return o
def pop(g=0.25): return mixs(tone(880, 0.07, g, 0.002, 0.05), tone(1320, 0.05, g * 0.5, 0.002, 0.04))
def ding(): return mixs(tone(1567, 0.35, 0.22, 0.003, 0.3), tone(2093, 0.3, 0.12, 0.003, 0.28))
def tick(): return tone(2400, 0.025, 0.12, 0.001, 0.02)
def mar(f, d): tt = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9) * 0.28 + np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 14) * 0.08).astype(np.float32)
pat = [(0, 659), (0.15, 988), (0.3, 880), (0.45, 988), (0.6, 659), (0.9, 659), (1.05, 988), (1.2, 880), (1.35, 988), (1.5, 659)]
for k in range(3):
    for dt, f in pat:
        tt = 0.05 + k * 1.4 + dt
        if tt < ev['answer'] - 0.05: put(sfx, mar(f, 0.35), tt, 0.75)
put(sfx, tone(523, 0.12, 0.25), ev['answer']); put(sfx, tone(784, 0.2, 0.25), ev['answer'] + 0.09)
put(sfx, W, ev['answer'] - 0.1, 0.8)
for b in beats[1:]: put(sfx, W, max(0, b['t'] - 0.15))
for s in sents: put(sfx, pop(0.1), s['t0'])
for r in rows: put(sfx, pop(0.2), r['at'])
put(sfx, ding(), ev['wa'] + 0.15)
n = int(1.2 * SR); tt = np.arange(n) / SR; f = 200 + 800 * (tt / 1.2) ** 2
put(sfx, (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.05 * (tt / 1.2)).astype(np.float32), ev['logo'] - 1.2)
put(sfx, tone(98, 0.6, 0.35, 0.002, 0.5), ev['logo'])
for i, ch in enumerate("TRIAL"): put(sfx, tick(), ev['comment'] + 0.35 + i * 0.12)
put(sfx, pop(0.2), ev['comment'] + 1.1); put(sfx, ding() * 0.8, ev['dm']); put(sfx, pop(0.22), ev['follow'] + 0.8)
tt = np.arange(N) / SR; bpm = 100; beat = 60 / bpm
chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7], [164.8, 207.7, 246.9]]
pad = np.zeros(N, np.float32)
for ci in range(int(TOTAL / (beat * 8)) + 1):
    s0 = ci * beat * 8; i0 = int(s0 * SR); i1 = min(N, int((s0 + beat * 8) * SR))
    if i0 >= N: break
    seg = tt[i0:i1] - s0; ch = chords[ci % 4]
    v = sum(np.sin(2 * np.pi * fq * seg) + 0.3 * np.sin(2 * np.pi * fq * 2.003 * seg) for fq in ch) / len(ch)
    e = np.minimum(1, np.minimum(seg / 0.6, (beat * 8 - seg) / 0.6)); pad[i0:i1] = v * e * 0.06
kick = np.zeros(N, np.float32)
k = np.arange(int(0.25 * SR)) / SR; kk = (np.sin(2 * np.pi * (50 + 80 * np.exp(-k * 30)) * k) * np.exp(-k * 12) * 0.35).astype(np.float32)
hat = (rng.standard_normal(int(0.04 * SR)) * np.exp(-np.arange(int(0.04 * SR)) / SR * 90) * 0.04).astype(np.float32)
x = 0.0
while x < TOTAL:
    put(kick, kk, x); put(kick, hat, x + beat / 2); x += beat
music = pad + kick
sp = np.abs(voice + callbuf); win = int(0.15 * SR)
envs = np.convolve(sp, np.ones(win) / win, 'same'); duck = 1 - 0.55 * np.clip(envs / 0.05, 0, 1)
music *= duck; music[:int(ev['answer'] * SR)] *= 0.35
mix = voice + callbuf + sfx + music
mix /= max(1, np.max(np.abs(mix)) / 0.95)
OUT = C['out']; os.makedirs(OUT + '/public', exist_ok=True)
sf.write(OUT + '/public/mix.wav', mix, SR)
nf = int(TOTAL * FPS)
def fenv(a):
    o = []
    for fr in range(nf):
        s = a[int(fr / FPS * SR):int((fr + 1) / FPS * SR)]; o.append(float(np.sqrt(np.mean(s ** 2))) if len(s) else 0)
    m = max(o) or 1; return [round(v / m, 3) for v in o]
data = dict(total=TOTAL, fps=FPS, frames=nf, beats=beats, ev=ev, cfg=C['ui'], rows=rows,
            groups=[[dict(w=w['w'], t0=w['t0'], t1=w['t1'], spk=w['spk']) for w in g] for g in groups],
            sents=sents, envMix=fenv(voice + callbuf + sfx * 0.5), envCall=fenv(callbuf))
json.dump(data, open(OUT + '/src/data.json', 'w'), ensure_ascii=False)
print('TOTAL', TOTAL, 'C0', C0, 'CALL_LEN', round(CALL_LEN, 2), 'X0', X0, 'frames', nf)
print(json.dumps(ev)); print([(b['t'], b['head']) for b in beats]); print([(r['label'], r['at']) for r in rows])
