# Study: barsolmedia - "Nobody cares about your logo, they care about proof" agency ad

- Reel: https://www.instagram.com/barsolmedia/reel/DcbdZShTGoZ/
- Format: 720x1280 @ 30fps (869 frames)
- Duration: 28.97s (talking-head content to ~24.0s, then a ~5s animated
  logo end card)
- Cuts: 9 scene-cut detections in `cuts.txt` (0.07 ... 14.90). A fresh
  ffmpeg `scdet` pass (threshold 8) adds 1.80, 4.53, 5.60, 6.10, 11.47,
  23.13; native strips show two more the detectors missed: 17.93 (museum ->
  close-up) and ~24.0 (dissolve into the end card). Counted: ~17 shots
  (estimate), several of them 1-3 frame flash elements.
- Audio: 33 onsets in `/workspace/work/aud/barsolmedia_DcbdZShTGoZ.json`
  (BPM estimate 45 - unreliable). Per-second RMS (my ffmpeg astats pass)
  -13 to -19 dB through 0-23s, -22 to -25 dB on the end card, -52 dB at
  28s. Not listened to.
- Speech: transcribed for this study with analyze_video ->
  `/workspace/web/downloads/DcbdZShTGoZ.en.srt` (English, 76 words,
  0.03-24.3s).
- Sampling: all 5 contact sheets (4fps) viewed; native-fps strips at
  0.0-0.6, 1.0-1.6, 3.5-4.1, 4.35-4.95, 5.3-5.9, 7.0-7.6, 9.45-10.05,
  11.4-12.0, 13.0-13.6, 14.7-15.3, 17.7-18.3, 19.2-19.8, 23.0-23.6,
  23.9-24.5, 26.0-26.6. Colours sampled with PIL.

## What it is

A video agency's own ad, delivered by a woman sitting in a warm studio
(orange armchair, red/orange leaf-pattern wallpaper panels, dark walls with
a slatted-light pattern). The script is a contrarian one-liner pitch: "Hold
your hand while I say this. Nobody cares about your logo. They care about
the proof..." ending "We turn what you already do into proof. We are Bar
Soul Media." Every line gets its own designed treatment: text on spirals
and arcs tracked into the scene, a tracking-box UI on "logo", a flying
paper document, a torn red page revealing a $100 bill, face-fragment
collage tiles, an AI-generated gallery with a sunglasses Mona Lisa holding
cash, a neon logo outline behind her head, and a bouncing-dot logo end
card.

Hook (0-1.8s): frame 1 is her silhouette filled solid red with white
"???" in the head (2 frames), then a white glowing silhouette (3 frames),
then the shot; "I'm gonna hold your hand when I say" wraps round her on a
spiral, the shot drops to black-and-white and "this" lands in red with a
red arc stroke sweeping across.

Speech (transcript, verbatim): "Hold your hand while I say this. Nobody
cares about your logo. They care about the proof. Companies spend 10 grand
on a rebrand, but not enough showing you what they actually do. Your
clients buy evidence that you're real, that you deliver and that people
can trust you. Most brands don't need more posts. They need proof filmed
properly and shown consistently. We turn what you already do into proof.
We are Bar Soul Media." (On-screen captions read "I'm gonna hold your hand
when I say this" and "ten grand on a REBRAND".)

## Timeline breakdown

