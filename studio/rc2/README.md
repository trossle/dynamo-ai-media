# studio/rc2: website-theme pipeline (11 Dec 2026)
Arnav, 11 Dec: every reel and carousel uses the dynamoasi.com look (teal glow to near-black, cyan sun disc, dark tray, dashed orbits, grain,
Poppins 800 extruded headlines, Inter body, glass cards, teal-to-blue gradient highlights).
- Setup: copy studio/rc to /home/claude/dai/rt, npm i, npm i @fontsource/inter@5, copy Poppins 500-800 + Inter 400-700 woff2 into public/fonts,
  then drop Ivr2.tsx + Root.tsx from here into src/.
- Ivr2.tsx = IVR split-screen (phone menu vs Dynamo AI) in the website theme, data-driven. `python3 ivr2_build.py clinic|motors|trial` writes public/<id>.wav + src/<id>.json
  (configs in CFG: clips with trim/end/cut, English caption spans on ElevenLabs word timings, UI strings, beats).
- carousel_1213.py = 1080x1350 carousel template in the website theme (Playwright screenshots; fonts next to the html).

## 12 Dec 2026: rebuilt on studio/web/Web.tsx
Ivr2.tsx and Break2.tsx now draw their background and headline with Web.tsx (exact dynamoasi.com hero: palette background,
solid sun disc, glossy tray with pedestals, extruded headline) and take a `pal` prop (signature | green | blue | midnight | teal).
Skit.tsx (WhatsApp skit) is here too, rebuilt the same way (it reads src/skit.json from rc/s3_build.py). Root_web.tsx registers all five.
Setup: copy studio/rc to /home/claude/dai/rt, npm i, npm i @fontsource/inter@5, mkdir public/fonts and copy Poppins 500-800 +
Inter 400-700 woff2 into it, then copy Web.tsx, Ivr2.tsx, Break2.tsx, Skit.tsx into src/ and Root_web.tsx over src/Root.tsx.
Build scripts: rc2/ivr2_build.py clinic|motors, rc2/break2_build.py haggle|angry, rc/s3_build.py a (they write public/*.wav + src/*.json).
