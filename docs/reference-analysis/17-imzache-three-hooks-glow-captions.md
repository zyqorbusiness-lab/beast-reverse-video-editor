# Study: imzache - "3 types of hooks" talking head with per-word B-roll and glow captions

- Reel: https://www.instagram.com/imzache/reel/DaLPOAxxltZ/
- Format: 720x1280 @ 30fps (as downloaded; 9:16, 1123 frames). Pixel sizes
  below are relative to this 720-wide file; scale x1.5 for a 1080x1920 build.
- Duration: 37.43s
- Cuts: 22 scene-cut detections (21 after merging the 1.77/1.80 double from
  the light-leak whip) -> 22 detected shots. The detector **under-counts**
  here: on the contact sheets I can see further hard cuts the 0.3 threshold
  missed in dark footage (around 10.2, 12.25, 21.5, 22.25s), so the real
  shot count is ~26 (estimate).
- Audio: 48 RMS onsets, ~85.7 BPM (rough autocorrelation estimate; the
  `tools/audio_events.py` logic re-run in pure Python because numpy is broken
  in the sandbox - same thresholds, 30fps hop). Voice dominates, so the BPM
  is not trustworthy as a music tempo. Mean -16.1 dB, peak -1.2 dB.
- Speech: transcribed via analyze_video (English, 126 words, talking head +
  VO throughout). The auto-transcript says "learn how to draw on Instagram";
  the on-screen caption reads "Grow" - the captions are the reliable text.
- Sampling: contact sheets at 4fps (7 sheets, all viewed); cuts from
  native-fps scene detection; specific moments checked at native fps
  (1.60-2.20, 2.75-3.35, 9.00-9.60, 11.40-12.00, 13.60-14.20, 20.20-20.80,
  22.60-23.20, 30.55-31.15).

## What it is

Creator-education reel ("how to grow on Instagram: learn hooks"). Format is
a seated talking head in a dark, practically-lit set (green wall, red side
table, vintage radio), but almost every sentence cuts away to a purpose-shot
B-roll that **literally illustrates the word being spoken**: a briefcase in a
spotlight for "There's / more", a palm for "than", a magnifier for "one", a
hand turning the radio dial for "First", a gym for "Catch their eyes", a
loft for "the biggest house on Mars". The reel practises what it teaches:
the visual hook, verbal hook and emotional hook are each demonstrated as
they are named.

Hook (0-1.7s): the question "So you wanna learn how to Grow on Instagram?"
builds word by word as a stacked, mixed-size text block beside his head,
with three animated yellow "!" doodle marks popping above his hair. By 1.5s
the whole question is on screen; at 1.70s an orange light-leak whip throws
us into the answer. Spoken transcript (condensed): "...learn hooks. There's
more than one type. Let me show you in 30 seconds, so save this video.
First, the visual hook... a movement, a zoom, or look straight into the
lens. But then the verbal hook. Say something bold or ask a question...
'the gym is slowly killing your muscles' or 'is this the biggest house on
Mars?' Finally the emotional hook... Inspire, challenge, or make people feel
seen... comment the word hook and I'll send you the link to grab my
FocusLens kit."

## Timeline breakdown

