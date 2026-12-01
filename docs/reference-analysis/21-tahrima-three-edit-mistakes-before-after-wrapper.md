# Study: tahrima_motion - "3 reasons your edit looks boring" in a Before/After portfolio wrapper

- Reel: https://www.instagram.com/tahrima_motion/reel/DaFaIEGIFvx/
- Format: 720x1280 @ 29.97fps (1363 frames)
- Duration: 45.48s (no end card; the last frame is the talking head)
- Cuts: `cuts.txt` is empty (the full-frame detector sees almost no change,
  because ~60% of every frame is the static white wrapper). I re-ran ffmpeg
  `scdet` cropped to the "After" panel (crop 380x700 at 260,150): clear
  cuts (score > 9) at 1.94, 4.17, 7.51, 11.34, 17.45, 20.19, 21.79, 30.20,
  32.80; weaker hits at 24.69 (native-checked: a jump cut with a ~5%
  punch-in), 35.00/35.24 and 41.01 (not checked; likely jump cuts or
  caption changes). From the sheets plus these: ~13-15 shots inside the
  After panel (estimate), 3 of them chapter cards.
- Audio: 80 onsets in `/workspace/work/aud/tahrima_motion_DaFaIEGIFvx.json`
  (BPM estimate 257 - meaningless, it is picking up speech syllables). Not
  listened to.
- Speech: transcribed for this study with analyze_video ->
  `/workspace/web/downloads/DaFaIEGIFvx.en.srt` (English, 166 words,
  0-44.8s).
- Sampling: all 8 contact sheets (4fps) viewed; native-fps strips (cropped
  to the panel area) at 0.0-0.6, 1.8-2.4, 5.3-5.9, 9.1-9.7, 17.3-17.9,
  24.5-25.1, 36.6-37.2. Colours sampled with PIL.

## What it is

