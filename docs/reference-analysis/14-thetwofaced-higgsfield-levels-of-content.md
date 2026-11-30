# Study: thetwofaced_ - "levels to making content" Higgsfield AI ad (craft ladder -> "it was all AI" reveal)

- Reel: https://www.instagram.com/thetwofaced_/reel/Deefa7lIFAg/
- Format: 720x1280 @ 30fps (native vertical 9:16), 38.77s, 1163 frames
- Cuts: 9 detections at threshold 0.3: 7.40, 12.87, 17.73, 25.40, 26.20, 26.63, 27.33, 28.50,
  32.50s. Confirmed by eye at native fps, plus three section changes the detector missed: 11.13
  (match cut between two letterbox bands over black), 33.13 (match cut lawn -> green-screen
  room), 35.97-36.17 (page-edge wipe). Two more changes are in-shot, not cuts: 3.47-4.03
  (background dissolve under a held hand layer) and ~22.7 (whip pan inside one phone take).
  So ~13 sections, ~3.0s average (the earlier "9 cuts, avg ~3.9s" counted detector hits only).
- Audio: 70 RMS peaks, "60 BPM" (meaningless), from another editor's pass
  (`/workspace/work/editref_sub14/thetwofaced__Deefa7lIFAg.audio.json`). Loudest: 35.47
  (11.9k, the push into the book), 32.37 (11.7k, just before the 32.50 match cut), 7.50 (11.4k,
  just after the 7.40 cut), 29.00 (11.2k, end of the tilt-up whip), 22.80 (11.1k, the whip into
  selfie). Not listened to.
- Speech (`/workspace/web/downloads/Deefa7lIFAg.en.srt`, auto-transcript, two blocks
  0.13-36.93): "But unfortunately for you there are levels to making content. If you manually
  draw each frame by hand, you make an animation. Do a very similar thing with real life objects
  and you make a stop motion. If the subject is made out of clay, then it's a claymation. But if
  you made it on a PC, it's CGI. Except all of this was AI. No real props, zero hard work, no
  weird shoot setups, just straight prompts. But why would you believe me? I'm not even real. But
  in any case, AI is, and it makes me a better storyteller. With Hicksfield [Higgsfield], I can
  finally show you the places that I imagined. Make visuals that should have never existed with
  a film studio that barely does. So if you like telling stories like me," - transcript stops at
  36.93; the last ~1.8s of speech is not transcribed.
- Sampling: all 7 contact sheets viewed (4fps, 0-38.77s). Native-fps 18-frame strips viewed at
  0.30-0.87, 3.45-4.02, 7.20-7.77, 8.40-8.97, 10.90-11.47, 12.70-13.27, 15.35-15.92,
  17.50-18.07, 22.60-23.17, 24.40-24.97, 25.20-25.77, 26.55-27.12, 28.40-28.97, 32.30-32.87,
  33.00-33.57, 35.50-36.07, 35.90-36.47. Stills at 1.0, 2.5, 5.0, 9.2, 13.6, 16.8, 21.0, 22.2,
  26.0, 30.5, 37.6, 38.6s. Colours sampled from full-res frames (8-level quantised). Timings
  outside the strips are at 0.25s resolution. Prior notes from another editor were checked
  against the frames and corrected where they differed (noted inline).

## What it is

A creator-made sponsored ad for Higgsfield (AI video tool). The structure is a "levels" ladder:
each craft tier gets its own tactile, practical-looking scene - origami paper puppet, pencil
drawing on paper, a rope "stop motion", yellow clay, a Blender render - then the twist: "all of
this was AI". The second half shows behind-the-scenes phone footage (props in a plastic box, a
green-screen room, a masked narrator who says "I'm not even real"), cuts from real green-screen
plates to AI-generated overgrown worlds, and closes on a book-and-envelope loop back to the
opening props with the Higgsfield logo.

