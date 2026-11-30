# Study: ara.editorr - "Signature vs Source" re-edit wrapper with kinetic captions

- Reel: https://www.instagram.com/ara.editorr/reel/DdpCoibIthe/
- Format: 720x1280 @ 30fps (as downloaded; likely a 1080x1920 upload), 23.77s, 713 frames
- Cuts: the full-frame scene detector (threshold 0.3) found only 2 cuts (0.067s, 0.167s) because the
  wrapper never changes. A second pass cropped to the inner "SIGNATURE" card (ffmpeg `scdet`,
  threshold 5) found inner shot changes at 0.07, 0.17, 1.80, 3.23, 4.43, 4.50, 5.60, 6.10, 7.13,
  9.53, 11.47, 13.17, 14.90, 17.93, 23.13s - about 12 real shots inside the card.
- Audio: 29 onsets, ~81.8 BPM estimate (rough onset-autocorrelation from `tools/audio_events.py`,
  not beat-tracked). Track is a voice-over (single speaker) over a quiet music bed.
- Speech (transcript via analyze_video, English): "I'm gonna hold your hand while I say this.
  Nobody cares about your logo, they care about the proof. Companies spend 10 grand on a rebrand
  but not enough showing you what they actually do. Your clients buy evidence that you're real,
  that you deliver and that people can trust you. Most brands don't need more posts, they need
  proof. Filmed properly and shown consistently, we turn what you already do into proof. We are
  Bar[sol]." (the transcript renders the last word as "Barth"; it is the Barsol agency sign-off)
- Sampling: contact sheets at 4fps (4 sheets, all viewed); cuts from native-fps scene detection;
  specific moments checked at native fps (0.0-0.6, 1.5-2.1, 3.4-4.0, 4.3-4.9, 5.3-6.2, 6.9-7.5,
  14.6-15.2, 22.9-23.8s).

## What it is

An editor's portfolio reel. The editor (ara.editorr / "Amirreza Amiri") takes an existing agency
ad (a Barsol Media talking-head spot) and shows **two versions playing in sync**: a small tilted
"SOURCE" card (the original) on the left and a large tilted "SIGNATURE" card (the editor's
re-edit) on the right, both floating on a dark red pinstriped backdrop. A permanent CTA at the
bottom reads "For your own version / "DM Me"".

Hook: frame 0 is a solid red silhouette of the speaker with "???" on her head, which flashes to a
glowing white silhouette (frames 2-4) and reveals the shot on frame 5 (0.167s) as the first words
start typing on. The viewer gets a "what is this?" pop plus an instant before/after comparison
format - the wrapper itself is the hook, because it reads as "watch how I improved this".

## Timeline breakdown

