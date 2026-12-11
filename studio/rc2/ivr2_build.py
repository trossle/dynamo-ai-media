"""Config-driven builder for the website-theme IVR split-screen reels (Ivr2).
usage: python3 ivr2_build.py clinic|motors|trial  -> public/<id>.wav + src/<id>.json"""
import json, subprocess, sys, numpy as np, soundfile as sf
from scipy.signal import butter, lfilter
from scipy.ndimage import uniform_filter1d
SR = 44100; FPS = 30
V = '/home/claude/dynamo-ai-media/fetch/out/vo/'
RT = '/home/claude/dai/rt/'

CFG = {
 'clinic': dict(
   pre='c13', hook_trim=0.4,
   clips=dict(
     hook=(0.4, None, None, [("Same question.", 0.48, 1.40), ("Two clinics.", 2.32, 3.36)]),
     menu=(0.1, 5.62, None, [("Welcome to City Health Clinic.", 0.16, 2.96), ("For appointments, press 1.", 3.0, 5.52)]),
     ag1=(0.1, 3.95, None, [("Hi! Sharma Clinic's AI assistant here.", 0.144, 3.84)]),
     cust=(0.0, None, None, [("Can I see the doctor tomorrow evening?", 0.0, 3.12)]),
     ag2=(0.12, None, None, [("Done! Tomorrow, 6 PM is booked.", 0.16, 3.36), ("Details sent on WhatsApp.", 3.44, 5.28)]),
     hold=(0.05, None, None, [("You are number 7 in the queue.", 0.08, 2.64), ("Please stay on the line.", 2.68, 4.48)]),
     cta=(0.05, None, None, [("Which one would your patients pick?", 0.08, 2.0), ("Comment TRIAL", 2.457, 3.76), ("for 10 free minutes!", 3.92, 5.92)])),
   press=None, pressKey='1', spokenKeys=[('1', 4.4)], booked=2.24, wa=3.92, comment=2.457,
   ui=dict(left='City Health Clinic', right='Sharma Clinic', bookTitle='Doctor visit', bookWhen='Tomorrow · 6:00 PM',
           waText='Appointment confirmed: tomorrow, 6:00 PM', leftEnd=408, date='Sunday, 13 December', clock='10:14',
           tagL='CLINIC A', tagR='CLINIC B', holdLabel='caller no. 7'),
   beats=[("same question, two clinics…", ["CALLER NO. 7", "OR RING 1?"], "RING"),
          ("menu", "clinic A picks up…", ["PRESS 1 FOR", "APPOINTMENTS"], "1"),
          ("rDial", "clinic B picks up…", ["ANSWERED", "ON RING 1"], "1"),
          ("ag2", "one question later…", ["BOOKED IN", "ONE CALL"], "BOOKED"),
          ("hold", "meanwhile, clinic A…", ["STILL", "CALLER NO. 7"], "7"),
          ("cta", "which one would your patients pick?", ["COMMENT", "“TRIAL”"], "TRIAL")]),
 'motors': dict(
   pre='m13',
   clips=dict(
     hook=(0.1, None, None, [("Same call.", 0.16, 0.92), ("Two service centres.", 1.8, 3.04)]),
     menu=(0.1, None, (4.45, 6.85), [("New car? Press 1.", 0.16, 2.36), ("Service? Press 2.", 2.64, 4.36), ("To hear this again, press 9.", 6.96, 9.84)]),
     ag1=(0.1, 3.95, None, [("Hi! Mehta Motors' AI assistant here.", 0.16, 3.84)]),
     cust=(0.0, None, None, [("I need my car serviced tomorrow morning.", 0.0, 2.72)]),
     ag2=(0.04, None, None, [("Done! 10 AM tomorrow is booked.", 0.08, 3.36), ("Details sent on WhatsApp.", 3.44, 5.28)]),
     hold=(2.9, None, None, [("Your wait time is 15 minutes.", 2.96, 5.84)]),
     cta=(0.05, None, None, [("Which call would your customers want?", 0.08, 2.2), ("Comment TRIAL", 2.617, 3.92), ("for 10 free minutes!", 4.08, 6.08)])),
   press=None, pressKey='2', spokenKeys=[('1', 1.44), ('2', 3.84), ('9', 8.88)], booked=2.64, wa=3.92, comment=2.617,
   ui=dict(left='Service Centre', right='Mehta Motors', bookTitle='Car service', bookWhen='Tomorrow · 10:00 AM',
           waText='Service booked: tomorrow, 10:00 AM', leftEnd=757, date='Sunday, 13 December', clock='19:41',
           tagL='CENTRE A', tagR='CENTRE B', holdLabel='wait: 15 min'),
   beats=[("same call, two service centres…", ["PRESS 9 TO", "HEAR IT AGAIN"], "9"),
          ("menu", "service centre A picks up…", ["PRESS 2", "FOR SERVICE"], "2"),
          ("rDial", "service centre B picks up…", ["ANSWERED", "ON RING 1"], "1"),
          ("ag2", "one sentence later…", ["SLOT BOOKED", "IN ONE CALL"], "BOOKED"),
          ("hold", "meanwhile, service centre A…", ["15 MINUTES", "ON HOLD"], "15"),
          ("cta", "which call would your customers want?", ["COMMENT", "“TRIAL”"], "TRIAL")]),
 'trial': dict(
   pre='ivr',
   clips=dict(
     hook=(0.0, None, None, [("Same question.", 0.16, 1.24), ("Two phone calls.", 2.0, 3.28)]),
     menu=(0.05, None, None, [("Namaskar.", 0.08, 0.92), ("For Hindi, press 1.", 1.12, 3.2), ("For English, press 2.", 3.44, 5.52)]),
     ag1=(0.14, 4.25, None, [("Hi! This is CoolCare AC's AI assistant.", 0.149, 4.2)]),
     cust=(0.14, None, None, [("Can you service my AC tomorrow morning?", 0.16, 3.2)]),
     ag2=(0.2, None, None, [("Sure! I've booked you for 11 AM tomorrow.", 0.24, 4.08), ("The details are on WhatsApp.", 4.16, 6.08)]),
     hold=(0.14, None, None, [("Your call is important to us.", 0.16, 2.88), ("Please stay on the line.", 2.92, 4.8)]),
     cta=(0.06, None, None, [("Which one would your customers pick?", 0.08, 2.08), ("Comment TRIAL", 2.16, 3.68), ("for 10 free minutes!", 3.76, 5.76)])),
   press=3.0, pressKey='1', spokenKeys=[], booked=2.9, wa=4.4, comment=2.16, holdAfterMenu=True,
   ui=dict(left='Service Centre', right='CoolCare AC', bookTitle='AC service', bookWhen='Tomorrow · 11:00 AM',
           waText='Booking confirmed: tomorrow, 11:00 AM', leftEnd=462, date='Friday, 11 December', clock='7:52',
           tagL='BUSINESS A', tagR='BUSINESS B', holdLabel='on hold'),
   beats=[("your customer calls two businesses…", ["WHO GETS", "THE BOOKING?"], "BOOKING?"),
          ("menu", "business A picks up…", ["PRESS 1", "FOR HINDI…"], "1"),
          ("rDial", "business B picks up…", ["ANSWERED", "ON RING 1"], "1"),
          ("ag2", "one question later…", ["BOOKED IN", "ONE CALL"], "BOOKED"),
          ("hold", "meanwhile, business A…", ["STILL", "ON HOLD"], "HOLD"),
          ("cta", "which one would your customers pick?", ["COMMENT", "“TRIAL”"], "TRIAL")]),
}
SPK = dict(hook='V', menu='I', ag1='A', cust='C', ag2='A', hold='I', cta='V')

