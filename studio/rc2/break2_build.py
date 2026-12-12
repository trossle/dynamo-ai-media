"""Break our AI call-out reels in the website theme (Break2.tsx).
usage: python3 break2_build.py haggle|angry|trial  -> public/<id>.wav + src/<id>.json
VO = Reyaansh (ElevenLabs eleven_v4), two takes per reel: <pre>-a (hook) and <pre>-b (rest); word times from ElevenLabs.
Real call clip = team demo call (studio/raw, consent in CONSENT.md), word-index ranges of the transcript in reel-template/tx."""
import json, subprocess, sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
SR = 44100; FPS = 30
V = '/home/claude/dynamo-ai-media/fetch/out/vo/'
RAW = '/home/claude/dynamo-ai-media/studio/raw/'
TX = '/home/claude/dynamo-ai-media/studio/reel-template/tx/'
RT = '/home/claude/dai/rt/'

CFG = {
 'haggle': dict(pre='b14h', a_cut=(2.80, 3.52), crack=1.20,
   a_caps=[("Get a discount out of our AI.", 0.08, 2.72), ("First, hear a real call.", 3.6, 5.6)],
   call=('hindi-1', [(21, 31, 'A', "Dynamo AI is an AI calling agent for Indian businesses.")]),
   b_caps=[("Now it's your turn.", 0.08, 1.76), ("Be the toughest bargainer.", 1.84, 4.56), ("“Half price, bhaiya!”", 4.587, 6.24),
           ("“What's your last price?”", 6.347, 7.52), ("“The shop next door is cheaper!”", 7.56, 9.28),
           ("We'll try the toughest comment on a real call,", 9.36, 12.64), ("and post the result here,", 12.72, 14.64), ("win or lose.", 14.72, 16.24),
           ("So comment your toughest", 16.309, 18.56), ("bargaining line!", 18.6, 19.84)],
   cards=[(4.587, 'tag', 'TRY THIS', '“Half price, bhaiya!”', 'Bhaiya, aadhe mein do!'),
          (6.347, 'coin', 'OR THIS', '“Just tell me your last price.”', 'Last price bolo!'),
          (7.56, 'shop', 'OR THIS', '“Next door is cheaper!”', 'Bagal wala sasta de raha hai!')],
   cardHead=('YOUR CHALLENGE', 'Haggle like a pro'),
   how=(9.36, 10.4, 11.2, 13.04), cta=16.309, typed="Bhaiya, 500 kam karo na!", pill="Comment your toughest line",
   beats=[("we dare you…", ["GET A DISCOUNT", "FROM OUR AI"], "DISCOUNT"),
          ("call", "first, a real call…", ["MEET", "NEHA"], "NEHA"),
          ("b", "now it's your turn…", ["HAGGLE", "LIKE A PRO"], "HAGGLE"),
          ("how", "how it works", ["WE CALL.", "YOU WATCH."], "CALL."),
          ("cta", "comment below…", ["YOUR LINE,", "NEXT REEL"], "NEXT")]),
 'angry': dict(pre='b14g', a_cut=(2.40, 2.90), crack=1.28,
   a_caps=[("Make our AI lose its cool.", 0.16, 2.32), ("First, hear a real call.", 2.949, 4.88)],
   call=('hindi-2', [(58, 62, 'A', "Which business are you in?"), (63, 64, 'C', "Real estate."), (65, 70, 'A', "Okay, may I know your name?")]),
   b_caps=[("Now you be the angriest customer.", 0.133, 2.96), ("“The wrong order came!”", 3.0, 4.4), ("“Nobody's picked up in 3 days!”", 4.427, 6.48),
           ("“Get me the manager, now!”", 6.507, 8.08), ("We'll try the toughest comment on a real call,", 8.16, 11.28),
           ("post the result here,", 11.32, 13.12), ("and tag you.", 13.24, 14.56), ("So comment your angriest", 14.629, 16.8), ("customer line!", 16.827, 17.92)],
   cards=[(3.0, 'box', 'TRY THIS', '“The wrong order came!”', 'Wrong order aaya hai!'),
          (4.427, 'clock', 'OR THIS', '“3 days. Nobody picks up!”', 'Teen din se koi call nahi utha raha!'),
          (6.507, 'flame', 'OR THIS', '“Get me your manager. Now!”', 'Abhi manager se baat karao!')],
   cardHead=('YOUR CHALLENGE', 'Be the angriest caller'),
   how=(8.16, 8.96, 9.84, 11.44), cta=14.629, typed="Mera refund abhi chahiye!", pill="Comment your angriest line",
   beats=[("we dare you…", ["MAKE OUR AI", "LOSE ITS COOL"], "COOL"),
          ("call", "first, a real call…", ["CALM ON", "EVERY CALL?"], "CALM"),
          ("b", "now it's your turn…", ["BE THE ANGRIEST", "CUSTOMER"], "ANGRIEST"),
          ("how", "how it works", ["WE CALL.", "YOU WATCH."], "CALL."),
          ("cta", "comment below…", ["YOUR LINE,", "NEXT REEL"], "NEXT")]),
 'trial': dict(pre='b14t', a_cut=(5.80, 6.20), crack=4.68,
   a_caps=[("Every shop has that one customer…", 0.24, 3.36), ("who could break any AI.", 3.44, 5.76), ("First, hear a real call with our AI.", 6.24, 9.28)],
   call=('hindi-1', [(0, 8, 'A', "Hi, I'm Neha from Dynamo AI.")]),
   b_caps=[("The one who calls at 11 PM.", 0.16, 2.88), ("The one who asks the price 5 times.", 2.96, 5.28), ("“Just 2 minutes”…", 5.333, 6.48), ("then talks for half an hour.", 6.52, 9.28),
           ("Tell us what your customer says.", 9.36, 12.56), ("We'll call our AI just like them,", 12.6, 15.787), ("and post the result here.", 15.813, 17.778),
           ("So comment:", 17.884, 18.84), ("your customer!", 18.88, 20.16)],
   cards=[(0.16, 'moon', 'THE LATE ONE', 'Calls at 11 PM', '“Bas ek kaam tha…”'),
          (2.96, 'tag', 'THE PRICE ONE', 'Asks the price 5 times', '“Aur kitna kam hoga?”'),
          (5.333, 'clock', 'THE TALKER', '“Just 2 minutes…”', '…then 30 minutes later')],
   cardHead=('EVERY SHOP HAS ONE', 'Which one is yours?'),
   how=(9.36, 9.36, 12.6, 15.92), cta=17.884, typed="Mine wants home delivery of 1 samosa", pill="Comment your customer",
   beats=[("every shop has one…", ["THE CUSTOMER", "WHO BREAKS AI"], "BREAKS"),
          ("call", "first, a real call…", ["MEET", "NEHA"], "NEHA"),
          ("b", "you know them…", ["WHICH ONE", "IS YOURS?"], "YOURS?"),
          ("how", "how it works", ["YOU TELL.", "WE CALL."], "CALL."),
          ("cta", "comment below…", ["YOUR CUSTOMER,", "NEXT REEL"], "NEXT")]),
}
ID = sys.argv[1]; C = CFG[ID]