| Time | What's on screen (inside SIGNATURE card) | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-0.07 | Speaker as flat red (#c00000-ish) silhouette, white "???" on head, white "///" spark marks above | Silhouette matte hook frame (2 frames) | "???" white heavy sans | VO starts ~0.13s (onset 0.133) |
| 0.07-0.17 | Same pose as glowing white silhouette with soft bloom | White matte flash (3 frames) | - | - |
| 0.17-1.80 | Medium shot, speaker leaning in; at ~1.0s grade snaps to B&W | Cut-in from flash; mid-shot colour-to-B&W switch on "say this" | Words type on letter by letter ("I'm" red, "gonna hold your" white, "hand" red) along a diagonal/curved path; at ~1.0s words flip to rotated/upside-down ("say" mirrored, "this" red rotated) | - |
| 1.50-1.80 | B&W shot, a red brush stroke swipes across the head | Red brush-stroke wipe (~8 frames) leads into the cut | - | onset 1.9 |
| 1.80-3.23 | Tight, shallow-DOF close-up, warm colour | Hard cut on stroke exit; red dot/bracket markers animate on (camera-viewfinder corner ticks) | "Nobody cares" red small arched; "about your logo" white, "logo" boxed by red corner brackets | onset 3.33 |
| 3.23-3.70 | Wide shot in chair; white paper sheets (rebrand print) fly through frame | Hard cut; composited flying paper elements | "They" big white, "care" red, "about" small white - stacked, mixed sizes | - |
| 3.70-4.40 | Card content squashes into a horizontal letterbox strip over black; paper with logo "PROOF" floats in foreground | Vertical mask collapse (frame-in-frame letterbox, ~6 frames to close) | Text slides down and out with the image | onsets 4.67-4.87 cluster |
| 4.43-4.53 | Red silhouette flash (2 frames) then white glow silhouette (1 frame) | Silhouette flash transition (repeat of the hook) | - | - |
| 4.53-5.60 | Wide shot, speaker seated | Hard cut after flash | "Companies" red, typed on along an arc that wraps around her; "spend" white vertical | onset 5.23, 5.53 |
| 5.60-6.10 | Extreme close-up of dollar bills, then a red field with "ten" sliding in | Insert B-roll + red colour-block takeover (~1 frame cut to red) | "ten" white rounded sans slides in from left (~8 frames) | - |
| 6.10-7.13 | Red block "torn" open to reveal a strip of dollar bills; "10,000" red outline numerals behind | Torn-paper reveal (paper tear shape animates ~6 frames) | "ten grand" stacked white, "10,000" red outline behind, "on a REBRAND" (REBRAND in red condensed blocky type) | onsets 6.6, 6.73 |
| 7.13-9.53 | Soft close-up of speaker's face; small rectangular cut-outs of her own eyes/mouth pop in around the frame | Hard cut; "face collage" - cropped duplicate tiles of the same shot scale in one by one (~2 frames each) | "none on showing you what they actually do!!" - mixed white sans, white script ("on", "actually"), red bold ("you", "do!!") | onsets 7.3, 7.53 |
| 9.53-11.47 | Over-shoulder hands typing on laptop | Hard cut, B-roll | "Your clients" white script/sans pair + red block word, small, tucked near screen | onsets 9.63, 9.9, 10.53 |
| 11.47-13.17 | Wide shot speaker talking, warm room | Hard cut | "that you're real" (white italic + red bold), "that you deliver" ("deliver" red) | onsets 11.57-12.53 |
| 13.17-14.90 | Darker shot, speaker at desk holding head; image inset inside a second dark rounded frame (picture-in-picture inside the card) | Hard cut; inner frame + red light leak top-left | "and that people can trust you" - "people" white on red box, "that" script, "TRUST" red condensed big | - |
| 14.83-14.90 | Text and image smear sideways | Directional motion-blur whip (2-3 frames) | Text blurs with the frame | - |
| 14.90-17.93 | Blurred museum corridor (Louvre-style), Mona Lisa in frame; camera pushes in, blur pulls to sharp; Mona Lisa wears sunglasses and holds cash | Hard cut to AI/stock-style B-roll gag, rack-focus push-in | "Most BRANDS" (BRANDS red condensed), "don't need more posts" white script curving, then "need PROOF" with PROOF giant red condensed | (music only) |
| 17.93-19.50 | Speaker MCU, room background | Hard cut | "filmed properly" ("properly" red bold) | onset 18.03 |
| 19.50-20.50 | Same, slightly wider | Text re-layout (no cut) | "and shown consistently" (script + red bold) | onsets 19.23, 19.5 |
| 20.50-23.13 | Same shot | Words placed on a big circular path around the speaker; text glows (white bloom) | "We turn what you already do into proof" - "We" huge red rotated, "turn/what/you/do/into" white on a circle, "already" + "proof" red | onset cluster 20.6-22.1 |
| 23.13-23.77 | Close shot; Barsol "B"-style logo outline draws on behind her | Hard cut; logo stroke draw-on (~10 frames); whole frame fades to black over ~0.4s (23.40-23.73) | - | VO "We are Barsol" |

Wrapper elements (constant, whole reel): background dark red gradient with fine vertical
pinstripes and a darker vignette; "Amirreza Amiri" name top-left; huge outlined italic "ARA"
behind the cards; "SOURCE" and "SIGNATURE" pill labels; bottom CTA with thin horizontal rules
running to the frame edges.

## Techniques observed

### 1. Dual-card "Source vs Signature" wrapper
- Where: entire reel.
- What: two rounded-corner cards, each with a slight 3D tilt (right edge further away), drop
  shadow, playing the original and the re-edit in sync. Signature card about 59% of frame width
  (x≈268-690, y≈200-960 on 720x1280); source card about 28% width (x≈65-265, y≈432-885),
  partly tucked behind it.
- After Effects: precomp each version, apply CC Power Pin or make 3D layers with Y-rotation
  ~-8 to -12°, rounded rectangle mask (radius ~16px at 720w), Drop Shadow (black, 60%, softness
  ~40). Labels as shape-layer pills parented to each card.
- CapCut / Premiere: overlay track with Mask -> Rectangle (round corners), Basic 3D or Transform
  with perspective; CapCut "3D" animation preset can fake the tilt.
- This repo: compose in `deterministic-render` as a fixed template - background plate + two
  video layers with a perspective transform (ffmpeg `perspective` filter or a Remotion
  `transform: perspective(...) rotateY(...)`), rounded mask, shadow. Keep both video layers
  driven from the same timeline offset so they stay frame-locked. This is the same family as the
  showreel wrapper in study 04 (yunsan), see `motion-graphics`.

