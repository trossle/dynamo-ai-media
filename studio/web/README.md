# studio/web: the dynamoasi.com theme for every reel and post (12 Dec 2026)

Arnav, 12 Dec: "from now on everything must be in that theme only". The 9-12 Dec queue was deleted and remade because it did
not match the website. **Every reel, carousel, trial reel and post uses the files in this folder. No other background,
palette or headline style is allowed.** Copied from the live site's hero CSS, not from memory.

## What the site looks like (match this)
- Hero background: `radial-gradient(120% 90% at 50% 40%, BG 0%, BG 35%, DEEP 100%)`. No vignette, no grid, no tiles, no navy.
- A big solid "sun" disc behind the hero object: `radial-gradient(circle at 50% 40%, SUN + 8% white, SUN 62%)`, opacity .92, glow `0 0 160px 20px SUN @ 60%`.
- A glossy black oval tray under the phone (`#20262f -> #0b0e13 -> #030406`), thin inner ring in the accent, soft top highlight.
- Small black pedestals left and right of the tray with gradient orbs (`#2fe0cc -> #2b7bff`) holding an icon.
- Faint dashed white orbit ellipses, film grain at .16 overlay.
- Headline: Poppins 800, `#f2fbff`, letter-spacing -0.035em, uppercase, 12 stacked 1px text-shadows in the palette's EX colour
  plus `0 22px 30px rgba(0,0,0,.35), 0 40px 80px rgba(0,0,0,.25)`. The accent word is the hero accent `#3ff0d8`
  (no gradient pill behind words: the site doesn't have one).
- Glass cards `rgba(5,10,18,.55)`, 1px `rgba(255,255,255,.14)`, blur 12, gradient icon circle, uppercase micro-label.
- Pills: solid `#f3fbff` with `#04121a` text. Body text Inter. Logo: D mark + DYNAMO wordmark + "AI" in `#2fd6c4`.

## The five hero palettes (PALS in Web.tsx; rotate them so the grid looks like the site's slider)
| name | BG | DEEP | SUN | EX |
|---|---|---|---|---|
| signature | #0b5f66 | #03242a | #0a2a57 | #073a40 |
| green | #0d5a49 | #032019 | #0b3d4f | #063b2f |
| blue | #1546a3 | #06173d | #1fb7d8 | #0b2c6b |
| midnight | #0a1530 | #02060f | #0c4e5c | #050d22 |
| teal | #0b7f8a | #03303a | #0b3a6e | #065760 |
Accent for all: #3ff0d8. Prefer blue, signature, teal and green; midnight only next to brighter posts (it reads close to the old navy look).

## How to use
- Remotion: copy `Web.tsx` into the project's `src/`. Background = `<WebStage pal={PALS.blue} prog={t/total} .../>`,
  headline = `<WebHeadline beats={...} pal={...}/>`, floating chips = `<WebCard .../>`. Themed compositions already wired:
  studio/rc2/Ivr2.tsx (IVR split screen), Break2.tsx (Break our AI), Skit.tsx (WhatsApp skit), Root_web.tsx (how they get `pal`).
  Any new composition imports Web.tsx too; never write a new background or headline style.
- Carousels and image posts: `carousel_web.py` (Playwright, 1080x1350, palette at the top of the file). Copy it, change the slide list.
- Reference: studio/web/reference/ has the site hero and a themed carousel cover. Quality gate: put your contact sheet next to
  `site-hero-blue-booked.jpg`; if a frame could not pass as a still from the website, rebuild it.
- Real-looking phone UIs (iPhone call screen, WhatsApp) keep their real look; everything around them is this theme.