def dec(p):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-ac', '1', '-ar', str(SR), '/tmp/_b2.wav'], check=True)
    a, _ = sf.read('/tmp/_b2.wav', dtype='float32'); return a
def fade(a, d=0.012):
    f = int(d * SR); a = a.copy(); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f); return a

# hook take with the [short pause] gap cut down
A = dec(V + C['pre'] + '-a.mp3'); c0, c1 = C['a_cut']
x, y = A[:int(c0 * SR)].copy(), A[int(c1 * SR):].copy(); f = int(0.03 * SR); x[-f:] *= np.linspace(1, 0, f); y[:f] *= np.linspace(0, 1, f)
A = fade(np.concatenate([x, y])[int(0.02 * SR):])
def amap(t): return (t - (c1 - c0) if t >= c1 else t) - 0.02
B = fade(dec(V + C['pre'] + '-b.mp3'))

# real call clip
name, segs = C['call']; ws = [w for w in json.load(open(TX + name + '.json'))['words'] if w['type'] == 'word']
cs = ws[segs[0][0]]['start'] - 0.15; ce = ws[segs[-1][1]]['end'] + 0.25
RAWF = {'hindi-1': 'hindi-1-neha-packers-movers.mp3', 'hindi-2': 'hindi-2-neha-real-estate.mp3'}[name]
CALL = fade(dec(RAW + RAWF)[int(cs * SR):int(ce * SR)], 0.03)