| Time (s) | On screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-1.70 | Medium shot, seated, dark green wall, red table, radio | Single take; text stack builds per word; 3 yellow "!" marks pop in one at a time (0.0, 0.25, 0.5) | Stacked block left of head: "So / you / wanna" small white, "learn" huge yellow glow, "how to" white, "Grow" yellow, "on" small white, "Instagram?" yellow, block tilted ~-5 deg | Voice; onset cluster 0.33-0.80 |
| 1.70-1.83 | Orange flare frame | Light-leak flash (~3 frames full orange) + 2-frame horizontal whip/motion smear into next shot | Text burns out with the flash | Peak 1.93 (whoosh, inferred) |
| 1.83-2.87 | Close/side angle, leaning over radio | Punch-in angle change | "Then" slides in from right with motion blur (~3 frames), "learn" follows, then yellow glow "Hooks" bounces in tilted under it | Voice |
| 2.87-3.70 | Three object shots in a circular spotlight on black: briefcase (white spot), open palm silhouette (yellow spot), magnifying glass (red spot) | One shot per word, 5-10 frames each (0.33 / 0.17 / 0.33s segments) | One white word centred per shot: "There's", "more", "than", "one" | Voice; each cut on a word onset |
| 3.70-6.60 | Back to medium (seated) | Hold; caption stack builds | "Well / let me / show / you in / 30 seconds" stacked, mixed white + yellow; then "So save this video" + large yellow bookmark icon that pops in and holds ~0.75s | Peaks 4.57-4.87 (word emphasis) |
| 6.70-7.30 | ECU hand turning radio dial | Insert cut on "First" | "First" huge yellow glow, top third | Peak 7.33 at the next cut |
| 7.30-7.50 | Back view, man at a door in green hallway | 6-frame insert | "the visual" white | Peaks 7.33-7.53 (two SFX hits on two cuts, inferred) |
| 7.50-8.50 | Dark room, round ceiling light, red EXIT sign, figure under lamp | Moody insert | "hook", "before" | - |
| 8.50-10.20 | Gym, blue/cyan light: man walks in, side profile with dumbbell, hand ECU | Two cuts + a radial "warp" distortion (9.0-9.45) bending the background around him, then cut to hand ECU | "you", "talk", "Catch", "their", "eyes" | Peak 8.80 |
| 10.20-12.25 | Warm lamp-lit living room, seated on grey sofa | Talking head; at 11.25 a digital zoom-out begins (frame shrinks around him while text scales with it) | "A movement" yellow; "ZOOM" letters slide in from left one by one (Z at 11.47, Z-O 11.53, ZOO 11.57, ZOOM ~11.67) huge yellow glow, then both texts scale down with the zoom-out | Peak 12.20 (biggest RMS in the reel, 13871) - impact on the zoom |
| 12.25-13.70 | Same room, wider, darker | Hold | "look", "straight", "into the lens." white, one word at a time | - |
| 13.70-19.13 | Wide-ish shot at a table with apples, lamp shade top | One long take (5.4s). Starts tight, punches out over ~6 frames; yellow hand-drawn box draws on around his face with sparkle dots (13.83-14.00) and tracks the face | 3D text wall: "But" flies in from top-right with perspective + blur (14.03), then "But then the verbal hook. Say something bold or ask a question that makes people need the answer" accumulates line by line as a stacked block, white + yellow keywords ("verbal hook", "bold", "a question", "need"); from 16.5 the block scales up and tilts towards camera, by 18.25 it fills the top half | Steady voice, few onsets |
| 19.13-21.50 | Gym macro: knurled barbell, hand gripping, palm, fingers | Macro B-roll cuts; at 20.20-20.30 a 3-4 frame digital glitch (RGB slice offsets, white blocks) on the bar | "for", "example", "the gym", "is", "slowly", "killing" | Peaks at cuts (inferred SFX) |
| 21.50-22.25 | Seated on grey sofa, mid shot, glass in hand | Talking head | "your muscles." | - |
| 22.25-22.60 | Wider sofa shot | Quick hold | "OR" capitalised | - |
| 22.60-22.97 | Top-down loft interior with chandelier | Rotating whip: frame spins + motion blur (22.87-22.93), 1-2 frame white flash | "is this" | Peak 23.40 |
| 22.97-24.37 | Low-angle staircase, tall windows | Spin settles; Family Guy Stewie cutout appears inside a soft white glowing circle, top right (meme insert) | "the", "biggest", "house", "on" | - |
| 24.37-25.17 | Seated on sofa | Talking head reaction | "Mars?" | Peaks 25.13-25.20 |
| 25.17-28.40 | Silhouette profile against vertical blinds, hand through hair | Mood shift: backlit silhouette, nearly black subject | "Finally", "the", "emotional", "hook", "Because", "emotion" | Onset cluster 26.2-26.6 |
| 28.40-29.33 | Dark room, green lamp, silhouette at desk | Near-black insert | "people", "stay." | Peak 29.33 on cut |
| 29.33-30.13 | Warm lamp, young man at round table, rubs eyes, laptop | Insert | "Inspire" | Peak 30.13 on cut |
| 30.13-30.77 | Green fluorescent corridor, man in shirt on office chair | Vanish effect: he fades out over ~3 frames (30.57-30.65), leaving the empty chair (clean-plate dissolve) | "challenge" | Peak 30.80 on cut |
| 30.77-32.13 | Pale curtain, man at wooden table | Glowing white ghost hand reaches in from frame left (bloom overlay) | "or", "make", "people", "feel seen" | - |
| 32.13-37.43 | Back to opening set (green wall, radio) but graded much darker, heavy vignette | CTA hold, no cuts for 5.3s | "if you're", "serious", "about", "growing", "as a", "creator,", "comment", "the word", larger quoted "\"hook\"", "I'll send", "the link", "to", "grab", "FocusLens Kit" (held ~1.2s to end) | Voice; tail |