ID = sys.argv[1]; C = CFG[ID]

def load(p, trim, end, cut):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V + p, '-ac', '1', '-ar', str(SR), '/tmp/_i.wav'], check=True)
    a, _ = sf.read('/tmp/_i.wav', dtype='float32')
    if cut:
        i, j = int(cut[0] * SR), int(cut[1] * SR); f = int(0.03 * SR)
        x, y = a[:i].copy(), a[j:].copy(); x[-f:] *= np.linspace(1, 0, f); y[:f] *= np.linspace(0, 1, f); a = np.concatenate([x, y])
    a = a[int(trim * SR):(int((end - (cut[1] - cut[0] if cut and end and end > cut[1] else 0)) * SR) if end else None)]
    f = int(0.01 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f); return a

def ftime(name, tf):  # file time -> clip-relative time
    trim, end, cut, _ = C['clips'][name]
    if cut and tf >= cut[1]: tf -= (cut[1] - cut[0])
    return tf - trim

T = {}; clips = []
def add(name, at):
    trim, end, cut, caps = C['clips'][name]
    a = load(f"{C['pre']}-{name}.mp3", trim, end, cut); clips.append((name, a, at)); T[name] = (at, at + len(a) / SR); return T[name][1]
e = add('hook', 0.10 if ID != 'trial' else 0.10)
menu_at = e + 0.15 if ID != 'trial' else 3.50
e = add('menu', menu_at)
if C['press'] is not None:  # original: press during the menu, hold right after it
    press = round(menu_at + ftime('menu', C['press']), 3); hold_t = round(e + 0.1, 3); R_DIAL = round(e, 3)