T_A = 0.06; T_CALL = round(T_A + len(A) / SR + 0.55, 3); T_B = round(T_CALL + len(CALL) / SR + 0.35, 3)
TOTAL = round(T_B + len(B) / SR + (1.25 if ID == 'trial' else 1.6), 2); N = int(TOTAL * SR)
voice = np.zeros(N, np.float32); callbuf = np.zeros(N, np.float32)
def put(buf, a, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(a))
    if j > i: buf[i:j] += a[:j - i] * g
def rms(a): a = a[np.abs(a) > 0.01]; return np.sqrt(np.mean(a ** 2)) if len(a) else 1
put(voice, A, T_A); put(voice, B, T_B, rms(A) / rms(B))
put(callbuf, CALL, T_CALL, rms(A) / rms(CALL) * 0.92)

def spread(text, t0, t1):
    toks = text.split(); L = sum(len(x) + 2 for x in toks); out = []; tt = t0
    for x in toks:
        d = (t1 - t0) * (len(x) + 2) / L; out.append(dict(w=x, t0=round(tt, 3), t1=round(tt + d, 3))); tt += d
    return out
caps = []
for txt, w0, w1 in C['a_caps']: caps += [dict(**x, spk='V') for x in spread(txt, T_A + amap(w0), T_A + amap(w1))]
for i0, i1, spk, txt in segs: caps += [dict(**x, spk=spk) for x in spread(txt, T_CALL + ws[i0]['start'] - cs, T_CALL + ws[i1]['end'] - cs)]
for txt, w0, w1 in C['b_caps']: caps += [dict(**x, spk='V') for x in spread(txt, T_B + w0, T_B + w1)]
groups = []; g = []
for w in caps:
    if g and (len(g) >= 3 or g[-1]['w'][-1] in '.,?!:…”' or g[-1]['spk'] != w['spk'] or w['t0'] - g[-1]['t1'] > 0.5): groups.append(g); g = []
    g.append(w)
groups.append(g)

tb = lambda x: round(T_B + x, 3)
h = C['how']
ev = dict(crack=round(T_A + amap(C['crack']), 3), call=T_CALL, callEnd=round(T_CALL + len(CALL) / SR, 3), b=T_B,
          c1=tb(C['cards'][0][0]), c2=tb(C['cards'][1][0]), c3=tb(C['cards'][2][0]), how=tb(h[0]), s1=tb(h[1]) + (0.25 if h[1] == h[0] else 0), s2=tb(h[2]), s3=tb(h[3]),
          cta=tb(C['cta']), type=tb(C['cta'] + 0.35))
anchor = dict(call=round(T_CALL - 0.12, 3), b=round(T_B - 0.1, 3), how=round(ev['how'] - 0.1, 3), cta=round(ev['cta'] - 0.1, 3))
b0 = C['beats'][0]
beats = [dict(t=0.0, kicker=b0[0], head=b0[1], acc=b0[2])] + [dict(t=anchor[k], kicker=kk, head=hh, acc=ac) for k, kk, hh, ac in C['beats'][1:]]

# ---- SFX + music
rng = np.random.default_rng(14); sfx = np.zeros(N, np.float32)
def tone(fq, d, g=0.3, a=0.004, r=0.05):
    tt = np.arange(int(d * SR)) / SR; e = np.ones(len(tt)); ai = max(1, int(a * SR)); ri = max(1, int(r * SR)); e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.linspace(1, 0, ri)
    return (np.sin(2 * np.pi * fq * tt) * e * g).astype(np.float32)
def noise(d, g, decay): n = int(d * SR); return (rng.standard_normal(n) * np.exp(-np.arange(n) / SR * decay) * g).astype(np.float32)
def whoosh(d=0.4, g=0.15):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32); y = np.zeros(n, np.float32); a = 0.0
    for i in range(n):
        k = 0.02 + 0.5 * (i / n) ** 1.5; a += k * (x[i] - a); y[i] = a
    y -= np.convolve(y, np.ones(30) / 30, 'same'); return y * np.hanning(n).astype(np.float32) * g * 4
