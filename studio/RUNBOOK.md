# READ FIRST (12 Dec 2026, overrides every colour/theme note below): WEBSITE THEME ONLY
Arnav: "everything must be in the theme and colours of the website, from now on". Every reel, carousel, trial reel and post
is built with studio/web/ (Web.tsx for Remotion: WebStage + WebHeadline + WebCard + PALS; carousel_web.py for images).
Read studio/web/README.md before building anything. No navy grid, no tiles, no vignette, no gradient pill behind headline words,
no light backgrounds. The old "teal-blue only / navy #0B1B2E" brand colours and the reel-template look below are retired.
Themed compositions: studio/rc2/Ivr2.tsx, Break2.tsx, Skit.tsx (+ Root_web.tsx). The 12-14 Dec queue was remade in this theme
(files with -Web in the name); the older files in 2026-12-0x and 2026-12-1x folders are the retired look, don't reuse them.

# READ FIRST (9 Dec 2026): pipeline is now studio/rc (see its README). Formats built so far: real-call (Reel1), phone menu vs first ring (Ivr),
# Owner vs Telecaller WhatsApp skit (Skit), Break our AI call-out (Break), 9:47 PM poll (Poll). Captions/headlines in simple English, voice in Hindi.
# Never use hindi-3 / hindi-4 demo calls in new reels: they are Dynamo Electric Scooter / Dynamo EV calls (hard rule: never mention Dynamo EV).
# hindi-1 and hindi-2 are both used (9 Dec). The prompt's daily task overrides the "every 2 days / story reels / posts" sections below.

# READ FIRST (8 Dec 2026, overrides everything below)
Arnav rejected the old reel styles (story reels, regreel motion graphics, image posts). **Every reel now uses the approved
real-call template in studio/reel-template/ (read its README.md).** Approved example: 2026-12-08/Reel-Showroom-Call.mp4, look at
its frames before building. Same look for skits and call-outs: dark navy grid, teal accent pill headline (max 2 lines), one stage
card with real-looking UI, word-by-word captions, reactive tiles, Dynamo mark + wordmark in the header.
- Demo calls ready to use (team demo calls, both voices allowed, see studio/raw/CONSENT.md); transcripts with word timings are in
  studio/reel-template/tx/. Used so far: hindi-4 (showroom + WhatsApp). Next: hindi-1 (packers and movers), hindi-2 (real estate), hindi-3 (dealership).
  Cut each call to its best 20-30 s; hook and CTA voiceover with ElevenLabs (Amit Gupta, BTNeCNdXniCSbjEac5vd, eleven_v4), about 360 credits a reel.
- LinkDM live: yes, keyword TRIAL. Free plan has no auto-activate: remind Arnav to set LinkDM "Next Post" before each reel.
- Arnav posts trial reels himself from the app. Buffer queue was cleared by Arnav on 8 Dec.
- Use the Dynamo logo and Dynamo wordmark in everything. No Dynamo font file exists yet (asked Arnav for it); headlines are Poppins.

# Dynamo AI content studio: runbook

Every 2 days a scheduled run makes the next 2 days of Instagram content for **@dynamo.asi**,
schedules it itself and then tells Arnav what was scheduled (changed 2 Dec 2026 at Arnav's request: fully automatic,
no approval step). A batch never starts earlier than tomorrow. Don't use AI video generation for Dynamo AI posts:
ElevenLabs credits are shared with the Priya calling agent; narration only.

## What one batch contains (2 days)
Per day, India time (Asia/Kolkata, +05:30):
- 1:00 PM  feed post (1080x1350 JPEG) + 1:30 PM the same post as a 9:16 story. Arnav chose: the story's link sticker opens the post itself (see step 3b)
- 7:00 PM  **story reel** (Zack D Films style explainer, 30-45 s, narrated) on Instagram **and** as a YouTube Short
- 9:00 PM  **regular reel** (10-15 s animated motion graphic with music, no narration), Instagram only
That is 8 Buffer items per batch (Buffer free plan allows 10 scheduled at once). YouTube gets story reels only.

## Brand and fact rules (never break)
- Teal-blue only: gradient #12D8D0 -> #0BB2E0 -> #1670E0, navy #0B1B2E, light #EEF8FB. No orange.
- Logo: studio/carousel/mark_teal.svg, wordmark studio/carousel/word.svg. Fonts: Poppins (posts), Inter Display (story reels).
- Languages wording is always "Hindi, English and regional languages". Never write "Hinglish".
- Captions: hook line, 2-4 short lines, "Try 10 minutes free 👉 dynamoasi.com/app", then exactly **5 hashtags**.
- WhatsApp number: +91 95096 84181. Website: dynamoasi.com (old dynamoindia.si is retired, never use it).
- Product facts you may use: ₹4 per minute of call time, no salary or seat fee; plans start at 2,000 minutes, 10% extra minutes free on 2,000+;
  10-minute free trial at dynamoasi.com/app; answers 24x7 on the first ring; calls back a new lead within a minute;
  WhatsApp follow-up, team alert, transfer to a person mid-call, recording + 2-line summary, CRM/Google Sheet update;
  setup and testing done by the Dynamo team; best fits: real estate, clinics/labs, coaching, auto/EV dealers, D2C COD confirmation.
- Never invent statistics, customers, results or testimonials. Example calls/notifications must look like examples.
- Story-reel history facts must be checked with a web search before writing the script.
- Mark story reels isAiGenerated true in Buffer (AI narration).
- Don't repeat a topic or post already listed in studio/CONTENT-LOG.md or already on Arnav's Instagram grid.