### 2. Silhouette flash transition (red matte -> white glow matte)
- Where: 0.00-0.17 (hook) and 4.43-4.53 (mid-reel scene change).
- What: the subject's roto silhouette filled flat red for 2 frames, then filled white with a soft
  outer glow for 1-3 frames, then a hard cut to the next shot.
- After Effects: Roto Brush the subject (or use the alpha from a person-segmentation pass), Fill
  effect red, next frames Fill white + Glow (radius ~60, intensity ~2) and a light leak. CapCut:
  "Remove background" on a freeze frame, colour-fill it, stack 2-3 frames.
- Repo: run person segmentation once on the frame before the cut, export the matte, and render
  two flat-colour frames + one bloomed white frame as a 3-5 frame transition clip. Budget: 2f red +
  1-3f white at 30fps.

### 3. Path-typed kinetic captions (arc, circle, rotated words)
- Where: throughout - most clearly 0.2-1.8 (diagonal, then rotated/upside-down), 4.5-5.6
  ("Companies" arcing around the subject), 20.5-23.1 (words on a big circle around her).
- What: each word appears letter by letter (typewriter, ~1 letter per frame) and is laid out on a
  curve that wraps around the speaker instead of in a flat line. Words keep their spoken order but
  orientation changes per word.
- After Effects: Text layer -> Path Options with a circular/arc mask path, animate a Range
  Selector (Opacity 0->100, based on characters) for the type-on, plus a Wiggly/scale overshoot
  per character. CapCut: "Curve" text and the "Typewriter" in-animation, one text layer per word.
