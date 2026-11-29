# Aman International – Super Bond story reels

Rule: the AI never draws the bottle. Every bottle on screen is the real Super Bond 502 photo (refs/aman/superbond-502.png).

- bottle_clean.png: real bottle with cap on, cut out, left edge mirrored from the right.
- bottle_open.png: same bottle with the cap removed and the nozzle drawn in, for pouring shots.
- insert.py: glue close-up. AI still (no bottle) + real bottle flying in, glue drops, push-in.
- compC.py: put the real capped bottle on the floor/table in an AI clip (ORB tracking follows pan and zoom).
- comp.py / comp4.py: replace an AI-drawn bottle in a clip (template tracking, inpaints the AI cap, hides behind people).
- story.py / build.py: captions (Poppins Bold, white pill, brand words red) + synth music/SFX mix.
- endcard.py: orange end card with the real product photo and @amaninternational.

Cheapest good video model: kling-2.5-turbo, about 2,100 credits per 5 s (no audio, so build sound in build.py).