| Time (s) | On screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-0.07 | Her silhouette filled solid dark red, white "???" inside the head, white "!!" scratch marks above | Matte-fill flash (2 frames) | Hand-drawn white marks | Onset 0.10 |
| 0.07-0.17 | Same silhouette pure white with a soft glow halo | Glow-matte flash (3 frames) | - | - |
| 0.17-1.00 | Medium shot, warm studio; "!!" marks stay above her head | Shot | "I'm" red bold, "gonna" white, "hold your" letters write along a spiral path round her body | - |
| 1.00-1.80 | Same shot graded black-and-white | Grade switch on the punch word | "say" glowing white rotated near the bottom, "when I" small on the curve, "this" red heavy, rotated; red arc stroke sweeps across (1.43-1.57) | Onset 1.87 |
| 1.80-3.23 | Close-up | Cut | "Nobody cares" on an arc; "about your logo" with a red dashed selection box round "logo" and a small red tracking dot on her arm | - |
| 3.23-3.50 | Wide shot | Cut | "They care about" stacked ("care" red) | - |
| 3.50-3.90 | Black bars close in from top and bottom until the image is a thin horizontal band (~12 frames); a white printed document ("PROOF" red stamp, "ROCKET LAWYER" small) flies in front, rotating in 3D; warm light leak bottom-left | Letterbox squeeze + 3D paper fly-through (native-checked) | Captions squeezed with the frame | - |
| 3.90-4.43 | Letterbox band holds, paper close to lens | Hold | - | - |
| 4.43-4.50 | 2 frames red glowing silhouette, 1 frame white glowing silhouette (wide-shot pose) | Silhouette flash as transition (native-checked) | - | Onset 4.60 |
| 4.53-5.60 | Wide shot | Cut | "Companies spend" letters write along a large circle that runs off-frame and back in upside-down at the bottom ("Companies" red, "spend" white) | Onsets 4.80, 5.47 |
| 5.60-5.63 | 1 frame macro of a $100 bill, blurred | Flash frame | - | - |
| 5.63-7.13 | Blurred bills slide off revealing a red page; torn-paper rip opens across the middle showing a $100 bill strip; blurred bill corners in the foreground | Whip + torn-paper reveal | "ten" -> "ten grand" white bold, outlined "10,000" red behind; "on a" small; "REBRAND" red condensed with 3D extrusion | Onsets 6.53, 6.63 |
| 7.13-9.53 | Close-up (soft focus); rectangular crops of her own face (eye, mouth, hairline) pop in as tiles around her, each scaling up from small in ~4-6 frames, staggered | Face-fragment collage (native-checked) | "none on showing what they actually do!!": white sans, "on" serif italic, "actually" thin script, "do!!" red bold; text runs off the left edge | Onsets 7.13-8.57 |
| 9.53-11.43 | Over-shoulder B-roll: hands typing on a laptop, cool blue/teal | Cut to B-roll | "Your clients" small white, rising in; then a red condensed keyword with extrusion (not legible at sampling size; the spoken word is "evidence") | Onsets 9.57, 9.87, 10.50 |
| 11.43-11.47 | White paper shape flies across the bottom | Paper transition | - | - |
| 11.47-13.17 | Medium-close, she gestures | Cut | "that" white, "you're" script, "real" red bold; then "that you deliver" ("deliver" red) | Onsets 11.53, 11.83, 12.40, 12.50 |
| 13.17-14.83 | Wide behind-the-scenes shot past blurred foreground gear (blue/black bokeh), shown as a rounded card that shrinks to ~80% in ~4-5 frames on a dark red gradient; halftone dot texture on the card; small monogram at the card's bottom; faint huge "BARSOL MEDIA" in dark red at the bottom of the background | Frame-in-frame card + halftone (native-checked) | "and" white, "that" script writing on, "people" red text in a white highlight box, "can" white, "TRUST" white condensed, "you" red script | - |
| 14.83-14.90 | Card smears upward | 2-frame vertical motion-blur whip | - | - |
| 14.90-17.93 | AI-generated museum corridor, heavily defocused, slow push toward a Mona Lisa that wears black sunglasses and holds a fan of cash; focus resolves as the camera arrives | Generated B-roll + dolly push + rack focus | "Most" white fades in, "BRANDS" red rises; "don't need more POSTS" on an arc with red confetti; "They need" (script "They" + white "need") and "PROOF" huge red condensed with white outline and extrusion | Quiet stretch (no onsets 12.5-18.0) |
| 17.93-19.20 | Hard cut to a tilted low-angle close-up, soft for ~5 frames then sharp | Cut + focus pull | "filmed" white bold, "properly" red bold | Onset 18.00 |
| 19.20-19.50 | Fast zoom-out to a medium shot in ~10 frames; the captions shrink and move with the image (stuck to the scene) | Punch-out with scene-locked text (native-checked) | - | Onset 19.20, 19.40 |
| 19.50-20.50 | Medium shot | Hold | "and" white glow, "shown" script, "consistently" red | - |
| 20.50-23.13 | Wider medium shot | Shot (no detected cut) | "We turn what you already do into proof" on a large rotating ring/spiral round her; "already", "proof" red | Onsets 20.60-22.03 |
| 23.00-23.13 | Defocus blur-out | Blur transition | - | - |
| 23.13-23.93 | Close portrait, warm rim light; a thick white neon outline of the agency monogram draws on behind her head (~6 frames), then glows brighter and scales up slowly; a small white light dot sits in her open palm | Roto'd subject in front of a draw-on neon logo (native-checked) | - | Onset 23.20 |
| 23.93-24.07 | Dark blobs eat the frame to black in ~5 frames, leaving only the glowing dot | Ink/dark-blob wipe | - | - |
| 24.07-26.30 | Black; the white dot bounces across the frame; then "BARSOL MEDIA" white wordmark (soft glow) with two white dots and a red dot bouncing beneath | Bouncing-dot logo animation | Condensed white wordmark | RMS -22 to -25 dB |
| 26.30-26.57 | Composition jumps/reframes; the red dot stretches up into the red/cream monogram above the wordmark; contact lines type on with the dots as bullets: info@barsolmedia.com, www.barsolmedia.com | Dot-to-logo morph | Small white sans contact lines | - |
| 26.57-28.97 | Lockup hold | Hold, fade | - | RMS -32 dB at 27s, -52 dB at 28s |