## Techniques observed

### 1. Literal per-word B-roll ("say it, show it")
Where: 2.87-3.70, 6.70-10.20, 19.13-21.50, 22.60-24.37, 25.17-31.0.
The speaker's sentence keeps running while the picture swaps to a shot that
depicts the exact word ("one" = magnifier, "First" = dial turned like a
countdown, "the biggest house" = loft). Inserts are short: 5-30 frames.
- AE/Premiere/CapCut: cut the A-roll to the VO; lay inserts on V2 in
  word-sized chunks snapped to word in/out points from the transcript.
- Repo pipeline: drive from the word-timed transcript (captions skill);
  an `inserts[]` list maps word index -> clip + in-point; deterministic-render
  places each clip from that word's start frame to the next word's start.
  Keep A-roll audio continuous underneath.

### 2. Spotlight-object shots
Where: 2.87-3.70. Each object sits in a hard circular pool of light on pure
black, with the spot colour changing per shot (white, warm yellow, red).
- Shoot: a single hard source (snoot/Fresnel) on a black backdrop; or fake
  it with a radial mask + vignette in post.
- AE/CapCut: ellipse mask with ~40-80px feather on a solid, multiply over
  the plate; tint the solid per shot.
- Repo: one HTML layer with `radial-gradient(circle at 50% 45%, tint 0 38%,
  transparent 60%)` composited in `mix-blend-mode: multiply` over the plate;
  tint keyed per shot in the plan.

### 3. Stacked mixed-size "question block" hook
Where: 0.00-1.70, 3.70-6.60, 13.70-19.13. Words accumulate into a ragged,
left-aligned block; size encodes importance (function words ~1/3 the cap
height of key words), key words in yellow with glow, whole block slightly
rotated. Each new word pops with a quick scale/slide.
- AE: one text layer per word, parented to a null that carries the -5 deg
  rotation; each word: Scale 120->100 % over 3-4 frames + 2-frame motion
  blur slide. Yellow words get Glow (radius ~25px, intensity ~1).
- CapCut: separate text tracks per word, "Pop" in-animation, manual sizes.
- Repo: kinetic-typography layout with per-word `size` tiers (S/M/L/XL) and
  `accent: true`; entrance keyframes keyed to word start frames; block
  transform on a parent div.

### 4. 3D text wall that grows toward camera
Where: 13.70-19.13. The entire verbal-hook sentence builds as a block in
perspective, then over ~2s scales up and tilts as if the camera pushes into
it, finally filling the top half.
- AE: 3D text layers parented to a 3D null; animate camera Z (or null
  scale 60->140 %) and X rotation ~10-20 deg with easy ease.
- Repo: CSS `perspective: 900px` on the container; animate
  `transform: translateZ() rotateX()` on the block from the frame clock.

