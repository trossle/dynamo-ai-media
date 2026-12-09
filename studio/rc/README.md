# studio/rc: premium reel pipeline (9 Dec 2026)

Remotion project (copy to /home/claude/dai/rt, `npm i`, copy Poppins woff2 500-800 from node_modules/@fontsource/poppins/files to public/fonts/).
Compositions (src/Root.tsx): Reel1 (real-call template + pixel iPhone incoming/in-call screen), Ivr (two iPhones: phone menu vs Dynamo AI),
Skit (WhatsApp chat on iPhone, voiced bubbles, live-activity call hero), Break (Break our AI call-out), Poll (9:47 PM lock screen + options).
- Real-call reels: `python3 build.py cfg/<name>.py` (pieces = word-index ranges of the demo-call transcript with English captions; per-piece pre/post pad),
  hook/CTA word timings in vo_words.json (ElevenLabs returns word timings in creative_get_flow_run_status; no alignment step needed).
- Other formats: `python3 ivr_build.py` / skit_build.py / break_build.py / poll_build.py write public/*.wav + src/*.json.
- Render: `npx remotion render <Comp> out.mp4 --browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell --concurrency=2 --crf=20`
  (~2.5 min for 35 s on 2 CPUs), then `./finish.sh raw.mp4 final.mp4 <hero_s> <cta_s>` (loudnorm + 8-still QC sheet in qc/sheet.png) and `./fixlufs.sh final.mp4` (lands at -14 LUFS).
- Audio download: put "vo/<name>.mp3 <url>" lines in fetch/jobs.txt and push; if the fetch-media run fails on push (race), push a trivial change to jobs.txt again (a re-run uses the old checkout).
- Buffer: upload_asset currently lacks permission; create_post works with assets [{video:{id:null,url,source}}] / [{image:{id:null,url,source,metadata:{altText}}}].
