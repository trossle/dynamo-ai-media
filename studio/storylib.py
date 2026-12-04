# Shared helpers for ElevenLabs-timed story reels (word times come straight from the ElevenLabs alignment).
import json, re, os, asyncio, subprocess
import numpy as np, soundfile as sf
exec(open("/home/claude/reel11/_parts.py").read())
OFF = 0.25  # vomix.sh delays the VO by 250 ms

def timeline(D, LINES, HL, kfun, tail=2.6):
    """LINES: list of lines; each line a list of (display, t_start, t_end) from the VO (display '' = no caption word)."""
    os.chdir(D)
    starts = [round(OFF + l[0][1], 3) for l in LINES]
    ends = [round(OFF + l[-1][2], 3) for l in LINES]
    END = round(ends[-1] + tail, 2)
    words = [{"d": d, "t": round(OFF + a, 3), "l": i} for i, l in enumerate(LINES) for d, a, b in l if d]
    def wt(line, sub):
        for w in words:
            if w["l"] == line and sub.lower() in w["d"].lower(): return w["t"]
        raise Exception(f"{line}:{sub}")
    chunks = []; cur = []
    for n, w in enumerate(words):
        cur.append(w); nxt = words[n + 1] if n + 1 < len(words) else None
        if re.search(r'[,.?:…"]$', w["d"]) or len(cur) >= 3 or (nxt and nxt["l"] != w["l"]):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    caps = []
    for k, c in enumerate(chunks):
        a = c[0]["t"]; b = chunks[k + 1][0]["t"] if k + 1 < len(chunks) else ends[-1] + 0.3
        if k + 1 < len(chunks) and chunks[k + 1][0]["l"] != c[-1]["l"]: b = min(b, ends[c[-1]["l"]] + 0.25)
        html = " ".join(f'<span class="y">{w["d"]}</span>' if w["d"].lower().strip('.,:"') in HL else w["d"] for w in c)
        caps.append([html, round(a - 0.03, 3), round(b, 3)])
    S = {"A": 0, "B": starts[1], "C": starts[2], "D": starts[3], "E": starts[4], "F": starts[5], "G": starts[6], "I": starts[7], "END": END}
    K, PUNCH = kfun(wt)
    env = np.zeros(int(END * 30))
    for i in range(len(LINES)): env[int(starts[i] * 30):int(ends[i] * 30)] = 0.2
    np.save("voenv.npy", env)
    sf.write("vo.wav", np.zeros(int(END * 44100)), 44100)
    json.dump({"S": S, "K": K, "caps": caps, "punch": PUNCH, "starts": starts, "END": END}, open("timeline.json", "w"), ensure_ascii=False)
    print("END", END, {k: round(x, 2) for k, x in S.items()}, len(caps), "caps")
    return S, K

def page(D, extra_css, scenes_html, js_new, g247="24×7", endline="Every call answered.", chips=("Hindi", "English", "Regional languages")):
    head = HEAD.replace("</style>", extra_css + "\n</style>")
    g = G.replace('<span class="gtext">24×7</span>', f'<span class="gtext">{g247}</span>')
    for a, b in zip(("Hindi", "English", "Regional languages"), chips): g = g.replace(f'style="opacity:0">{a}</span>', f'style="opacity:0">{b}</span>')
    i2 = I.replace("Never let a call go dark.", endline)
    body = '<div id="stage" class="abs" style="inset:0">\n' + scenes_html + g + i2 + '</div>\n'
    scr = SCR.replace("const i=seg(t,a,a+0.22)", "const i=a<=0?1:seg(t,a,a+0.22)")
    a = scr.index("  if(inA){"); b = scr.index("  if(inG){")
    scr = scr[:a] + js_new + scr[b:]
    scr = scr.replace("const wB=$('windB').getContext('2d'),smD=$('smokeD').getContext('2d');", "")
    scr = scr.replace("stars('starsA',260,1200);stars('starsE',220,1100);", "")
    html = head + body + '<div id="cap" class="abs"></div>\n<div id="vig"></div>\n<canvas id="grain" width="270" height="480"></canvas>\n' + scr
    open(f"{D}/reel.html", "w").write(html)
    subprocess.run(["python3", "/home/claude/storybuild.py", D], check=True)

async def _render(D):
    from playwright.async_api import async_playwright
    TL = json.load(open(f"{D}/timeline.json")); S = TL["S"]
    cuts = [0] + [int(S[k] * 30) for k in "BCDEFGI"] + [int(S["END"] * 30)]
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto(f"file://{D}/reel_built.html"); await pg.wait_for_timeout(1000)
        for k in range(len(cuts) - 1):
            out = f"{D}/scene{k}.mp4"
            if os.path.exists(out): continue
            tmp = f"{D}/scene{k}.tmp.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", tmp], stdin=subprocess.PIPE)
            for f in range(cuts[k], cuts[k + 1]):
                await pg.evaluate(f"render({f/30},{f})"); ff.stdin.write(await pg.screenshot(type="jpeg", quality=90))
            ff.stdin.close()
            if ff.wait() == 0: os.replace(tmp, out); print("scene", k, "ok", flush=True)
        await b.close()
def render(D): asyncio.run(_render(D))