else:
    press = round(e + 0.12, 3); hold_t = round(press + 0.35, 3); R_DIAL = round(hold_t + 0.15, 3)
R_ANS = round(R_DIAL + 0.75, 3)
e = add('ag1', R_ANS + 0.1)
e = add('cust', e + 0.12)
e = add('ag2', e + 0.12)
R_END = round(e + 0.05, 3)
e = add('hold', e + 0.2)
L_BACK = T['hold'][0]
e = add('cta', e + 0.15)
TOTAL = round(e + 0.9, 2); N = int(TOTAL * SR)

voice = np.zeros(N, np.float32)
def put(buf, a, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(a))
    if j > i: buf[i:j] += a[:j - i] * g
def rms(a): a = a[np.abs(a) > 0.01]; return np.sqrt(np.mean(a ** 2)) if len(a) else 1
ref = rms(clips[0][1])
for name, a, at in clips:
    g = ref / rms(a)
    if SPK[name] == 'I':
        b, aa = butter(4, [300 / (SR / 2), 3400 / (SR / 2)], 'band'); a = lfilter(b, aa, a).astype(np.float32); g = ref / rms(a) * 0.95
    put(voice, a, at, g)

def spread(text, t0, t1):
    toks = text.split(); L = sum(len(x) + 2 for x in toks); out = []; tt = t0
    for x in toks:
        d = (t1 - t0) * (len(x) + 2) / L; out.append(dict(w=x, t0=round(tt, 3), t1=round(tt + d, 3))); tt += d
    return out
allw = []
for name, a, at in clips:
    for txt, w0, w1 in C['clips'][name][3]:
        allw += [dict(**x, spk=SPK[name]) for x in spread(txt, at + ftime(name, w0), at + ftime(name, w1))]
groups = []; g = []
for w in allw:
    if g and (len(g) >= 3 or g[-1]['w'][-1] in '.,?!' or g[-1]['spk'] != w['spk'] or w['t0'] - g[-1]['t1'] > 0.5):
        groups.append(g); g = []
    g.append(w)
groups.append(g)

ag2 = T['ag2'][0]; cta = T['cta'][0]
ev = dict(lAns=round(T['menu'][0] - 0.1, 3), press=press, hold=hold_t, rDial=R_DIAL, rAns=R_ANS,
          wa=round(ag2 + ftime('ag2', C['wa']), 3), rEnd=R_END, lBack=round(L_BACK, 3), cta=round(cta, 3),
          comment=round(cta + ftime('cta', C['comment']) - 0.06, 3), dm=round(cta + ftime('cta', C['comment']) + 2.3, 3),
          booked=round(ag2 + ftime('ag2', C['booked']), 3))
spoken = [dict(k=k, t=round(T['menu'][0] + ftime('menu', tf), 3)) for k, tf in C['spokenKeys']]
anchor = dict(menu=ev['lAns'], rDial=R_DIAL, ag2=round(ag2 - 0.1, 3), hold=round(L_BACK - 0.1, 3), cta=round(cta - 0.1, 3))
b0 = C['beats'][0]
beats = [dict(t=0.0, kicker=b0[0], head=b0[1], acc=b0[2])] + [dict(t=anchor[k], kicker=kk, head=h, acc=ac) for k, kk, h, ac in C['beats'][1:]]

# --- SFX
rng = np.random.default_rng(3); sfx = np.zeros(N, np.float32); holdm = np.zeros(N, np.float32)
def tone(f, d, g=0.3, a=0.005, r=0.05):
    tt = np.arange(int(d * SR)) / SR; e = np.ones(len(tt)); ai = int(a * SR); ri = int(r * SR); e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.linspace(1, 0, ri)
    return (np.sin(2 * np.pi * f * tt) * e * g).astype(np.float32)
def ringback(t0, t1, g=0.09):
    t = t0
    while t < t1:
        for on, off in [(0.4, 0.2), (0.4, 2.0)]:
            if t >= t1: break
            d = min(on, t1 - t); tt = np.arange(int(d * SR)) / SR
            x = (np.sin(2 * np.pi * 400 * tt) * (0.6 + 0.4 * np.sin(2 * np.pi * 25 * tt)) * g).astype(np.float32)
            put(sfx, x, t); t += on + off