## Techniques observed

### 1. Silhouette matte flashes (open and transition)
Where: 0.00-0.17 (red fill + "???" 2f, white glow 3f), 4.43-4.50 (red 2f,
white 1f).
How (AE): duplicate the footage, use its roto matte as a track matte for a
solid (red, then white) and add Glow; "???" and "!!" are hand-drawn
strokes. CapCut: "Remove background" -> copy layer -> "Fill" colour +
"Glow", trimmed to 2-3 frames.
How (repo pipeline): per-frame person matte -> `silhouette_flash(colour,
frames, glow)` generated transition (`deterministic-render`).

### 2. Text on spirals and rings, locked to the scene
Where: 0.17-1.8 (spiral round her), 4.53-5.6 (circle running off-frame
and back upside-down), 15-17.9 (arc), 20.5-23.1 (rotating ring), and
19.2-19.5 where captions shrink with the zoom-out.
How (AE): text on a circular mask path, Path Options "First Margin"
animated so letters write along the path; parent the text to a tracked
null (or put it inside the footage precomp) so camera moves carry it.
Pipeline: `kinetic-typography` `path=circle|spiral` with `reveal=per_letter`;
render text into the footage plane before any scale/zoom so it moves with
the image.

### 3. Grade switch on the punch word
Where: 1.00-1.80, colour -> black-and-white for "say this", red text the
only colour.
How: Tint/Hue-Sat to 0 saturation on an adjustment layer for the phrase.
Pipeline: `colour-theory` grade track keyed to word timestamps.

### 4. UI tracking marks on a word
Where: 1.80-3.23, red dashed selection box round "logo", red tracking dot on
her arm.
How (AE): dashed rectangle stroke + a small red circle attached to a
tracked point. Pipeline: `motion-graphics` `track_box(word)` overlay.