### 5. Hand-drawn tracked face box with sparkles
Where: 13.83-19.0 (and it stays through the text wall). Yellow, slightly
wobbly rectangle with corner overshoots; draws on in ~5 frames trailing
sparkle dots, then rides the face.
- AE: track the face (Tracker or Face Track), draw the box with a hand-drawn
  path stroke (Trim Paths 0->100 % over 5 frames), add a particle sparkle
  emitter for the draw-on; parent to the track null.
- Repo: export face centre per frame (any local face tracker into JSON);
  render an SVG path with `stroke-dashoffset` draw-on keyed to frames and a
  small jitter on vertices; translate by the track.

### 6. Light-leak whip transition
Where: 1.70-1.83. ~3 frames saturated orange flare then a 2-frame motion
smear into the next shot.
- AE/Premiere: light-leak overlay (Add/Screen) peaked at the cut + Directional
  Blur on both sides of the cut.
- Repo: a full-frame radial orange gradient layer with opacity 0->1->0 over
  frames cut-2..cut+3, plus `filter: blur()` stretched horizontally (or ffmpeg
  `gblur` with sigmaV small) on the two cut-adjacent frames.

### 7. Letter-by-letter slam + digital zoom-out
Where: 11.40-12.25. "ZOOM" enters one letter every ~2 frames from the left
with heavy motion blur and glow; then the whole frame (plate + both text
layers) scales down ~30-40 % (estimate) as a fake camera pull. The biggest
RMS peak in the reel (12.20s) lands on it.
- AE: per-character position animator with offset; precomp plate+text and
  scale it down; add an impact/whoosh SFX.
- Repo: split word into spans, stagger 2 frames; wrap plate+text in one
  transform group and animate scale from 1.0 to ~0.65.

### 8. Rotational whip with white flash
Where: 22.87-22.93 (top-down loft -> low-angle stairs). Frame spins with
radial motion blur, 1-2 white frames hide the join.
- AE: Transform rotation 0->90 deg over 3 frames + CC Radial Blur (spin),
  mirrored on the incoming shot; a white solid at 100 % for 1 frame.
- Repo: rotate the plate container on frames cut-2..cut+2, ffmpeg-side spin
  blur is not available - approximate with 3 stacked, lower-opacity rotated
  copies; flash layer opacity 1 on the cut frame.

### 9. Short digital glitch
Where: 20.20-20.33 on the barbell. RGB channel slices shifted horizontally,
white block artefacts, 3-4 frames.
- AE: Displacement Map with a blocky noise + channel offset; CapCut "Glitch".
- Repo: render 3-4 frames with `clip-path` horizontal slices offset by
  random-but-seeded px values and an RGB split via three `mix-blend-mode:
  screen` copies tinted R/G/B.

### 10. Vanish (clean-plate dissolve) and glowing ghost hand
Where: 30.57-30.65 (subject disappears from the chair), 30.77-32.1 (white
glowing hand). Both need locked-off shots.
- Shoot the plate with and without the subject; cross-dissolve the
  subject-layer away over 3 frames. The ghost hand is a separately shot hand,
  keyed/rotoscoped, levelled to white, with a heavy glow/bloom.
- Repo: two aligned clips, opacity crossfade on frames; hand layer with
  `filter: brightness(3) blur(6px)` under a sharp copy for bloom.

### 11. Meme cut-out insert
Where: 23.0-24.2. A cartoon character (Stewie) inside a soft white
glowing circle overlaid on the shot. Copyrighted character - for our builds
replace with a licensed or original sticker (asset-sourcing).

## Typography & colour

- Caption font: heavy grotesque sans, tight tracking, look-alike Inter
  Black / SF Pro Display Heavy / Montserrat ExtraBold. Soft dark drop shadow
  on white words (no outline).
- Placement: per-word captions centred horizontally at ~42-50 % of frame
  height (chest/table line), not lower-third. Cap height ~4 % of frame
  height (~50px on 1280) for normal words; hero words ("learn", "ZOOM",
  "First", "Hooks") ~8-12 % of frame height (estimates from sheets).
- Colours (estimates): white #FFFFFF; accent yellow ~#FFD21F with outer glow
  in a warmer ~#FFB800; light-leak orange ~#FF8A1E. One accent colour only.