DT = {'1': (697, 1209), '2': (697, 1336), '3': (697, 1477), '9': (852, 1477)}
def dtmf(t, k): f1, f2 = DT[k]; put(sfx, tone(f1, 0.15, 0.12) + tone(f2, 0.15, 0.12), t)
def whoosh(d=0.4, g=0.16):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); a = 0.0
    for i in range(n):
        k = 0.02 + 0.5 * (i / n) ** 1.5; a += k * (x[i] - a); y[i] = a
    y -= np.convolve(y, np.ones(30) / 30, 'same'); return y * np.hanning(n).astype(np.float32) * g * 4
WH = whoosh()
def click(t): put(sfx, tone(1200, 0.03, 0.12, 0.001, 0.02), t); put(sfx, tone(600, 0.04, 0.1, 0.001, 0.03), t)
def ding(t): put(sfx, tone(1567, 0.35, 0.2, 0.003, 0.3), t); put(sfx, tone(2093, 0.3, 0.1, 0.003, 0.28), t)
ringback(0.25, ev['lAns'] - 0.05)
click(ev['lAns']); dtmf(ev['press'], C['pressKey'])
ringback(ev['rDial'] + 0.05, ev['rAns'] - 0.05, 0.1); click(ev['rAns']); put(sfx, tone(523, 0.1, 0.2), ev['rAns'] + 0.02); put(sfx, tone(784, 0.18, 0.2), ev['rAns'] + 0.11)
put(sfx, tone(1318, 0.12, 0.12), ev['booked']); put(sfx, tone(1760, 0.2, 0.1), ev['booked'] + 0.09)
ding(ev['wa']); click(ev['rEnd'])
for b in beats[1:]: put(sfx, WH, max(0, b['t'] - 0.12))
put(sfx, tone(98, 0.6, 0.3, 0.002, 0.5), ev['cta'])
for i in range(5): put(sfx, tone(2400, 0.025, 0.1, 0.001, 0.02), ev['comment'] + 0.35 + i * 0.12)
ding(ev['dm'])
mel = [523, 659, 784, 659, 587, 698, 880, 698, 523, 659, 784, 1047, 988, 784, 659, 587]
t = ev['hold']
while t < T['hold'][1]:
    for f in mel:
        if t >= T['hold'][1]: break
        put(holdm, tone(f, 0.28, 0.07, 0.01, 0.12) + tone(f / 2, 0.28, 0.04, 0.01, 0.12), t); t += 0.3
b, aa = butter(4, [400 / (SR / 2), 3000 / (SR / 2)], 'band'); holdm = lfilter(b, aa, holdm).astype(np.float32)
hm = np.ones(N, np.float32); hm[int(ev['rDial'] * SR):int(T['hold'][0] * SR)] = 0.22; holdm *= hm
# music bed: warm pad + soft kick + hi-hat shimmer, ducked under voice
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
hat = (rng.standard_normal(int(0.04 * SR)) * np.exp(-np.arange(int(0.04 * SR)) / SR * 90) * 0.02).astype(np.float32)
hat = np.diff(hat, prepend=0).astype(np.float32)
x = 0.0
while x < TOTAL: put(kick, kk, x); put(kick, hat, x + beat / 2); x += beat
music = pad + kick
mm = np.full(N, 0.25, np.float32); mm[int(ev['rAns'] * SR):int(T['hold'][0] * SR)] = 1.0; mm[int(T['cta'][0] * SR):] = 1.0
mm = uniform_filter1d(mm, int(0.3 * SR))
envs = np.convolve(np.abs(voice), np.ones(int(0.15 * SR)) / int(0.15 * SR), 'same')
music *= mm * (1 - 0.55 * np.clip(envs / 0.05, 0, 1))
mix = voice + sfx + holdm + music
mix /= max(1, np.max(np.abs(mix)) / 0.95)
sf.write(RT + f'public/{ID}.wav', mix, SR)
nf = int(TOTAL * FPS)
def fenv(a):
    o = [float(np.sqrt(np.mean(a[int(f / FPS * SR):int((f + 1) / FPS * SR)] ** 2))) for f in range(nf)]; m = max(o) or 1; return [round(v / m, 3) for v in o]
data = dict(id=ID, total=TOTAL, fps=FPS, frames=nf, beats=beats, ev=ev, groups=groups, spoken=spoken, pressKey=C['pressKey'],
            ui=C['ui'], envMix=fenv(voice + sfx * 0.5))
json.dump(data, open(RT + f'src/{ID}.json', 'w'), ensure_ascii=False)
print(ID, 'TOTAL', TOTAL); print(json.dumps(ev))