WH = whoosh()
def click(t): put(sfx, tone(1200, 0.03, 0.12, 0.001, 0.02), t); put(sfx, tone(600, 0.04, 0.1, 0.001, 0.03), t)
# frame-0 riser into the hook, glass crack + sub boom on the dare word
put(sfx, whoosh(0.5, 0.1), 0.0)
put(sfx, noise(0.5, 0.35, 14), ev['crack']); put(sfx, tone(58, 0.55, 0.42, 0.002, 0.5), ev['crack']); put(sfx, noise(0.08, 0.3, 60), ev['crack'] + 0.12)
# heal shimmer + connect chime into the real call
for i, fq in enumerate([1046, 1318, 1568]): put(sfx, tone(fq, 0.22, 0.08, 0.003, 0.2), ev['call'] - 0.35 + i * 0.06)
click(ev['call'] - 0.05)
for b in beats[1:]: put(sfx, WH, max(0, b['t'] - 0.12))
for k in ['c1', 'c2', 'c3', 's1', 's2', 's3']: put(sfx, tone(880, 0.06, 0.15), ev[k]); put(sfx, tone(1320, 0.05, 0.08), ev[k] + 0.03)
nt = len(C['typed'])
for i in range(min(nt, 40)): put(sfx, tone(2400, 0.02, 0.06, 0.001, 0.015), ev['type'] + 0.2 + i * 0.055)
put(sfx, tone(98, 0.5, 0.3, 0.002, 0.4), ev['cta'])
put(sfx, tone(1567, 0.3, 0.16, 0.003, 0.28), ev['type'] + 0.3 + nt * 0.055 + 0.2)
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
kk = (np.sin(2 * np.pi * (50 + 80 * np.exp(-k * 30)) * k) * np.exp(-k * 12) * 0.3).astype(np.float32)
hat = np.diff((rng.standard_normal(int(0.04 * SR)) * np.exp(-np.arange(int(0.04 * SR)) / SR * 90) * 0.03), prepend=0).astype(np.float32)
x = ev['crack']
while x < TOTAL: put(kick, kk, x); put(kick, hat, x + beat / 2); x += beat
music = pad + kick
mm = np.ones(N, np.float32); mm[int(ev['call'] * SR):int(ev['callEnd'] * SR)] = 0.3; mm = uniform_filter1d(mm, int(0.3 * SR))
envs = np.convolve(np.abs(voice + callbuf), np.ones(int(0.15 * SR)) / int(0.15 * SR), 'same')
music *= mm * (1 - 0.55 * np.clip(envs / 0.05, 0, 1))
mix = voice + callbuf + sfx + music; mix /= max(1, np.max(np.abs(mix)) / 0.95)
sf.write(RT + f'public/{ID}.wav', mix, SR)
nf = int(TOTAL * FPS)
def fenv(a):
    o = [float(np.sqrt(np.mean(a[int(f / FPS * SR):int((f + 1) / FPS * SR)] ** 2))) for f in range(nf)]; m = max(o) or 1; return [round(v / m, 3) for v in o]
data = dict(id=ID, total=TOTAL, fps=FPS, frames=nf, beats=beats, ev=ev, groups=groups, cards=[dict(icon=c[1], micro=c[2], title=c[3], sub=c[4]) for c in C['cards']],
            cardHead=C['cardHead'], typed=C['typed'], pill=C['pill'], envMix=fenv(voice + callbuf + sfx * 0.5), envCall=fenv(callbuf),
            steps=[["You comment", "your toughest call"], ["We call our AI", "on a real phone call"], ["Result posted here", "win or lose, we tag you"]] if ID != 'trial'
            else [["You comment", "what your customer says"], ["We call our AI", "playing that customer"], ["Result posted here", "win or lose, we tag you"]])
json.dump(data, open(RT + f'src/{ID}.json', 'w'), ensure_ascii=False)
print(ID, 'TOTAL', TOTAL); print(json.dumps(ev))