- Grade: low-key, crushed blacks, practical-lit. Each B-roll gets its own
  colour world: deep green walls (#1E3326 range) + red furniture for the A
  set; cyan/teal (#2EC4E6 range) gym; amber tungsten (#E89A4A range) living
  room; sickly green fluorescent corridor; pale cool daylight for the ghost
  hand. The CTA returns to the A set but noticeably darker with a heavy
  vignette, so the yellow-free white caption carries the end.

## Pacing numbers worth stealing

- Average shot length: 1.70s by detected cuts (37.43s / 22 shots); ~1.45s
  by my visual count (~26 shots).
- Cut density: ~35 detected cuts/min.
- Word-insert shots: 5-10 frames (0.17-0.33s) in the spotlight run; 6-30
  frames elsewhere.
- Long holds are deliberate: 5.4s text-wall take (13.70-19.13) and the 5.3s
  CTA (32.13-end). Pattern: rapid inserts, then a long hold to let a dense
  idea land.
- Transition lengths: light leak ~3 frames + 2-frame smear; spin whip 3
  frames + 1-2 white frames; glitch 3-4 frames; vanish dissolve ~3 frames.
- Caption cadence: one word per 6-10 frames during speech; hero words held
  0.5-1.0s; end tag "FocusLens Kit" held ~1.2s.
- Hook payoff: question fully on screen by 1.5s; first cut at 1.77s.

## Audio / sound design

- Voice-led; no obvious beat-driven music structure from the onset data
  (BPM estimate unreliable). A low bed may be present - I cannot confirm by
  listening, this is from energy data only.
- Several RMS peaks sit within a frame or two of cuts (7.33/7.50,
  29.33/29.33, 30.13/30.13, 30.80/30.77), consistent with whoosh/hit SFX on
  transitions (inferred). The single largest peak (12.20s) lines up with
  the "ZOOM" letter slam + zoom-out, so expect an impact SFX there.
- Mean -16.1 dB, peak -1.2 dB - normalise our build to about -14 LUFS.

## Step-by-step recreation plan

1. Script in three beats (problem/hook -> 3-part list -> CTA) and mark, for
   every noun/verb worth illustrating, a B-roll idea (object, place, action).
2. Shoot A-roll in one dark practical-lit set with a strong colour pair
   (green wall + red prop). Shoot inserts with a single hard light; include
   2-3 spotlight-on-black object shots and one locked-off plate pair for a
   vanish.
3. Transcribe with word timestamps; build the caption track (one word,
   centred at ~45 % height) and tag hero words (accent yellow, XL size).
4. Lay A-roll to the VO, then drop inserts word-by-word (5-30 frames each)
   from the insert map.
5. Build the hook stack (0-1.7s): per-word layers in a -5 deg rotated block
   with three "!" doodles popping 8 frames apart.
6. Add transitions only at section changes: light-leak whip after the hook,
   spin whip into the "Mars" example, glitch on the gym macro.
7. Build the 3D text wall + tracked face box as the centrepiece long take.
8. Grade each insert to its own colour world; darken + vignette the CTA.
9. SFX: whoosh on every transition, impact on the big text slam; loudnorm to
   -14 LUFS.
10. QA side-by-side with the reference at the timestamps above (cut frames,
    hero-word sizes, caption height).

## Which skills in this repo apply

- `captions` - one-word centred captions, hero/emphasis tiers.
- `kinetic-typography` - stacked mixed-size hook block, letter stagger, 3D
  text wall.
- `motion-graphics` - tracked face box, bookmark icon pop, glow, meme/sticker
  inserts.
- `audio-sync` - snapping inserts and SFX to word onsets and cuts.
- `edit-planning` - the word -> insert map and beat sheet.
- `colour-theory` - one accent (yellow) over per-scene colour worlds.
- `asset-sourcing` - replace the Stewie cutout and any found footage with
  licensed/original assets.
- `deterministic-render`, `qa-and-delivery` - build and check.
- `reference-deconstruction`, `video-reverse-engineering` - this teardown.