A video editor's portfolio post. The reel itself is a static white page
(#FDFBFC) holding two rounded phone-shaped panels: a small "Before" panel
behind on the left (the raw take in black and white, grey room) and a
larger "After" panel in front (the finished edit: purple background,
glow captions, chapter cards). Under them, "TAHRIMA" in big dark grey bold
and "DM me if you need an "editor"" ("editor" in bold). The edited piece is
a talking-head tip video by another creator: "if your edits look nothing
like what you see on Instagram, it's one of these three things" - lack of
direction, bad design, poor post-production.

The wrapper is the actual pitch: the viewer sees the raw take and the
edited take side by side for 45s, with the editor's name and a DM call to
action on screen the whole time. The two panels appear to play the same
take in sync (gestures match on the sheets; estimate).

Hook (0-2.4s): the After panel opens mid-sentence with "if you look" -
"look" pops in huge with a soft white glow at 0.27s; at 1.94 a hard cut
to a tight, off-centre close-up where a thin white ellipse draws itself
around "nothing" in cyan neon. The before/after contrast is visible from
frame 1.

Speech (transcript, verbatim): "If you look at your edits and you think
that look nothing like what I see on Instagram, it's probably one of these
three things. Number one, a lack of direction. To create a good edit, you
need to know exactly what you want your scene to look like. So if you
don't have an inspiration vault the size of your house or thousands of
references of what you wanna every single thing to look then you're gonna
get lost and your edit is not gonna look that good. Number two is bad
design. Design is the most important skill for video editors. And having
imbalanced scenes, bad contrast or uncommon patterns all signal that
you're a beginner editor. And lastly, number three, it's poor
post-production. Post-production is what brings your animations to life.
You need to look into using effects like vignettes, blurs, chromatic
aberration, noise and posterized time. Now just make sure to remember
these three tips the next time your edit looks boring."

## Timeline breakdown

All times are for the After panel; the white wrapper, Before panel and
"TAHRIMA" text never change.

| Time (s) | On screen (After panel) | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-1.94 | Medium shot on deep purple (#210056 -> #340A74), Rode mic | A-roll, purple background | Word-by-word: small "if", "you", then "look" huge with soft glow (0.27), small "at", "your" below; "that look" later | Onsets 0.13-1.67 |
| 1.94-4.17 | Hard cut to a tight close-up framed hard left (face half out of frame); first 2 frames slightly brighter | Punch-in cut, off-centre framing | A thin white ellipse draws on in ~4 frames (1.97-2.07), then "nothing" in cyan neon (#50F8F8) with glow inside it; "like", "what" small below; then "Instagram" in magenta glow | Onsets 1.93, 2.07, 2.50, 2.70 |
| 4.17-5.40 | Back to medium; three glowing diamond icons with "?" (white outline, purple fill) pop in a triangle in front of the chest | Overlay icons | - | Onsets 4.03-4.73 |
| 5.40-5.85 | Footage darkens to navy over ~14 frames; the two lower diamonds fade, the top one moves up/centre; a huge dark "1" fades up behind it | Fade-through with one icon carried over (native-checked) | - | Onset 5.80 |
| 5.85-7.51 | Chapter card: navy gradient (#000313 -> #000530), giant low-contrast "1", diamond icon (branching-arrow glyph), "lack of direction" thin white below | Chapter card | Thin light sans | Onsets 5.93-6.30 |
| 7.51-9.24 | Medium shot | Cut | "To create a good edit" ... "you need to know exactly" (small + bold glow mix) | Onsets 7.70-8.97 |
| 9.24-9.68 | Footage scales down ~15% (estimate) inside a glowing white rectangular frame on dark, ease-out over ~13 frames | Scale-down into a "viewfinder" frame (native-checked) | Captions stay | Onset 9.47 |
| 9.68-11.34 | Framed footage on dark purple with large cartoon eyeballs floating around it | Frame + floating 3D-ish props | "what you want your scene to look like", "scene" magenta glow | Onset 10.80 |
| 11.34-17.45 | Medium shot, ~6s with no captions at all | Plain A-roll | - | Onsets 11.40-17.10 |
| 17.45-17.82 | Hard cut to a tight close-up framed right, empty purple on the left | Punch-in cut, negative space for type | "then you're" small, "lost" huge lilac with glow, "gonna" small | Onset 17.80 |
| 17.82-20.19 | Background flips from purple to dark red (#3E0001) in one frame; "lost" turns pink | Hard colour switch on the keyword (native-checked) | "lost" pink glow; then "edit", "good" large white | Onsets 17.90, 18.07 |
| 20.19-21.79 | Chapter card "2", palette icon in the diamond, "bad design" | Chapter card | Same style as card 1 | Onsets 20.33-20.57 |
| 21.79-24.69 | Medium shot, no captions | A-roll | - | Onsets 21.73, 22.57, 23.30 |
| 24.69-30.20 | Jump cut with ~5% punch-in (native-checked); still no captions; further small reframes on the sheets | Jump cuts | - | Onsets 25.00-28.70 |
| 30.20-32.80 | Chapter card "3", clapperboard icon, "poor post production" | Chapter card | Same style | Onsets 30.20-30.77 |
| 32.80-36.77 | Medium shot | Cut | Captions back at 33.75: "brings your animations to life" ("animations" big glow), "you need to look into", "using effects like" | Onsets 32.80-35.57 |
| 36.77-37.00 | Footage scales down ~10% and darkens to ~40% brightness with dark edges in ~6 frames | Dim-and-shrink to make room for a list (native-checked) | - | Onsets 36.77-37.13 |
| 37.00-40.90 | Dimmed footage; outlined glowing pill boxes rise ~20px and fade in one per spoken word, stacking: "vignette", "blurs", "aberration", "noise", "posterize" | List build | White thin sans in white-outline pills with outer glow, purple-tinted fill | Onsets 37.73-40.57 (one per item) |
| 41.01-45.48 | Full medium shot back | Cut/return | "time now" / "just" (big) / "make sure", "to remember these", "three tips" (big), "the next time", "your edit", "looks", "boring" (big) | Onsets 41.07, 42.67 |

## Techniques observed

### 1. Before/After portfolio wrapper
Where: the whole reel.
How (AE): 1080x1920 comp, white solid; precomp the raw take (Tint to B&W)
and the final edit; each in a rounded-rect mask with a tiny black "Before"
/ "After" label tab; Before ~60% the size of After and offset behind it
left; name + CTA as static text. CapCut: white canvas, two picture-in-
picture layers with "Mask -> Rectangle" round corners.
How (repo pipeline): a `qa-and-delivery` / showreel wrapper preset:
inputs = raw clip, edited clip, name, CTA line; renders the layout once,
syncs both clips on the same timeline.

### 2. Mixed-scale glow captions
Where: 0-11.3, 17.45-20.2, 33.75-36.8, 41-45.
How: one keyword per phrase set 3-4x larger in bold with a soft outer glow
(white, or a colour on emphasis: cyan "nothing", magenta "Instagram" /
"scene", lilac-then-pink "lost"); helper words tiny and thin, placed above
or below; each word appears on its spoken timestamp, no animation beyond
a quick fade.
Pipeline: `captions` with a `hero_word` flag per phrase (size multiplier,
glow colour), helper words in a light weight.

### 3. Draw-on ellipse around a keyword
Where: 1.97-2.07, white ellipse traced in ~4 frames, then the word lights
up inside.
How (AE): ellipse path + Trim Paths 0->100% over 4 frames, slight
rotation. Pipeline: SVG ellipse with stroke-dashoffset animation in
`kinetic-typography`.

### 4. Off-centre punch-ins that leave room for type
Where: 1.94 (face hard left, type right), 17.45 (face right, type left).
How: scale ~180-200% (estimate) and offset so half the frame is clean
background; the keyword sits in that space.
Pipeline: `edit-planning` beat flag `punch_in(side)` that also sets the
caption anchor to the empty side.

### 5. Keyword colour switch of the whole background
Where: 17.82, purple -> dark red on "lost" in a single frame.
How (AE): key/replace the background colour (the purple wall is already
graded or keyed) and swap to red on the word. Pipeline: background colour
track keyed to word timestamps (a `colour-theory` mood flip).

### 6. Chapter cards with a carried-over icon
Where: 5.40-7.51 (card 1), 20.19 (card 2), 30.20 (card 3).
How (AE): navy gradient solid, giant numeral at ~15% opacity, glowing
diamond icon (white stroke + purple fill + glow), small label; card 1 is
entered by fading the footage to navy while one of the three "?" icons
moves into the card position. Pipeline: `motion-graphics` chapter-card
component with optional `carry_from` element.

### 7. Shrink-into-frame and dim-and-shrink
Where: 9.24-9.68 (glowing white frame + floating eyeballs), 36.77-37.0
(darken for the effect list).
How (AE): scale the footage precomp to 85-90% with ease-out, add a white
stroked rect with Glow, or a Levels/Exposure drop with a dark vignette.
Pipeline: `motion-graphics` `frame_shrink(scale, border, dim)`.

### 8. Stacked pill list
Where: 37.0-40.9, five effect names, one per spoken word.
How: rounded-rect outlines with glow, each rising ~20px and fading in over
~6 frames, stacking downward. Pipeline: `kinetic-typography` list
component, one item per word timestamp.

### 9. Long caption-free stretches
Where: 11.34-17.45 and 21.79-32.80 (except the chapter card) have no
captions at all; design energy is concentrated on the hook, chapter
markers and the list. Worth noting as an observation, not necessarily a
technique to copy for retention.

## Typography & colour

- Wrapper: "TAHRIMA" heavy grotesk (look-alike: Helvetica Neue Bold / Inter
  Bold), dark grey #2E2C2D; CTA line regular weight with "editor" bold in
  curly quotes; labels "Before"/"After" tiny white on black tabs.
- Captions: rounded geometric sans (look-alike: SF Pro Rounded / Nunito);
  hero words Bold with glow, helper words Light/Regular.
- Chapter labels: thin light sans; numerals heavy, very low contrast.
- Colours (PIL samples, estimates): page #FDFBFC; After background purple
  #210056 (top) to #340A74; red flip #3E0001; chapter navy #000313 ->
  #000530; neon "nothing" #50F8F8; caption white ~#F8F8F8; pink/magenta
  glows not sampled (estimate by eye: pink-magenta).
- Grade: Before is desaturated B&W; After is a deep purple background with
  natural skin and a navy T-shirt, fairly high contrast.

## Pacing numbers worth stealing

- ~13-15 shots in 45.5s (estimate, ~3.2s average) - slow for a talking
  head; the energy comes from caption pops (~2-3 per second in captioned
  stretches).
- Chapter cards: 1.6-2.6s each, 3 total.
- Ellipse draw-on ~4 frames; fade to chapter ~14 frames; shrink-into-frame
  ~13 frames; dim-and-shrink ~6 frames; list items ~6 frames each,
  ~0.6-0.8s apart.
- Background colour flip: 1 frame.
- Longest caption-free stretch: ~6.1s (11.34-17.45).

## Audio / sound design

- On-camera VO only as far as the data shows; 80 onsets spread across the
  whole reel (~1.8/s), consistent with speech syllables plus possible pop
  SFX (not verified by listening).
- Some onsets line up with edit events: 1.93 (punch-in cut 1.94), 5.80
  (chapter fade), 17.80 (red flip 17.82), 20.33 (card 2), 30.20 (card 3),
  32.80 (return cut), 36.77 (dim-and-shrink), 37.73 / 38.37 / 39.70 /
  40.43 (list items).

## Step-by-step recreation plan

1. Get the raw take and finish the edit as normal (vertical, 30fps).
2. Grade or key the background to deep purple; prepare a dark red
   alternate for one emotional keyword.
3. Captions: pick one hero word per phrase; set big + glow, helper words
   tiny; time to words.
4. Add 2 off-centre punch-ins on the hook and the emotional peak, with the
   hero word in the empty side.
5. Chapter cards for each numbered point (giant faint numeral, glowing
   diamond icon, short label); carry an icon into the first one.
6. Add one framed "viewfinder" beat and one dimmed list beat for the
   effect names.
7. Wrap: white page, B&W raw in a small "Before" panel behind, final edit
   in a big "After" panel in front, name + "DM me" line underneath.
8. QA: both panels in sync; captions readable at the panel's reduced size
   (the After panel is only ~60% of frame width).

## Which skills in this repo apply

- `captions` - hero-word sizing and colour per phrase.
- `kinetic-typography` - ellipse draw-on, pill list build.
- `motion-graphics` - chapter cards, frame shrink, wrapper layout.
- `colour-theory` - purple base with a one-frame red mood flip.
- `edit-planning` - punch-in sides, chapter structure.
- `audio-sync` - card and list timing on onsets/word stamps.
- `reference-deconstruction` - detector misses cuts inside a static
  wrapper; crop before scene detection.
- `qa-and-delivery` - showreel/before-after wrapper as a deliverable.

## Frame-stepped measurements (2026-12-01, 29.97fps reel, 30fps extraction)

Constant wrapper (1080x1920): deep purple background, Before/After phone
mockups side by side (Before = desaturated smaller, tilted left; After =
full colour, larger), "TAHRIMA" + "DM me if you need an editor" footer
static on every frame (whole reel - a persistent CTA, not just an end
card).

Beats from the 24-point survey (frame = first seen; survey step 56f):
- f0-112 Before/After talking-head compare
- f168 neon-sign insert "nothing like what I see on Instagram" (cyan/pink
  neon tubes on the purple wall)
- f224-336 first question-mark segment: big outlined "?" with "lack of
  direction" label; "you need to know exactly" caption; "SCENE" neon pill
  sticker with sparkle graphics
- f560 red-flash frame (single-frame red wash over the After phone)
- f616 second "?" segment: "bad design"
- f1008 third "?" segment: "poor post production"
- f1176 effects tag list: "vignette / blurs / aberration" as stacked
  outlined pill labels
- keyword captions on the speaker: white bold sans 1-2 words lower third
  ("that look", "and", "exposure", "just"), static holds, hard swaps
Structure: mistake segments are marked by the recurring outlined "?"
motif + label; each is one continuous shot, no letter builds observed.
