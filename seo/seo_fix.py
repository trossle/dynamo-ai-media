#!/usr/bin/env python3
"""SEO fixes for the Dynamo AI site (dynamoasi.com).

Usage:  python3 seo_fix.py <site-folder> <work-copy-folder>
Makes every change inside <work-copy-folder> (a copy of the site) and prints a
report. It never touches the real site folder; seo-fix.sh copies the changed
files over only after Arnav says yes.
"""
import datetime, json, os, re, shutil, subprocess, sys
from html.parser import HTMLParser

SITE = "https://www.dynamoasi.com"
TODAY = datetime.date.today().isoformat()
SKIP_DIRS = {"node_modules", ".git", ".vercel", ".next", "backups", ".DS_Store"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "source", "track", "wbr"}
BLOCK = {"p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "summary", "details",
         "dt", "dd", "section", "article", "button", "br", "span"}

done, todo = [], []          # changes made / things Arnav must look at


def rd(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def wr(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def rel(p):
    return os.path.relpath(p, WORK)


# ---------------------------------------------------------------- helpers
class FaqParser(HTMLParser):
    """Collect text chunks inside the element with id="faq"."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.chunks, self.buf = [], ""

    def flush(self):
        t = re.sub(r"\s+", " ", self.buf).strip()
        if t:
            self.chunks.append(t)
        self.buf = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.depth == 0 and a.get("id") == "faq" and tag not in VOID:
            self.depth = 1
            return
        if self.depth:
            if tag in BLOCK and tag != "span":
                self.flush()
            if tag not in VOID:
                self.depth += 1

    def handle_startendtag(self, tag, attrs):
        if self.depth and tag == "br":
            self.buf += " "

    def handle_endtag(self, tag):
        if self.depth and tag not in VOID:
            if tag in BLOCK and tag != "span":
                self.flush()
            self.depth -= 1
            if self.depth == 0:
                self.flush()

    def handle_data(self, d):
        if self.depth:
            self.buf += d


def faq_pairs(html):
    p = FaqParser()
    p.feed(html)
    p.flush()
    pairs, q, ans = [], None, []
    for c in p.chunks:
        is_q = c.endswith("?") and len(c) < 160
        if is_q:
            if q and ans:
                pairs.append((q, " ".join(ans)))
            q, ans = c, []
        elif q:
            ans.append(c)
    if q and ans:
        pairs.append((q, " ".join(ans)))
    # an answer must be real text, not a button label
    return [(q, a) for q, a in pairs if len(a) > 15]


def upsert_block(html, name, block):
    """Insert or replace a marked block just before </head>."""
    start, end = f"<!-- seo:{name} -->", f"<!-- /seo:{name} -->"
    full = f"{start}\n{block}\n{end}"
    if start in html:
        return re.sub(re.escape(start) + r".*?" + re.escape(end), lambda m: full, html, flags=re.S)
    return re.sub(r"</head>", full + "\n</head>", html, count=1, flags=re.I)


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, indent=1) + "</script>"


def get_title(html):
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def h1_text(html):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    return re.sub(r"<[^>]+>|\s+", " ", m.group(1)).strip() if m else ""


# ---------------------------------------------------------------- main
SRC, WORK = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])

pkg = os.path.join(WORK, "package.json")
if os.path.exists(pkg) and re.search(r'"(next|astro|gatsby|nuxt)"', rd(pkg)):
    print("STOP: this folder is a framework project, not plain HTML. Send Claude the folder listing.")
    sys.exit(3)

vercel_json = {}
vj = os.path.join(WORK, "vercel.json")
if os.path.exists(vj):
    try:
        vercel_json = json.loads(rd(vj))
    except Exception:
        todo.append("vercel.json could not be read as JSON; check it by hand")
clean = bool(vercel_json.get("cleanUrls"))

pages = []
for d, dirs, files in os.walk(WORK):
    dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".")]
    for f in files:
        if f.endswith(".html"):
            pages.append(os.path.join(d, f))
pages.sort()
index = os.path.join(WORK, "index.html")
if index not in pages:
    print("STOP: no index.html in", SRC)
    sys.exit(3)


def url_for(p):
    r = rel(p).replace(os.sep, "/")
    if r == "index.html":
        return SITE + "/"
    if r.endswith("/index.html"):
        return SITE + "/" + r[: -len("index.html")]
    return SITE + "/" + (r[:-5] if clean else r)


LANG_RE = re.compile(r"Hindi,? English,? (?:or|and|&amp;|&) Hinglish(?: now)?(?:,? (?:with|and|plus) more [^.<\"]*)?", re.I)
DESCS = {
    "privacy": "How Dynamo AI collects, uses and protects information from website visitors, customers and the calls it handles.",
    "terms": "The terms for using Dynamo AI's website, free trial and AI calling service.",
}

for p in pages:
    name = rel(p)
    if name == "404.html":
        continue
    h = orig = rd(p)

    # 1. copy rule: never "Hinglish"
    h, n = LANG_RE.subn("Hindi, English and regional Indian languages", h)
    if n:
        done.append(f"{name}: changed 'Hindi, English and Hinglish' wording to 'Hindi, English and regional Indian languages' ({n} places)")
    for i, line in enumerate(h.splitlines(), 1):
        if "hinglish" in line.lower():
            todo.append(f"{name} line {i}: still says Hinglish -> {line.strip()[:110]}")

    # 2. remove noindex
    h, n = re.subn(r'<meta[^>]+name=["\']robots["\'][^>]*noindex[^>]*>\s*', "", h, flags=re.I)
    if n:
        done.append(f"{name}: removed a noindex tag that was hiding it from Google")

    # 3. canonical
    if not re.search(r'rel=["\']canonical["\']', h, re.I):
        h = re.sub(r"</head>", f'<link rel="canonical" href="{url_for(p)}">\n</head>', h, count=1, flags=re.I)
        done.append(f"{name}: added canonical tag ({url_for(p)})")

    # 4. meta description
    if not re.search(r'<meta[^>]+name=["\']description["\']', h, re.I):
        key = next((k for k in DESCS if k in name.lower()), None)
        if key:
            h = re.sub(r"</head>", f'<meta name="description" content="{DESCS[key]}">\n</head>', h, count=1, flags=re.I)
            done.append(f"{name}: added meta description")
        else:
            todo.append(f"{name}: has no meta description; tell Claude what this page is for")

    # 5. one H1
    n_h1 = len(re.findall(r"<h1[\s>]", h, re.I))
    if n_h1 != 1:
        todo.append(f"{name}: has {n_h1} H1 headings (should be exactly 1)")

    # 6. fonts: display=swap + preconnect (stops text jumping while fonts load)
    if "fonts.googleapis.com" in h:
        def swap(m):
            u = m.group(0)
            return u if "display=" in u else u + ("&amp;" if "?" in u else "?") + "display=swap"
        h2 = re.sub(r"https://fonts\.googleapis\.com/css2?\?[^\"' >]+", swap, h)
        if h2 != h:
            h = h2
            done.append(f"{name}: fonts now use display=swap")
        if "fonts.gstatic.com" not in h:
            h = re.sub(r"(<link[^>]+fonts\.googleapis\.com)",
                       '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
                       '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n\\1', h, count=1)
            done.append(f"{name}: added font preconnect")

    # 7. images: alt text, size, lazy loading, WebP
    imgs = re.findall(r"<img\b[^>]*>", h, re.I)
    for k, tag in enumerate(imgs):
        new = tag
        src = (re.search(r'src=["\']([^"\']+)', tag) or [None, ""])[1]
        if not re.search(r"\balt=", tag, re.I):
            todo.append(f"{name}: image {src} has no alt text; tell Claude what it shows")
        if not (re.search(r"\bwidth=", tag) and re.search(r"\bheight=", tag)):
            todo.append(f"{name}: image {src} has no width/height (can cause layout shift)")
        if k > 0 and "loading=" not in tag:
            new = new.replace("<img", '<img loading="lazy" decoding="async"', 1)
        m = re.match(r"(?!https?:|//|data:)(.+)\.(png|jpe?g)$", src, re.I)
        if m and shutil.which("cwebp"):
            fs = os.path.normpath(os.path.join(WORK, src.lstrip("/")) if src.startswith("/") else os.path.join(os.path.dirname(p), src))
            if os.path.exists(fs):
                out = os.path.splitext(fs)[0] + ".webp"
                if not os.path.exists(out):
                    subprocess.run(["cwebp", "-quiet", "-q", "82", fs, "-o", out], check=False)
                if os.path.exists(out) and os.path.getsize(out) < os.path.getsize(fs):
                    new = new.replace(src, m.group(1) + ".webp")
                    done.append(f"{name}: {src} -> WebP ({os.path.getsize(fs)//1024} KB -> {os.path.getsize(out)//1024} KB)")
        elif m:
            todo.append(f"{name}: {src} is {m.group(2).upper()}; WebP converter not installed (brew install webp)")
        if new != tag:
            h = h.replace(tag, new, 1)

    # 8. videos: don't download the whole file on page load
    for tag in re.findall(r"<video\b[^>]*>", h, re.I):
        new = tag
        if "preload=" not in tag and "autoplay" not in tag:
            new = new.replace("<video", '<video preload="metadata"', 1)
        if not (re.search(r"\bwidth=", tag) and re.search(r"\bheight=", tag)) and "aspect-ratio" not in tag:
            todo.append(f"{name}: a <video> has no width/height (can cause layout shift)")
        if new != tag:
            h = h.replace(tag, new, 1)
            done.append(f"{name}: video set to preload only its first frame")

    # 9. structured data
    if name == "index.html":
        pairs = faq_pairs(h)
        logo = next((SITE + "/" + f for f in ("logo.png", "logo.svg", "apple-touch-icon.png", "icon.png", "og.png")
                     if os.path.exists(os.path.join(WORK, f))), SITE + "/og.png")
        graph = [
            {"@type": "Organization", "@id": SITE + "/#org", "name": "Dynamo AI", "url": SITE + "/",
             "logo": logo, "description": "AI calling agent for Indian businesses.",
             "sameAs": ["https://www.instagram.com/dynamo.asi"],
             "founder": {"@type": "Person", "name": "Arnav Gupta", "jobTitle": "Founder"},
             "parentOrganization": {"@type": "Organization", "name": "Dynamo Electric Vehicle", "url": "https://dynamoindia.com/"},
             "contactPoint": {"@type": "ContactPoint", "telephone": "+91-95096-84181", "contactType": "sales",
                              "areaServed": "IN", "availableLanguage": ["Hindi", "English"]}},
            {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Dynamo AI",
             "inLanguage": "en-IN", "publisher": {"@id": SITE + "/#org"}},
        ]
        if pairs:
            graph.append({"@type": "FAQPage", "@id": SITE + "/#faq", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]})
            done.append(f"index.html: added FAQ schema ({len(pairs)} questions, read from your FAQ section)")
        else:
            todo.append("index.html: could not read the FAQ section, so no FAQ schema was added")
        h = upsert_block(h, "schema", jsonld({"@context": "https://schema.org", "@graph": graph}))
        done.append("index.html: added company schema (Dynamo AI, founder Arnav Gupta, part of Dynamo Electric Vehicle, Instagram, WhatsApp number)")
    else:
        title = h1_text(h) or get_title(h).split("·")[0].split("|")[0].strip() or name
        crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Dynamo AI", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": title, "item": url_for(p)}]}
        h = upsert_block(h, "breadcrumbs", jsonld(crumbs))
        if 'class="seo-crumbs"' not in h:
            nav = ('<nav class="seo-crumbs" aria-label="Breadcrumb" style="font-size:13px;margin:0 0 12px;opacity:.75">'
                   f'<a href="/" style="color:#0B8FB8;text-decoration:none">Dynamo AI</a> <span aria-hidden="true">›</span> '
                   f'<span aria-current="page">{title}</span></nav>\n')
            if re.search(r"<h1[\s>]", h, re.I):
                h = re.sub(r"(<h1[\s>])", nav + r"\1", h, count=1, flags=re.I)
            else:
                h = re.sub(r"(<body[^>]*>)", r"\1\n" + nav, h, count=1, flags=re.I)
        done.append(f"{name}: added breadcrumbs (Dynamo AI › {title}), visible and in schema")

    if h != orig:
        wr(p, h)

# 10. 404 page
p404 = os.path.join(WORK, "404.html")
if not os.path.exists(p404):
    wr(p404, """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found · Dynamo AI</title>
<meta name="robots" content="noindex">
<style>
body{margin:0;min-height:100vh;display:grid;place-items:center;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:#F6FBFC;color:#0E2230}
main{max-width:440px;padding:32px 20px;text-align:center}
.mark{width:56px;height:56px;border-radius:14px;margin:0 auto 20px;background:linear-gradient(135deg,#12D8D0,#0BB2E0 50%,#1670E0)}
h1{font-size:26px;margin:0 0 10px}p{line-height:1.55;margin:0 0 24px;color:#3C5361}
.row{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
a{display:inline-block;padding:12px 18px;border-radius:10px;text-decoration:none;font-weight:600}
.go{background:#1670E0;color:#fff}.alt{border:1.5px solid #0BB2E0;color:#0B6F9E}
</style></head><body><main>
<div class="mark" aria-hidden="true"></div>
<h1>This page isn't here</h1>
<p>The link may be old or mistyped. Dynamo AI answers every call on the first ring. Try it free for 10 minutes.</p>
<div class="row"><a class="go" href="/">Go to the home page</a><a class="alt" href="/app">Try it free</a></div>
<p style="margin-top:22px;font-size:14px">WhatsApp: +91 95096 84181</p>
</main></body></html>
""")
    done.append("404.html: added a branded 'page not found' page with links home and to the free trial")

# 11. internal links: broken links and orphan pages
rewrites = {r.get("source", "") for r in vercel_json.get("rewrites", []) + vercel_json.get("redirects", [])}
linked, broken = set(), []
for p in pages + ([p404] if p404 not in pages else []):
    h = rd(p)
    for href in re.findall(r'(?:href|src)=["\']([^"\'#?]+)', h):
        if re.match(r"(https?:|mailto:|tel:|data:|//|javascript:)", href):
            if href.startswith(SITE) or href.startswith("https://dynamoasi.com"):
                href = re.sub(r"https://(www\.)?dynamoasi\.com", "", href) or "/"
            else:
                continue
        target = os.path.normpath(os.path.join(WORK, href.lstrip("/")) if href.startswith("/") else os.path.join(os.path.dirname(p), href))
        cands = [target, target + ".html", os.path.join(target, "index.html")]
        hit = next((c for c in cands if os.path.isfile(c)), None)
        if hit:
            linked.add(hit)
        elif "/" + os.path.relpath(target, WORK).replace(os.sep, "/").lstrip("./") not in rewrites and not any(
                s and href.startswith(s.split(":")[0].rstrip("*").rstrip("/")) and s != "/" for s in rewrites):
            broken.append(f"{rel(p)} -> {href}")
for b in sorted(set(broken)):
    todo.append(f"broken link (would 404): {b}")
orphans = [rel(p) for p in pages if p not in linked and rel(p) not in ("index.html", "404.html")]
for o in orphans:
    todo.append(f"{o} is not linked from any page (orphan); tell Claude where it should be linked, or if it should be deleted")

# 12. sitemap.xml + robots.txt
urls = [url_for(p) for p in pages if rel(p) not in ("404.html",) and not rel(p).startswith("google")]
if any(s.startswith("/app") for s in rewrites) or os.path.exists(os.path.join(WORK, "app")):
    urls.append(SITE + "/app")
urls = sorted(set(urls), key=lambda u: (u != SITE + "/", u))
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{'1.0' if u == SITE + '/' else '0.5'}</priority></url>")
sm.append("</urlset>\n")
wr(os.path.join(WORK, "sitemap.xml"), "\n".join(sm))
done.append(f"sitemap.xml: created with {len(urls)} pages")

rb = os.path.join(WORK, "robots.txt")
old = rd(rb) if os.path.exists(rb) else ""
if re.search(r"^\s*Disallow:\s*/\s*$", old, re.M) or not old:
    wr(rb, f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    done.append("robots.txt: " + ("was blocking Google; now lets Googlebot in" if old else "created; lets Googlebot in") + " and points to the sitemap")
elif "Sitemap:" not in old:
    wr(rb, old.rstrip() + f"\n\nSitemap: {SITE}/sitemap.xml\n")
    done.append("robots.txt: added the sitemap line")

# 13. headers that block Google
for hd in vercel_json.get("headers", []):
    for kv in hd.get("headers", []):
        if kv.get("key", "").lower() == "x-robots-tag" and "noindex" in kv.get("value", "").lower():
            todo.append(f"vercel.json sends 'X-Robots-Tag: noindex' for {hd.get('source')}; that hides pages from Google")

# 14. keep secrets out of the deploy
for ign in (".vercelignore", ".gitignore"):
    pth = os.path.join(WORK, ign)
    if ign == ".gitignore" and not os.path.isdir(os.path.join(SRC, ".git")):
        continue
    cur = rd(pth) if os.path.exists(pth) else ""
    if not re.search(r"^\.env", cur, re.M):
        wr(pth, cur.rstrip() + ("\n" if cur else "") + ".env*\n")
        done.append(f"{ign}: added .env* so your Vercel token is never uploaded")

# 15. page weight (speed)
ih = rd(index)
size = os.path.getsize(index)
heavy = []
for ref in set(re.findall(r'(?:src|href)=["\'](/?[^"\'#?:]+\.(?:css|js|png|jpe?g|webp|svg|woff2?|gif))', ih)):
    fp = os.path.join(WORK, ref.lstrip("/"))
    if os.path.isfile(fp):
        s = os.path.getsize(fp)
        size += s
        if s > 300_000:
            heavy.append(f"{ref} ({s//1024} KB)")
for hv in heavy:
    todo.append(f"heavy file on the home page slows loading: {hv}")

report = {"done": done, "todo": todo, "home_kb": size // 1024}
wr(os.path.join(WORK, ".seo-report.json"), json.dumps(report, indent=1))
print("\nCHANGES READY")
for d in done:
    print("  +", d)
print(f"\nHome page weight (HTML + its files, not the demo video): {size//1024} KB")
if todo:
    print("\nNEEDS A LOOK")
    for t in todo:
        print("  !", t)
