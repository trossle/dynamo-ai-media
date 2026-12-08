# Follower-push reel engine (Dec 2026): ElevenLabs voice clips + HTML motion graphics + word-by-word captions.
import asyncio, subprocess, os, re, json, sys
import numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/dynamo-ai-media/studio/regreel")
from reg import mark, word, NAVY, SLATE, GRAD, GRADH, NAVYBG, ico, tile
VO = "/home/claude/dynamo-ai-media/fetch/out/vo/"
OUT = "/home/claude/fp/out"; os.makedirs(OUT, exist_ok=True)
SR = 48000
# line spans (s) inside each ElevenLabs take, from the ElevenLabs word alignment
SPANS = {
 "agent": [(0.144, 3.92), (5.28, 10.48), (11.04, 16.32), (16.88, 21.28)],
 "ivr": [(0.086, 3.606), (4.726, 8.206), (9.553, 14.086)],
 "cust": [(0.0, 2.0), (3.6, 5.28)],
 "owner": [(0.08, 3.84), (5.28, 6.76), (8.389, 10.12), (10.48, 13.68), (14.24, 16.08)],
 "neha": [(0.0, 3.76), (5.44, 7.52), (8.549, 13.28), (14.24, 18.587), (19.56, 23.2), (24.08, 27.12)],
}
def load(name):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", VO + f"fp_{name}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
_cache = {}
def clip(name, a, b):
    if name not in _cache: _cache[name] = load(name)
    x = _cache[name]; i = max(0, int((a - 0.04) * SR)); j = min(len(x), int((b + 0.12) * SR))
    c = x[i:j].copy(); f = int(0.01 * SR); c[:f] *= np.linspace(0, 1, f); c[-f:] *= np.linspace(1, 0, f)
    return c

def syl(w):
    w = re.sub(r"[^a-z]", "", w.lower()) or "a"; n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and n > 1: n -= 1
    return max(1, n)
def words_in(text, t0, t1):
    ws = text.split(); wts = [syl(w) + 0.6 + (0.8 if re.search(r"[,.:?!]$", w) else 0) for w in ws]
    tot = sum(wts); t = t0; out = []
    for w, wt in zip(ws, wts):
        out.append([w, round(t, 3)]); t += (t1 - t0) * wt / tot
    return out

# ---------- audio ----------
def tone(f, L, d=None, amp=1.0):
    t = np.arange(int(L * SR)) / SR; e = np.ones_like(t) if d is None else np.exp(-t / d)
    return amp * np.sin(2 * np.pi * f * t) * e
def ring(L=1.0):  # Indian double ring: 0.4 on, 0.2 off, 0.4 on
    t = np.arange(int(L * SR)) / SR; s = (np.sin(2 * np.pi * 400 * t) + np.sin(2 * np.pi * 450 * t)) * 0.5
    g = ((t < 0.4) | ((t > 0.6) & (t < 1.0))).astype(float); g = np.convolve(g, np.ones(200) / 200, 'same')
    return s * g * 0.35
def hold_music(L):
    notes = [72, 76, 79, 76, 74, 77, 81, 77, 72, 76, 79, 84, 83, 79, 76, 74]; b = 0.3; x = np.zeros(int(L * SR))
    for k in range(int(L / b)):
        f = 440 * 2 ** ((notes[k % len(notes)] - 69) / 12); s = tone(f, b, 0.15, 0.2) + tone(f * 2, b, 0.08, 0.05)
        i = int(k * b * SR); x[i:i + len(s)] += s[:len(x) - i]
    # telephone band
    return np.convolve(x, np.ones(6) / 6, 'same') * 0.8
def whoosh():
    rng = np.random.default_rng(3); m = int(0.3 * SR)
    return np.convolve(rng.standard_normal(m), np.ones(40) / 40, 'same') * np.sin(np.linspace(0, np.pi, m)) ** 2 * 0.35