- Repo: `captions` skill for word timing (from the transcript word timestamps), then
  `kinetic-typography` for layout - place glyphs along a parametric curve (circle centred on the
  subject's face box, radius ~0.35 x frame height) and reveal one glyph per frame.

### 4. Two-colour, three-style word emphasis
- Where: every caption.
- What: base words white rounded geometric sans; emphasis words red bold (sometimes condensed
  all-caps blocks like REBRAND, TRUST, PROOF); connector words in a white script/italic serif
  ("on", "that", "actually", "don't"). Size jumps 2-4x between neighbours.
- Build: a 3-entry style table (base / emphasis / script) and tag words in the script. Same idea
  as study 02's red italic emphasis, pushed further.

### 5. Colour-block takeover + torn-paper reveal
- Where: 5.60-7.13 ("ten grand on a rebrand").
- What: frame floods to solid deep red with a soft out-of-focus bill in the corner; a white
  torn-paper edge appears (~6 frames) and opens a horizontal strip showing dollar bills; outline
  "10,000" numerals sit behind the white words.
- AE: torn paper PNG/alpha sequence as a track matte over a money B-roll layer; red solid
  underneath. CapCut: "Paper tear" overlay pack + mask. Repo: pre-rendered alpha torn-edge plate
  (sourced per `asset-sourcing`) used as a luma matte in the compositor.

### 6. Face-collage pop tiles
- Where: 7.13-9.53.
- What: small rectangular crops of the speaker's own eyes and mouth (taken from the same shot)
  pop in one at a time around the frame, each with a thin hard edge, building a collage over
  ~10 frames.
- AE: duplicate the clip 4-5 times, rectangle mask each to a feature, offset position/scale,
  stagger in-points 2 frames, scale 0->100 with overshoot. Repo: `motion-graphics` card cascade
  with crops of the same source (ffmpeg `crop` + overlay with per-tile enable times).

### 7. Letterbox collapse / frame-in-frame
- Where: 3.70-4.40 (card content squashes into a thin horizontal strip over black) and
  13.17-14.90 (shot sits inside a second rounded dark frame inside the card).
- AE: animate a rectangle mask's top and bottom edges toward centre with Easy Ease out; or scale Y
  of a precomp. Repo: animated crop/pad, 6 frames to close.

### 8. Directional whip blur
- Where: 14.83-14.90 (2-3 frames), into the museum shot.
- AE: Transform position jump + Directional Blur or "Motion Tile + Directional Blur" whip preset.
  CapCut: "Blur" / "Swipe" transitions at 0.1s. Repo: ffmpeg `tblend` or horizontal box blur ramp
  on the last 3 frames of the outgoing shot.

### 9. B&W snap for a beat
- Where: ~1.0-1.80 ("while I say this"). Grade flips to monochrome mid-shot while a red brush
  stroke wipes across. AE: Tint/Black & White keyed at a frame. Repo: `hue=s=0` enabled for a
  time window.

### 10. Logo stroke draw-on + fade to black outro
- Where: 23.13-23.77. White outline logo strokes draw on behind the subject over ~10 frames,
  then the whole frame (wrapper included) fades to black over ~0.4s. AE: Trim Paths on the logo
  shape; Repo: SVG stroke-dashoffset animation in a Remotion layer.

## Typography & colour

- Base caption font: rounded geometric sans, medium/semibold (look-alike: Poppins SemiBold or
  Gilroy). Emphasis: same family heavy, plus a condensed blocky all-caps display for punch words
  (look-alike: Bebas Neue / Anton). Script accent: casual handwritten italic (look-alike:
  "Hello Paris" style or Great Vibes). All estimates from 720p frames.
- Caption sizes: base words ~5-7% of frame height on the inner card; punch words (PROOF, We,
  TRUST) up to ~12-15% of card height.
- Wrapper type: "Amirreza Amiri" bold sans ~3% frame height; "SIGNATURE"/"SOURCE" small caps in
  dark pill with a red sparkle/asterisk icon; CTA "For your own version" light sans ~2.3%, ""DM
  Me"" bold italic ~4.5%; big background "ARA" outlined italic condensed, dark red stroke.
- Colours (sampled, estimates): background #4e0e05 (top) to #210502 (bottom), pinstripe band
  slightly lighter; accent red ~#c8102e-#e01020 (captions/blocks, not sampled precisely); white
  text #ffffff with soft glow on the final section.
- Grade: warm, slightly lifted blacks, shallow depth of field, light bloom; red/orange room decor
  matches the red brand palette, so the whole frame stays inside red/white/neutral.

## Pacing numbers worth stealing

- Inner shots: ~12 in 23.77s -> average shot ~1.9s; shortest ~0.5s (5.60-6.10 money insert),
  longest ~3.0s (14.9-17.9 museum gag).
- Hook: first readable image by frame 5 (0.167s); first words by frame 6.
- Silhouette flash: 2 frames red + 1-3 frames white.
- Letterbox collapse: ~6 frames; whip blur: 2-3 frames; torn-paper open: ~6 frames.
- Type-on speed: ~1 letter per frame (estimate from native frames), so a 5-letter word lands
  in ~5 frames, tracking the voice.
- Outro: logo draw-on ~10 frames, fade to black ~12 frames.

## Audio / sound design

- Single female VO carries the timing; music bed quiet, no obvious hard drops. Onset clusters
  (4.67-4.87, 6.6-7.5, 20.6-22.1) line up with caption-dense passages, so most "onsets" are
  speech syllables, not SFX - not separately verified by listening.
- No obvious whoosh/impact on the flash transitions could be confirmed from the onset list
  alone; mark as unknown. In a recreation, a short whoosh on 4.43 and a paper rustle on 6.10 would
  be the natural additions.

## Step-by-step recreation plan

1. Build the wrapper plate once (1080x1920): red gradient #4e0e05 -> #210502, vertical pinstripes
   at ~6px spacing and 6-8% opacity, vignette; name text, outlined background initials, CTA with
   rules.
2. Get the original clip (SOURCE) and your re-edit (SIGNATURE) on the same timeline length.
3. Place SIGNATURE at ~59% width, right side, rotateY ~-10°, rounded radius ~24px at 1080w,
   drop shadow; SOURCE at ~28% width, left, behind it, same tilt. Add the pill labels.
4. Inside the re-edit: transcribe, get word timestamps, tag each word base / emphasis / script.
5. Lay captions on arcs/circles around the subject's face box; type-on 1 glyph per frame;
   emphasis words red bold or condensed caps.
6. Cut every ~1.5-2.5s on sentence boundaries; use the silhouette flash (2f red + 1-3f white) at
   the opening and once mid-reel.
7. Add one B-roll gag per idea: money close-up + red block + torn-paper reveal for the price
   line; a surreal "proof" image for the punchline.
8. Use a 2-3 frame whip blur into the gag shot; a 6-frame letterbox collapse for one exit.
9. Close with logo stroke draw-on and a ~0.4s fade to black of the whole composition.
10. QA side by side against the reference (`tools/side_by_side.sh`) and check the type is legible
    at phone size even inside the 59%-width card.

## Which skills in this repo apply

- `reference-deconstruction` (this study), `video-reverse-engineering` (the cropped-region
  scene detection trick was needed here because the wrapper hides inner cuts)
- `motion-graphics` (dual-card wrapper, face-collage tiles, torn-paper reveal, logo draw-on)
- `kinetic-typography` (path-typed words, three-style type system)
- `captions` (word timing from transcript)
- `colour-theory` (single red accent on red/neutral world)
- `audio-sync`, `deterministic-render`, `qa-and-delivery`