### 5. Letterbox squeeze with a 3D prop flying past
Where: 3.50-4.43, bars close in ~12 frames; a printed "PROOF" document
rotates past the lens.
How (AE): two black solids animating in from top/bottom (or a mask on the
footage), 3D paper layer with curved (CC Page Turn / Bend It) geometry and
motion blur. Pipeline: `letterbox(target_ratio, frames)` + a prop layer
with a 3D path.

### 6. Torn-paper reveal on a colour page
Where: 5.63-7.13, red page, rip opens over a $100 bill, "REBRAND" red
extruded.
How (AE): torn-paper PNG pairs on a solid, animate apart; extruded text
via repeated offset copies or Cinema 4D renderer. Pipeline:
torn-edge reveal with `motion-graphics` plates; `kinetic-typography` faux extrusion.

### 7. Face-fragment collage tiles
Where: 7.13-9.53, crops of her own eye/mouth/hairline as tiles around her.
How (AE): duplicate footage, rectangular masks on features, scale each tile
from ~20% to 100% with overshoot, stagger ~3-4 frames. Pipeline:
`motion-graphics` `fragment_tiles(rects, stagger)` reading face landmarks.

### 8. Mixed-font caption phrases
Where: throughout: white rounded sans + red heavy condensed (with
extrusion and white outline on hero words) + thin script + serif italic in
one phrase; highlight box on "people".
How: assign a style per word in the caption spec. Pipeline: `captions`
per-word style tokens (`sans`, `condensed_red_extrude`, `script`,
`serif_italic`, `boxed`).

### 9. Frame-in-frame card with halftone
Where: 13.17-14.83, the BTS shot shrinks into a rounded card on a red
gradient, halftone dots, monogram at the bottom.
How (AE): scale the footage precomp to ~80% with rounded mask, CC Ball
Action / halftone pattern overlay at low opacity. Pipeline:
`motion-graphics` card + halftone shader.

### 10. Generated surreal B-roll
Where: 14.90-17.93, AI gallery with a sunglasses Mona Lisa holding cash,
pushed into with a rack focus.
How: image/video model, then a slow push + focus pull in the edit.
Pipeline: `asset-sourcing` (generated plate) + camera push.

### 11. Neon logo behind a roto'd subject + dot logo end card
Where: 23.13-23.93 (draw-on neon monogram behind her head), 23.93-28.97
(dark-blob wipe, bouncing dot, wordmark, dot-to-monogram morph, contacts).
How (AE): roto her, place a stroked logo path behind with Trim Paths
draw-on + Glow; end card dots with bounce expressions. Pipeline:
`motion-graphics` logo-reveal component with `behind_subject` matte.

## Typography & colour

- Base captions: rounded geometric sans (look-alike: Poppins SemiBold /
  Gilroy), white with a faint glow.
- Hero words: heavy condensed (look-alike: Bebas Neue / Anton) in red with
  a white outline and faux 3D extrusion ("REBRAND", "PROOF", "BRANDS").
- Accent words: thin handwritten script ("actually", "you're", "that",
  "you", "They", "shown"); one serif italic ("on").
- End card: condensed white wordmark with soft glow; small sans contacts.
- Colours (PIL samples, estimates): silhouette/caption red #800808-#980808;
  torn page red #C81000 / #D01000 with darker #6D0800; card background red
  #881018; studio shadows #060607 / #211C1E; wall/skin mids #555150 /
  #AEACA8; gallery browns #33200B / #836643 / #BAA890; end card #000000.
- Grade: warm, slightly lifted shadows, red/orange set dressing so the red
  type sits inside the palette; one black-and-white phrase; laptop B-roll
  cooler (teal).

## Pacing numbers worth stealing

- ~17 shots in 28.97s (estimate, ~1.7s average), with 1-3 frame flash
  shots counted.
- Silhouette flashes: 2 + 3 frames (open), 2 + 1 frames (mid).
- Letterbox squeeze ~12 frames; card shrink ~4-5 frames; whip 2 frames;
  neon logo draw-on ~6 frames; dark-blob wipe ~5 frames; punch-out ~10
  frames.