def pad(dur, vol=0.05):
    t = np.arange(int(dur * SR)) / SR; x = np.zeros_like(t); chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
    for k, c in enumerate(chords * 10):
        st = k * 2.2
        if st > dur: break
        i = int(st * SR); L = min(len(t) - i, int(2.6 * SR)); tt = np.arange(L) / SR
        env = np.clip(tt / 0.4, 0, 1) * np.clip((2.6 - tt) / 0.6, 0, 1)
        for m in c: x[i:i + L] += np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * tt) * env
    # soft pulse
    for k in range(int(dur / 0.5)):
        s = np.sin(2 * np.pi * np.cumsum(np.linspace(110, 50, int(0.18 * SR))) / SR) * np.exp(-np.arange(int(0.18 * SR)) / SR / 0.06)
        i = int(k * 0.5 * SR); x[i:i + len(s)] += s[:len(x) - i] * (2.0 if k % 2 == 0 else 0)
    x /= np.max(np.abs(x)) + 1e-9
    return x * vol

def mix(dur, events, path, music_vol=0.05):
    """events: list of (t, array, gain)."""
    n = int(dur * SR); x = np.zeros(n); vo = np.zeros(n)
    for t, a, g, isvo in events:
        i = int(t * SR)
        if i < 0: a = a[-i:]; i = 0
        j = min(n, i + len(a))
        if i < n and j > i: (vo if isvo else x)[i:j] += a[:j - i] * g
    m = pad(dur, music_vol)
    # duck music under voice
    env = np.convolve(np.abs(vo) > 0.01, np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
    m *= 1 - 0.6 * np.clip(env * 3, 0, 1)
    y = vo * (0.7 / (np.max(np.abs(vo)) + 1e-9)) + x + m
    y *= np.clip((dur - np.arange(n) / SR) / 0.8, 0, 1)
    y = np.tanh(y * 1.1) * 0.95
    sf.write(path, np.stack([y, y], 1), SR)

# ---------- page ----------
CSS = """*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1920px;overflow:hidden;background:#0B1B2E}
body{font-family:Poppins,sans-serif;color:#fff;position:relative}.abs{position:absolute}
.cap{position:absolute;left:60px;right:60px;top:1270px;text-align:center;font-size:66px;font-weight:800;line-height:1.18;letter-spacing:-1px;text-shadow:0 6px 24px rgba(0,0,0,.55)}
.cap span{display:inline-block;margin:0 9px;opacity:0;transform:translateY(18px) scale(.9)}
.cap span.on{opacity:1;transform:none}.cap span.cur{color:#12D8D0}
.en{position:absolute;left:90px;right:90px;top:1500px;text-align:center;font-size:34px;font-weight:500;color:rgba(220,240,250,.85)}
.pill{display:inline-flex;align-items:center;gap:10px;padding:10px 22px;border-radius:999px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.22);font-size:26px;font-weight:600;color:#DDF3FA}
.av{width:150px;height:150px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:62px;font-weight:800;flex-shrink:0}
"""
def header(gid):
    return (f'<div class="abs" style="left:70px;right:70px;top:110px;display:flex;align-items:center;justify-content:space-between;z-index:5">'
            f'<div style="display:flex;align-items:center;gap:16px">{mark(56, gid, "#FFFFFF")}<span style="display:flex;align-items:center;gap:12px">{word(26, "#FFFFFF")}'
            f'<span style="font-size:31px;font-weight:600">AI</span></span></div><span style="font-size:28px;font-weight:500;color:rgba(255,255,255,.85)">@dynamo.asi</span></div>')
def label(txt):
    return f'<div class="abs" style="left:70px;top:200px;z-index:5"><span class="pill">{txt}</span></div>'
def endcard(line, cta, sub="Try 10 minutes free · dynamoasi.com/app"):
    return (f'<div id="end" class="abs" style="inset:0;z-index:20;background:{NAVYBG};opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:44px;padding:0 70px">'
            f'<div style="filter:drop-shadow(0 0 50px rgba(18,216,208,.5))">{mark(190, "ge")}</div>'
            f'<div style="font-size:80px;font-weight:800;letter-spacing:-3px;text-align:center;line-height:1.08">{line}</div>'
            f'<div style="padding:30px 52px;border-radius:999px;background:{GRADH};color:#04263F;font-size:48px;font-weight:800;text-align:center">{cta}</div>'
            f'<div style="font-size:38px;font-weight:600;color:#9FB6CC;text-align:center">{sub}</div></div>')
JS = """const $=id=>document.getElementById(id);const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));const seg=(t,a,b)=>cl((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3);const back=x=>{const c=1.8;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
function pop(id,t,a,dx=0,dy=60){const p=seg(t,a,a+0.3);const e=$(id);if(!e)return;e.style.opacity=p;e.style.transform=`translate(${(1-eo(p))*dx}px,${(1-eo(p))*dy}px) scale(${p>0?0.85+0.15*back(p):0.85})`;}
function vis(id,on){const e=$(id);if(e)e.style.display=on?'':'none';}
function endc(t,a){const p=seg(t,a,a+0.35);$('end').style.opacity=p;$('end').style.transform=`scale(${1.06-0.06*eo(p)})`;}
function caps(t){let g=null;for(const c of CAPS){if(t>=c.t0-0.05&&t<c.t1)g=c;}const el=$('cap'),en=$('en');
 if(!g){el.innerHTML='';en.textContent='';return;}
 if(el.dataset.k!=g.k){el.dataset.k=g.k;el.innerHTML=g.w.map(w=>`<span>${w[0]}</span>`).join(' ');}
 const sp=el.children;let cur=-1;g.w.forEach((w,i)=>{if(t>=w[1]-0.02)cur=i;});
 for(let i=0;i<sp.length;i++){sp[i].className=i<=cur?(i==cur?'on cur':'on'):'';}
 en.textContent=g.en||'';en.style.opacity=g.en?1:0;}
"""
def build_caps(lines):
    """lines: list of dict(text, t0, t1, en). Chunk into groups of <=4 words, break at punctuation."""
    caps = []; k = 0
    for L in lines:
        ws = words_in(L["text"], L["t0"], L["t1"]); cur = []
        for i, w in enumerate(ws):
            cur.append(w)
            if re.search(r"[,.?!:]$", w[0]) or len(cur) >= 4 or i == len(ws) - 1:
                nxt = ws[i + 1][1] if i + 1 < len(ws) else L["t1"] + 0.25
                caps.append({"k": k, "t0": cur[0][1], "t1": nxt, "w": cur, "en": L.get("en", "")}); k += 1; cur = []
    return caps

async def render(name, dur, html, js, lines, audio_events, music_vol=0.05, stills=None):
    caps = build_caps(lines)
    page = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}'
            f'<div id="cap" class="cap" style="z-index:10"></div><div id="en" class="en" style="z-index:10"></div>'
            f'<script>const CAPS={json.dumps(caps, ensure_ascii=False)};{JS}{js}\nwindow.render=function(t){{scene(t);caps(t);}}</script></body></html>')
    open(f"/home/claude/fp/{name}.html", "w").write(page)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.set_content(page); await pg.wait_for_timeout(600)
        if stills is not None:
            os.makedirs(f"/home/claude/fp/stills/{name}", exist_ok=True)
            for t in stills:
                await pg.evaluate(f"render({t})"); await pg.screenshot(path=f"/home/claude/fp/stills/{name}/{t:05.2f}.jpg", type="jpeg", quality=80)
            await b.close(); return
        tmp = f"/home/claude/fp/{name}.v.mp4"
        if os.environ.get("SKIPV") and os.path.exists(tmp): await b.close(); ff = None
        else: ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        if ff:
            for f in range(int(dur * 30)):
                await pg.evaluate(f"render({f/30})"); ff.stdin.write(await pg.screenshot(type="jpeg", quality=88))
            ff.stdin.close(); ff.wait(); await b.close()
    wav = f"/home/claude/fp/{name}.wav"; mix(dur, audio_events, wav, music_vol)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart", f"{OUT}/{name}.mp4"], check=True)
    print("done", name)

def speak(who, idx, t, text, en=""):
    """returns (audio event, caption line). Clip placed so speech starts at t."""
    a, b = SPANS[who][idx]
    return (t - 0.04, clip(who, a, b), 1.0, True), {"text": text, "t0": t, "t1": t + (b - a), "en": en, "who": who}