def music(D, extra=None):
    os.chdir(D)
    TL = json.load(open("timeline.json")); S = TL["S"]; K = TL["K"]; Dd = TL["END"]
    SR = 44100; N = int(Dd * SR); t = np.arange(N) / SR; mus = np.zeros(N); sfx = np.zeros(N); rng = np.random.default_rng(8)
    def add(buf, s, st, g=1.0):
        i = int(st * SR); j = min(N, i + len(s))
        if 0 <= i < N: buf[i:j] += s[:j - i] * g
    def env(L, a, d): n = int(L * SR); tt = np.arange(n) / SR; return np.clip(tt / max(a, 1e-4), 0, 1) * np.exp(-tt / d), tt
    def tone(f, L, d, parts=((1, 1),)): e, tt = env(L, 0.002, d); return sum(g * np.sin(2 * np.pi * f * k * tt) for k, g in parts) * e
    def noise(L, sm=1): n = int(L * SR); x = rng.standard_normal(n); return np.convolve(x, np.ones(sm) / sm, 'same') if sm > 1 else x
    nf = lambda m: 440 * 2 ** ((m - 69) / 12)
    Gs = S["F"]; B = 0.5
    for k in range(int(Gs / B)):
        s0 = k * B
        add(mus, tone(2400 if k % 2 == 0 else 1800, 0.04, 0.008), s0, 0.10)
        add(mus, tone(nf(45 if (k // 8) % 2 == 0 else 41), 0.5, 0.18, ((1, 1), (2, .3))), s0, 0.30 if k % 2 == 0 else 0.13)
    arp = [57, 60, 64, 69, 64, 60, 64, 67]; arp2 = [53, 57, 60, 65, 60, 57, 60, 64]
    for k in range(int(Gs / 0.25)):
        m = (arp if (k // 16) % 2 == 0 else arp2)[k % 8]; add(mus, tone(nf(m + 12), 0.3, 0.07, ((1, 1), (2, .25))), k * 0.25, 0.09)
    n = int(0.45 * SR); tt = np.arange(n) / SR; f = nf(69) * (1 - tt / 0.5); add(sfx, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.clip((0.45 - tt) / 0.05, 0, 1), Gs - 0.1, 0.16)
    ch = [[48, 52, 55, 60], [53, 57, 60, 65], [55, 59, 62, 67], [57, 60, 64, 69]]
    k = 0; s0 = Gs + 0.25
    while s0 < S["I"]:
        L = 2.2; n = int(L * SR); tt = np.arange(n) / SR; e = np.clip(tt / 0.3, 0, 1) * np.clip((L - tt) / 0.4, 0, 1); c = ch[k % 4]
        add(mus, sum(np.sin(2 * np.pi * nf(m) * tt) * 0.2 for m in c) * e, s0, 0.28); add(mus, np.sin(2 * np.pi * nf(c[0] - 12) * tt) * e, s0, 0.16)
        for b in range(4):
            if s0 + b * 0.5 < S["I"]: add(mus, tone(55, 0.3, 0.1), s0 + b * 0.5, 0.35 if b % 2 == 0 else 0.15)
        s0 += 1.9; k += 1
    L = Dd - S["I"]; n = int(L * SR); tt = np.arange(n) / SR; e = np.clip(tt / 0.6, 0, 1) * np.clip((L - tt) / 1.4, 0, 1)
    add(mus, sum(np.sin(2 * np.pi * nf(m) * tt) * g for m, g in [(45, .3), (57, .25), (64, .18), (69, .14), (73, .1)]) * e, S["I"], 0.25)
    venv = np.load("voenv.npy"); venv = venv / venv.max()
    fr = np.clip((t * 30).astype(int), 0, len(venv) - 1); ve = np.convolve(venv, np.ones(6) / 6, 'same')[fr]
    mus *= 1 - 0.62 * np.clip(ve * 2.5, 0, 1)
    def whoosh(st, L=0.4, g=0.5):
        n = int(L * SR); add(sfx, noise(L, 30) * np.sin(np.linspace(0, np.pi, n)) ** 2, st - L * 0.6, g)
    def boom(st, g=0.6): add(sfx, tone(50, 1.0, 0.3), st, g); add(sfx, tone(100, 0.4, 0.1), st, g * 0.3)
    for k2 in ["B", "C", "D", "E", "F", "G", "I"]: whoosh(S[k2]); boom(S[k2], 0.35)
    for p in TL["punch"]: boom(p, 0.45); add(sfx, noise(0.12, 2) * np.exp(-np.arange(int(0.12 * SR)) / SR / 0.03), p, 0.12)
    for c in TL["caps"]: add(sfx, tone(1500, 0.05, 0.012), c[1], 0.03)
    def bell(st, dur, g=0.06):
        q = 0
        while q * 0.05 < dur: add(sfx, tone(1046.5 if q % 2 == 0 else 1318.5, 0.06, 0.03, ((1, 1), (2.4, .3))), st + q * 0.05, g); q += 1
    def click(st, g=0.1): add(sfx, noise(0.03, 2) * np.exp(-np.arange(int(0.03 * SR)) / SR / 0.008), st, g)
    if extra: extra(dict(add=add, sfx=sfx, tone=tone, noise=noise, bell=bell, click=click, boom=boom, nf=nf, S=S, K=K, SR=SR))
    boom(K["dyn"], 0.6)
    for f in [880, 1108.7, 1318.5, 1760, 2217.5]: add(sfx, tone(f, 2.5, 1.2), K["dyn"], 0.035)
    add(sfx, tone(nf(76), 0.5, 0.2), K["first"], 0.09); add(sfx, tone(nf(83), 0.7, 0.25), K["first"] + 0.12, 0.09)
    for i in range(5): add(sfx, tone(nf(76 + i * 2), 0.4, 0.12), S["I"] + 0.25 + i * 0.35, 0.045)
    bed = mus + sfx; bed *= np.clip((Dd - t) / 1.0, 0, 1)
    mix = np.tanh(bed * 1.1) * 0.55; mix = mix / (np.max(np.abs(mix)) / 0.92)
    sf.write("mix.wav", np.stack([mix, mix], 1), SR); print("music ok", Dd)

def stills(D, ts):
    subprocess.run(["python3", "/home/claude/storystills.py", D] + [str(x) for x in ts], check=True)