## Setup in a fresh session
```
git clone --depth 1 https://github.com/trossle/dynamo-ai-media /home/claude/dynamo-ai-media
cd /home/claude/dynamo-ai-media/studio && for d in carousel reel9 reel10 reel11 regreel batch batch1 stories_teal; do mkdir -p /home/claude/$d && cp -r $d/. /home/claude/$d/; done
pip install --break-system-packages kokoro-onnx soundfile scipy playwright pillow && python3 -m playwright install chromium
mkdir -p /home/claude/reel5/models && cd /home/claude/reel5/models && \
  curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.fp16.onnx && \
  curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

## Making a story reel (see studio/reel10 = lighthouse, studio/reel11 = first phone call)
1. Pick a fresh real-world story with a clean bridge to "every call answered" (examples done: black box, dabbawala, lighthouse keeper, first phone call).
   Verify every fact with web search. 8 lines: hook, 3-4 story beats, bridge, Dynamo line, "Try it free, for 10|ten minutes."
2. Copy reel10 to a new folder reelNN. Edit LINES in vo.py (display|spoken for numbers), run `python3 vo.py`.
3. In tl.py set HL (highlight words), K (keyword timestamps via wt(line, word)) and PUNCH; run `python3 tl.py`.
4. Write reel.html scenes A..I keyed to S (scene starts) and K (word times); reuse the G (Dynamo answers) and I (end card) scenes.
   For reel11 the page is generated by make_html.py from _parts.py.
5. `python3 build.py`, check frames with `python3 stills.py 2 6 10 ...` and look at them, fix, then `python3 music.py`.
6. Set SCENES in render.py to frame ranges from S (seconds*30), `python3 render.py`, concat scenes, mux with mix.wav
   (libx264 crf 24, maxrate 6M, aac 160k, +faststart). Keep under 100 MB.
Voice: kokoro am_michael at 1.08 (stand-in narrator; never clone a real person's voice).

## Making a regular reel
studio/regreel/reg.py builds 10-15 s animated reels from an HTML page with a render(t) function plus a synth music bed.
Add a new R dict (name, dur, events, html, js) following R1/R2 and run it.

## Making posts
studio/batch/build.py has 10 post layouts (statement, notif, chat, myth, number, list, split, question, industry, tip);
studio/batch1/newposts.py shows custom layouts. Render at 1080x1350. Story version: the post at 920x1150 centred on the navy
glow background: `python3 /home/claude/batch1/story_image.py post.jpg post-story.jpg`.

## Scheduling (automatic)
1. Look at every file's frames first. Tell Arnav afterwards (step 6): files via SendUserFile, schedule table + captions via SendUserMessage, PushNotification.
2. Commit the files to this repo under YYYY-MM-DD/ folders and push
   (`git -c push.negotiate=true push`). Public file URL: https://raw.githubusercontent.com/trossle/dynamo-ai-media/main/<path>
3. Buffer: organization 6ae5de4e3f9092c1fed1b798, Instagram channel 6af3861762b70b94b0e8dcec. create_post with
   mode customScheduled, dueAt "YYYY-MM-DDTHH:MM:00+05:30", schedulingType automatic,
   metadata.instagram.type post / story (shouldShareToFeed false, link https://www.dynamoasi.com/app as a placeholder) / reel (shouldShareToFeed true).
3b. Story link = the post itself. The post's URL only exists once it is live, so for each day create a send_later
   (mcp__claude-code-remote__send_later) at 1:08 PM IST that: Buffer get_post <post id>; take its Instagram permalink
   (or Windsor instagram get_data, account 17841415192652684, latest post permalink); then Buffer edit_post <story id>
   with metadata.instagram {type story, shouldShareToFeed false, link <permalink>} and no mode/dueAt.
   If the post failed, leave the dynamoasi.com/app link and tell Arnav.
4. YouTube Shorts (story reels only): Windsor.ai connector youtube, account 121122, action upload_video,
   privacy_status private + publish_at at 7 PM IST, made_for_kids false, title ends with #shorts.
   If YouTube says rate-limited, wait and retry once; if it still fails, tell Arnav.
5. Append the batch to studio/CONTENT-LOG.md and push.
6. Tell Arnav what was scheduled (see step 1); he can delete anything in Buffer before it goes out.

## YouTube notes (25 Nov 2026)
- Channel has Standard + Intermediate features; Advanced is pending (needs video verification), so links in
  descriptions are not clickable: write "dynamoasi.com/app" as plain text.
- upload_video can return "rate-limited" for hours, then work. Retry a few hours later; don't loop.

## Narration: ElevenLabs (from 29 Nov 2026, Arnav's choice)
- Story reels are narrated with ElevenLabs, not Kokoro: voice "Warm, Grounded Storyteller" (MFZUKuGQUsGJPQjTS4wC), model eleven_v4,
  generated with the ElevenLabs connector (creative_create_flow, then creative_generate_speech). Use light tags: [intrigued] [confident] [warmly] [short pause].
- Pronunciation: write the brand as "Dye-nuh-mo A.I." in the voiceover text (the voice otherwise says "dee-NAH-mo"). Write numbers as words.
- Getting the audio out (the workspace can't reach ElevenLabs): call creative_get_generations for the take's full_res_url, write
  "vo/<name>.mp3 <url>" lines into fetch/jobs.txt and push; the GitHub Action fetch-media downloads them into fetch/out/ within ~30 s. git pull.
- Timing: run ffmpeg silencedetect (noise=-38dB:d=0.18) in creative_execute_sandbox on the take, map the speech spans to the script lines
  in segs_el.json (see studio/reel19 or reel20), then python3 el_vo.py <dir> segs_el.json and tl_el.py (instead of vo.py/tl.py).
  music.py then writes a music-only mix.wav; storyfinal.sh makes the video; mix the voiceover in with the ffmpeg chain in CONTENT-LOG (29 Nov).