- Face tiles: each ~4-6 frames to scale up, staggered ~3-4 frames.
- A new designed text treatment roughly every 1-2s of VO.
- End card ~4.9s.

## Audio / sound design

- VO-led; transcript 0.03-24.3s; level steady (-13 to -19 dB/s) under the
  talking part.
- Onsets cluster on edit events: 0.10 (silhouette open), 1.87 (cut 1.80),
  4.60 (silhouette flash 4.43-4.53), 6.53/6.63 (REBRAND page), 7.13
  (face-tile shot), 9.57 (laptop cut 9.53), 11.53 (cut 11.47), 18.00 (cut
  17.93), 19.20/19.40 (punch-out), 20.60 (ring text), 23.20 (neon logo).
  No onsets 12.5-18.0 (BTS card and museum push), so likely a softer
  stretch (not verified by listening).
- End card at -22 to -25 dB, then fade to -52 dB.

## Step-by-step recreation plan

1. Write a ~75-word contrarian pitch: shock line, "nobody cares about X",
   cost contrast, what clients actually buy, "most brands don't need X,
   they need Y", what we do, name.
2. Shoot one talking-head setup in a styled room with 3-4 framings (wide,
   medium, close, tilted close) plus 1-2 B-roll inserts (hands on laptop,
   BTS wide).
3. Roto the speaker for the whole take (silhouette flashes, neon logo
   behind, scene-locked text).
4. Open with red-fill + white-glow silhouette flashes (2f + 3f); spiral
   caption; B&W on the punch word.
5. Per line, pick one treatment: tracking box, letterbox + flying
   document, torn red page + extruded word, face tiles, frame-in-frame
   card with halftone, generated surreal B-roll.
6. Mixed-font captions throughout with red condensed hero words.
7. End: close portrait with neon logo draw-on behind, dark-blob wipe,
   bouncing-dot wordmark and contacts.
8. QA: red type contrast against the red set; scene-locked text survives
   the zoom-out; flash frames exactly 1-3 frames.

## Which skills in this repo apply

- `kinetic-typography` - spiral/ring path text, per-letter write-on,
  extrusion, mixed fonts.
- `captions` - per-word style tokens and hero-word logic.
- `motion-graphics` - tracking box, card frame, face tiles, neon logo
  reveal, bouncing-dot end card, torn-paper reveal, flying document.
- `colour-theory` - red palette matched to the set, one B&W phrase.
- `asset-sourcing` - generated museum plate.
- `edit-planning` - one treatment per line, beat sheet.
- `audio-sync` - flashes and cuts on onsets.
- `deterministic-render` - roto-driven flashes
  and scene-locked text on talking-head footage.
- `reference-deconstruction` - detectors missed the 17.93 cut and the end
  card dissolve; check at native fps.
- `qa-and-delivery` - flash frame counts, text legibility.

## Frame-stepped measurements (2026-12-01, 30fps extraction, 24-point survey sv_b22.jpg)

Caption vocabulary (cafe set, red wallpaper): scattered multi-word
compositions mixing red script, white script, red ultra-condensed heroes
and white serif italic, placed at several screen positions per beat
("gonna hold our ads" f36, "Nobody / about your logo / care / They"
f72-108, "they're real" f360, "filmed properly" f612-648). Not a centered
stack - each word hunts its own gap around the subject.

Display moments: giant red numerals "1,000 / 10,000" on a solid red card
(f216); "Most BRANDS" white sans + red hero over museum B-roll (f756);
big red outlined "?" fill (f684); laptop B-roll with red blocky
highlight text "Your clients" (f288-324); Mona Lisa museum insert with
white script "And need me" (f792).

End card (f792-828, ~1.2s+): black card, Barsol Media logo mark, email +
website microcopy under it. Held static to the end.
