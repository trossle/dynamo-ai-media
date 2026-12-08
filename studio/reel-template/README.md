# Real-call reel template (approved by Arnav, 8 Dec 2026)

The look Arnav approved: dark navy grid, teal accent pill in the headline, live call card, lead card that fills in, WhatsApp banner,
TRIAL comment screen, follow screen, word-by-word captions, reactive tiles. First reel: 2026-12-08/Reel-Showroom-Call.mp4.

Build:
1. `npx create-video@latest --yes --blank --no-tailwind reelN`, `npm i @remotion/fonts @fontsource/poppins`; copy src/ over it,
   copy poppins-latin-{500,600,700,800}-normal.woff2 into public/fonts/.
2. Transcribe the call with ElevenLabs scribe (word timings; tx/ has the four demo calls already, so don't pay again).
3. timeline.py: set the hook and CTA voiceover files, the romanised words, caller word indexes, beats and events. It trims gaps
   over 0.7 s, mixes voice + call + SFX + music to build/mix.wav and writes src/data.json. Copy mix.wav to public/.
4. Stills first (`npx remotion still Reel1 f.png --frame=N --scale=0.3`), look at a contact sheet, then
   `npx remotion render Reel1 out.mp4 --browser-executable=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell --concurrency=2 --crf=20`
   and `ffmpeg -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11`.
Rules: headline max 2 lines (size auto-fits); Dynamo mark + wordmark in the header; label "Real call with Dynamo AI · demo call by our team";
voiceover only for hook + CTA (about 360 credits); voice Amit Gupta BTNeCNdXniCSbjEac5vd, eleven_v4.