Hook (0-3.5s): top-down hands on a maroon book with ransom-note cut-out letters ("SECRETS OF
VIDEO EDITING"); the cover snaps open, an origami paper face pops up, and the frame crops down
to a thin letterbox band while the paper face grows out past the band's edges. Handwritten
words "There / are / Levels / to / making / content" appear one at a time under the band. The
pattern-break is the object escaping its frame.

## Timeline breakdown

| Time | What's on screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-0.37 | Top-down: two hands on a maroon leather book with ransom-note cut-out letters "SECRETS OF VIDEO EDITING"; ruler and pencil, warm lamp light on a wooden desk | Top-down practical shot | Cover letters are the title | Peaks 0.27, 0.33 |
| 0.37-0.47 | Cover flips open very fast; an origami paper form pops up from the page | Fast action (possibly sped up; estimate) | - | Peak 0.40 |
| 0.43-0.87 | Frame closes from top and bottom into a horizontal band; the paper form scales up and extends above and below the band over black | Crop-to-letterbox band + object breaking out of the band (roto). Looked like a crop, not a squash (prior note said "squeezes") | - | Peak 0.63 |
| 0.87-3.47 | Band (~rows 430-757 of 1280, ~26% height) showing the desk; origami envelope-fold "face" with folded paper lips and slit eyes sits over it, larger than the band | Letterbox band + break-out object held | Handwritten thin white words with soft glow, one at a time, centred below the band: "There", "are", "Levels", "to", "making", "content" | Peaks 1.10, 1.30, 1.43 |
| 3.47-4.03 | Two hands holding a lime-green pencil enter from lower right on top of everything; the black ground cross-fades to cream paper while the band and face fade out; the hands stay sharp throughout | Held-layer dissolve: roto'd hands persist, background dissolves under them (~17 frames) | - | Peak 3.97 |
| 4.03-~5.9 | Top-down on cream paper; the hand writes in pencil and small squiggles appear | Write-on synced to the hand | Pencil handwriting on the paper: "If you draw each frame by Hand" | Peaks 4.37, 4.57, 5.13 |
| ~5.9-7.40 | A glowing white circle on the paper holds hand-drawn wiggly worms radiating round a central squiggle, all re-drawn each frame | Hand-drawn boil animation inside a vignette circle (from sheets) | Handwriting stays above | Peaks 6.17, 6.80 |
| 7.40-8.53 | Hard cut: wooden desk with laptop and papers (one with the same squiggle drawn on it); a real rope coiled on paper rises and coils like a snake. At native fps the motion is smooth, not stepped | Cut; "stop motion" tier shown with continuous motion (consistent with the later "it was AI" reveal; not provable from frames) | - | Peaks 7.50, 7.63, 8.17 |
| 8.53-~9.0 | Frame closes top and bottom into a band (soft edges); the rope's knotted head rears up out of the top of the band | Crop band + break-out | Handwritten "Real life object" + curved arrow line writing on 8.73-8.97, white with glow | Peaks 8.50, 8.67 |
| ~9.0-11.13 | Band holds; rope sways; the band slides up to the top of frame while the rope extends down out of it to the bottom edge (~10.5-11.1) | Band move + break-out object | - | Peaks 9.13, 9.80 |
| 11.13-12.87 | New band (centred, dim room, cinema-like seats): two clasped hands with rope wrapped round the wrists, frayed end hanging out of the band; hands open to show a yellow clay ball | Match cut on the rope between two bands (missed by the detector; prior note "match cut to hands" confirmed) | Handwritten "If the Subject"; handwritten caps "CLAY" right | Peak 12.43 |
| 12.87-15.40 | Hard cut full frame: green cutting mat; a hand with rings presses the clay, which forms and grows into a snake (smooth motion); a person in a dark hoodie out of focus behind | Cut out of letterbox to full frame | Handwritten "Clay-mation" with a curved underline/arrow | Peaks 12.90, 13.43, 14.23-14.57 |
| 15.40-~17.0 | A thin glowing light-blue scan line sweeps along the snake from head to tail turning the yellow clay into a grey 3D render; at the same time the camera pulls back and Blender's UI appears around it (timeline bar ~15.53, header ~15.70): the shot was on a monitor | Scan-line material swap + pull-back reveal of screen-in-scene (~17+ frames) | - | Peak 15.33 |
| ~17.0-17.73 | Pull-back continues: monitor, white speaker, keyboard, notes; second monitor at right | Continuous pull-back | - | Peaks 17.00, 17.37, 17.67 |
| 17.73-~22.7 | Hard cut to phone-style footage (more saturated, screen moiré): a laptop screen showing the same desk picture as a card in an app canvas (avatar strip top, toolbar bottom); handheld pull back and pan down over an RGB keyboard to the desk: printed paper lips (replacement mouths) laid out, spray cans; pan on to a green-screen room and a clear plastic box holding the rope and paper worm cutouts | "Screen-in-screen" cut (prior note "zoom-out into app canvas" = this cut + handheld pull-back) then a BTS walk-through in one take | 3D-tracked text locked to surfaces: "ZERO" orange + "HARDWORK" white on a paper sheet/lamp (~20.75-21.5); "NO" orange + "SHOOT" white on the floor (~22.0) | Peaks 18.60, 19.33-19.77, 20.33-20.90, 21.43, 22.07 |
| ~22.7-23.0 | Whip pan within the same phone take, ending in a selfie framing | In-camera whip | - | Peak 22.80 |
| 23.0-25.40 | Selfie, handheld walking: person in a brown hoodie with lettering, face replaced by a flat blank peach oval. The hoodie and face texture swap: plain -> grey checkerboard (~24.0, from sheets) -> colourful pixel mosaic 24.567-24.867 (10 frames) -> Windows-style error-dialog print from 24.90 | Texture/pattern swaps on the garment (prior note said a one-frame swap at 24.567; it is a 10-frame pattern) | - | Peaks 23.77, 23.87, 24.90 |
| 25.40-26.20 | High-angle wide of the room: hooded person facing the green screen, phone in hand; lights, stands, monitor | Hard cut | "But" (25.60), "in any", "case" handwritten yellow with glow, placed on the wall | - |
| 26.20-26.63 | Feet: bare feet, dark trousers, standing on green cloth on a tiled floor | Hard cut | - | Peak 26.37 |
| 26.63-27.33 | Same framing, but the cloth is now moss and grass, the tiles stone, the background ruined/overgrown | Before/after hard cut on an identical frame (real plate -> AI restyle) | - | - |
| 27.33-28.50 | Back view: person walking into an overgrown ruined city (bridge, abandoned cars, tall grass) | Hard cut | - | Peak 27.70, 28.00 |
| 28.50-~29.0 | POV down at feet on an overgrown path; tilts up with heavy motion blur (28.70-28.97) | Cut + whip tilt | - | Peaks 28.73, 29.00 |
| ~29.0-~30.4 | Sunset overgrown garden, low sun, camera glides forward | Continuous move | - | Peak 29.77, 30.27 |
| ~30.4-32.50 | Camera tilts down to the path; a black leather notebook lies there; POV hand picks it up, bare feet below | Continuous move into an action | - | Peaks 31.23, 31.43, 31.87, 32.37 |
| 32.50-33.13 | Real lawn, same POV hand position, now holding the maroon ransom-note book from the opening | Match cut on hand/book position (AI -> real) | - | Peak 32.50, 32.77 |
| 33.13-35.50 | Green-screen room ceiling: the book is tossed up and hangs in the air; camera tilts down to reveal the room (lights, desk, green cloth) as the book swings toward the lens and opens | Match cut on the book (missed by the detector) | - | Peaks 33.03, 33.40, 33.57, 34.03, 34.23 |
| 35.50-35.97 | Push into the opening book; the fanned pages fill frame by ~35.77, defocused | Push-in to a "page" fill | - | Peak 35.47 (loudest) |
| 35.97-36.17 | A page edge sweeps diagonally across, revealing the next shot through a pointed gap that widens | Page-edge wipe (~6 frames) | - | Peak 36.13 |
| 36.17-~37.5 | Top-down: hooded person at a desk overgrown with moss and branches, hands on a sheet of paper; slow push-in | Top-down, slow push | - | - |
| ~37.5-38.77 | Close top-down: hands hold an origami envelope (same fold as the opening face) with a "Higgsfield" logo sticker and "GENJUTSU" printed below; held to the end, no separate end card | Hold | Logo: lime "Higgsfield" with squiggle mark; dark "GENJUTSU" wide caps | - |

## Techniques observed

### 1. Letterbox band with the subject breaking out of it
- Where: 0.43-3.47 (origami face), 8.53-11.13 (rope), 11.13-12.87 (rope end out of the hands
  band).
- What: the frame is cropped to a ~26%-height band on black; the hero object (roto'd) is drawn
  unclipped, so it pokes out above/below. The band itself also moves (slides to the top at
  ~10.5-11.1) to give the object room to extend.
- AE: footage precomp with an animated rectangle mask (or two black solids) for the band; a
  duplicate of the footage with Roto Brush on the object, unmasked, above it. CapCut: overlay
  copy with "Remove background"/custom mask over a cropped base clip. Repo: crop/pad the base
  to a band, composite the cached object matte on top without the band mask; animate band
  y/height by keyframe.

### 2. Held-layer dissolve (hands persist across a background change)
- Where: 3.47-4.03. The hands are on top for the whole transition while black + band dissolve
  to paper.
- AE: roto the hands in the incoming shot, place them above both shots, cross-dissolve only the
  layers below. Repo: per-shot fg matte; `xfade` on bg plates, fg composited over.

### 3. Handwritten write-ons and annotation arrows
- Where: pencil text on paper (4.0-7.4), "Real life object" + arrow (8.73-8.97),
  "Clay-mation" with underline (13.2+), "CLAY", "If the Subject".
- AE: handwriting font + Stroke effect / Trim Paths on traced strokes; Glow small. CapCut: text
  "Typewriter"/"Write" in-animation + Glow. Repo: SVG stroke paths with dashoffset animation;
  soft glow pass.

### 4. Scan-line material swap + pull back to reveal a monitor
- Where: 15.40-~17.7. A thin light-blue glowing line travels along the clay snake; behind it
  the snake is a grey render; simultaneously the camera pulls back so the shot becomes a
  Blender viewport on a desk monitor.
- AE: two versions of the shot (clay / grey render) with a Linear Wipe or a track-matte strip
  moving along a path; the line = thin solid with Glow; then scale the whole comp down into a
  screen-replacement corner-pin on the monitor plate while that plate dollies back.
  Repo: wipe mask driven along the snake axis, glowing line overlay, then `perspective`/corner
  pin into the monitor plate with a scale ramp.

### 5. Screen-in-screen hand-off to BTS footage
- Where: 17.73. The rendered desk image is now a card inside an app on a laptop, filmed with a
  phone; the take walks through the real props (paper lips, rope, worm cutouts).
- Build: export the hero still, display it in the app on a laptop, film it handheld; cut on the
  frame where it matches the previous shot's composition.

### 6. 3D camera-tracked text
- Where: ~20.75-22.0 ("ZERO HARDWORK" on a sheet/lamp, "NO SHOOT" on the floor).
- AE: 3D Camera Tracker -> text layers on track points, Drop Shadow. CapCut: "Tracking" on a
  text layer (2D only - perspective will not match). Repo: needs a tracked homography per frame
  (out-of-band tracker), then a `perspective` warp of the text plate.

### 7. Garment texture swaps
- Where: ~24.0-25.4. Hoodie and face texture change plain -> checker -> pixel mosaic (10
  frames) -> error-dialog print, on the "I'm not even real" line.
- AE: track/roto the garment, Mocha planar track or a garment matte with a texture layer set to
  Multiply/Overlay, swap textures on cuts. Generative: per-segment restyle. Repo: segmentation
  mask + texture plates switched by frame range.

### 8. Real plate -> AI restyle cuts and match cuts on action
- Where: 26.63 (same framing, green cloth -> moss/stone), 32.50 (AI path + black notebook ->
  real lawn + ransom-note book, same hand pose), 33.13 (lawn -> green-screen room on the book).
- Build: shoot the real plate locked or with a repeatable POV move; generate the restyle from
  that plate so framing matches 1:1; cut on an identical frame. Repo: `pair` the plates and
  verify alignment by frame difference before cutting.

### 9. Push into book + page-edge wipe
- Where: 35.50-36.17. Pages fill frame by 35.77; at 35.97 a page edge sweeps diagonally and the
  next shot shows through the gap, fully revealed by ~36.17.
- AE: roto the page edge (or use the page's luma as a track matte) to reveal the incoming layer
  below. Repo: animated polygon mask following the page edge, ~6 frames.

### 10. Bookend
- The opening origami envelope and maroon book return at the end (book 32.5-35.9, envelope with
  logo 37.5-38.77) - the logo is placed on a prop rather than an end card.

## Typography & colour

- Captions: thin monoline handwriting in white with a soft glow (look-alike: "Gloria
  Hallelujah" / "Indie Flower" / "Shadows Into Light"); small (~4-5% of frame height, estimate);
  one to three words at a time. Yellow version for "But in any case".
- Pencil handwriting on paper (grey graphite, real or a pencil brush).
- Tracked text: extra-bold wide grotesk caps (look-alike: "Archivo Black" / "Clash Display
  Bold"); "ZERO"/"NO" orange, "HARDWORK"/"SHOOT" white with drop shadow.
- Logo: "Higgsfield" lime with a squiggle mark; "GENJUTSU" dark wide caps.
- Colours (sampled, 8-level quantised, under a warm grade):
  - Tracked-text orange `#F8B000`.
  - Caption white reads `#C0C0C0`-`#D0D0D0` after anti-aliasing (likely pure white source).
  - Scan line light blue, sparse sample `#307098`-`#7080A8` (core likely brighter; estimate).
  - Logo lime as filmed `#C0B848` (warm light shifts it; the flat brand colour is greener -
    eyeballed). "GENJUTSU" dark brown-maroon (eyeballed, ~`#4A2A20`; the sample mixed with wood).
  - Paper under lamp: mean `#E2B46D` (5.0s). Opening desk frame mean `#A04E1B`.
- Grade: warm tungsten for every "craft" tier (orange/amber), phone-like neutral-saturated
  daylight for the BTS section, golden-hour green/amber for the AI worlds.

## Pacing numbers worth stealing

- ~13 sections in 38.77s (~3.0s average). First half (0-17.7) is 5 long sections (~3.5s) that
  each hold one tier; the reveal half is faster.
- Fast run 25.40-28.50: 0.80s, 0.43s, 0.70s, 1.17s (the before/after pair is 0.43 + 0.70s).
- Band close: ~10-13 frames (0.43-0.87); held-layer dissolve: ~17 frames; scan-line sweep:
  17+ frames; whip tilt: ~8 frames; page wipe: ~6 frames.
- Hoodie pattern holds: pixel mosaic 10 frames, others ~0.5s+.
- Captions: one word per ~0.25-0.4s in the opening "Levels" line (from sheets).

## Audio / sound design

- VO-led (the narrator is the masked/AI persona). The loudest peaks line up with physical
  transitions: 35.47 (push into book), 32.37-32.50 (book match cut), 7.50 (rope cut), 29.00
  (end of tilt-up whip), 22.80 (whip into selfie) - consistent with whoosh/impact SFX on
  transitions, not verified by ear.
- Dense small peaks 19.33-21.43 sit under the BTS walk-through ("No real props, zero hard
  work..."), probably VO syllables plus handling noise.

## Step-by-step recreation plan

1. Script the ladder: hook question -> 4 tiers (drawn, stop motion, clay, CGI), one line each ->
   twist ("all of this was AI") -> BTS proof -> "I'm not even real" -> brand line -> CTA.
2. Build real props for each tier (origami face, rope, clay, printed paper mouths, ransom-note
   book) - they are both the "fake" craft and the BTS proof.
3. Shoot tier plates top-down/desk under warm light; generate or animate each tier's motion.
4. Hook: book snaps open, origami pops, crop to a ~26%-height band, roto the object so it breaks
   out; handwritten one-word captions under the band.
5. Tier transitions: held-hands dissolve (anim tier), band + break-out + match cut on rope
   (stop motion), cut out to full frame (clay), scan-line swap + pull back to monitor (CGI).
6. Twist: screen-in-screen cut to phone BTS, walk the props, 3D-track "ZERO HARDWORK"/"NO
   SHOOT".
7. Masked narrator selfie with garment texture swaps on "I'm not even real".
8. Before/after cut (green cloth -> AI world) on an identical frame; AI world montage.
9. Return to real with a match cut on the book; toss it; push into pages; page-edge wipe.
10. Close on the envelope prop with the brand logo; no end card.
11. QA: verify every match cut by frame-diff overlay; check tracked text sliding; check the
    break-out roto edges against black.

## Which skills in this repo apply

- `reference-deconstruction`, `video-reverse-engineering` (detector misses band-to-band and
  match cuts; count by eye)
- `edit-planning` (tier ladder + reveal structure, prop list doubling as BTS)
- `motion-graphics` (letterbox band, scan-line wipe, page-edge wipe, screen replacement)
- `kinetic-typography` / `captions` (handwritten write-ons, tracked 3D text)
- `colour-theory` (warm craft tiers vs neutral BTS vs golden AI worlds)
- `audio-sync` (SFX on transitions), `asset-sourcing` (handwriting fonts, textures),
  `deterministic-render`, `qa-and-delivery`
