# Study: zache.fs - creator re-introduction reel (serif + heavy caps captions, map-canvas cards, folder UI)

- Reel: https://www.instagram.com/zache.fs/reel/DehkOI3qX6d/
- Format: 720x1280 @ 29.97fps (as downloaded; 9:16, 1342 frames). Pixel
  sizes below are relative to this 720-wide file; scale x1.5 for 1080x1920.
- Duration: 44.78s
- Cuts: 41 scene-cut detections; 25 after merging detections closer than
  4 frames. Almost every light-leak / white-flash transition fires 2-3
  times (e.g. 0.07/0.13/0.17, 10.11/10.18/10.24, 33.40/33.47/33.53), so the
  merged count (-> 26 shots) is the honest one. Card-to-card moves on the
  map canvas are camera pans, not cuts, and are not counted.
- Audio: 67 RMS onsets, ~90 BPM (rough autocorrelation estimate; the
  `tools/audio_events.py` logic re-run in pure Python because numpy is broken
  in the sandbox). Voice-led, so the BPM is not a reliable music tempo.
  Mean -16.4 dB, peak 0.0 dB.
- Speech: transcribed via analyze_video (English, 163 words, talking head +
  VO throughout).
- Sampling: contact sheets at 4fps (8 sheets, all viewed); cuts from
  native-fps scene detection; specific moments checked at native fps
  (1.30-1.90, 3.90-4.50, 6.00-6.60, 10.00-10.60, 16.65-17.25, 18.40-19.00,
  24.60-25.20, 27.05-27.65).

## What it is

A creator "re-intro / channel relaunch" reel: Zach explains he promised
tutorials, vanished for a year, travelled and worked with big brands, and
the page is now different. The structure is talking head across 3-4
different sets, with three designed "explainer worlds" cut in: an iPhone
mockup showing his old intro post, a sepia world-map canvas where video
cards hang on a red string, and a macOS-style "Trips" folder that sprays
travel photos onto the map. The edit is basically a motion-designed
personal portfolio.

Hook (0-2.2s): opens on a 3-frame orange light-leak, then "So / Lets try
this again" builds word by word in a stacked block. At 1.30s a
yellow-green tint flash drops the frame into a smaller letterboxed window
with a tracked yellow box over his eyes and "My Name is Zache" - an ID-card
style intro beat inside the first 2 seconds.

Transcript (condensed): "So let's try this again. My name is Zach, and last
time I introduced myself on here, I said I'd teach you everything. Camera
angles, effects, transitions, lighting, and more. I said stay tuned but
then I disappeared for over a year. Not because I ran out of ideas, but
because I ran out of depth. So I lived it instead. Japan, Dubai, Vietnam,
billion dollar brands. But what changed my work forever wasn't the travel.
It was learning how to light a face so it means something, how to move a
camera so people feel it before they understand it, how to make a frame
that stops someone without a single word on screen. So this page is
different now. If you've been here since the start, you waited long
enough. Comment intro and I'll send you the breakdown... Stay tuned!"

## Timeline breakdown

| Time (s) | On screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-0.13 | Orange flare over the A-set | Light-leak open (~3-4 frames), detected as 3 cuts | "So" fading in | Onset cluster 0.07-0.73 (opening hit, inferred) |
| 0.13-1.30 | A-set: dark room, white zig-zag graphic wall art behind, wooden table with open book, black sweater + chain | Talking head, slight push | "So" large white left; stack right: "Lets" white, "try" yellow, "this" white, "again" yellow glow; each word slides up with motion blur | Voice |
| 1.30-1.40 | Same shot tinted yellow-green | 3-frame colour tint flash | Text washes out | - |
| 1.40-2.13 | Frame shrunk (~75 %, estimate) into a letterbox window on black, slight blur on settle | Scale-down "ID frame" with a yellow perspective rectangle tracked over his eyes | "My Name is" white + "Zache" yellow, right of face; letters type on | - |
| 2.13-4.10 | A-set full frame | Hard cut back | Stack right: "and" white, "last" yellow, "time" white; lower: "I introduced myself on here" ("introduced", "on here" yellow) | - |
| 4.10-6.10 | Light grey studio bg (~#ECEEF1), iPhone mockup showing his old Instagram post | White gradient wipe from bottom (2-3 frames) while the frame scales down into the phone; phone pushes in from ~40 % to ~80 % frame height over ~1.8s | Inside the phone screen: "HERE IS MY INTRODUCTION" yellow heavy caps (old post); live caption words "I'd", "teach", "you", "everything" at the phone's bottom | - |
| 6.10-10.00 | Sepia antique world map bg; rounded-corner video cards (~50 % width) with white pill labels: "Camera Angles", "VFX", "Transitions", "Lighting", "and more..." | Infinite-canvas pan: a red curved string connects cards; camera follows the string, each card swings in with 3D tilt + motion blur (~4 frames) | White pill labels, dark sans text, below each card | Onsets 6.23-7.80 (one per card, whoosh inferred) |
| 10.00-10.17 | Orange/yellow flare with "and more..." pill | Light-leak (detected x3) | - | - |
| 10.17-11.31 | A-set | Talking head; at ~10.6 a tablet/phone frame slides up from bottom with an old clip (hands holding phone) and yellow "STAY TUNED" | "I said" + device-insert | Peak 10.50 |
| 11.31-13.41 | Green fluorescent corridor, man on office chair, hand to forehead | Vanish: he disappears leaving the empty chair (by ~12.0) | Corner layout: "then" serif white top-left, "I" top-right, "DISAPPEARED" yellow heavy caps; then "for" / "over" serif, "A YEAR" yellow caps | - |
| 13.41-16.78 | B-set: dark sofa, red cushions, leaf wallpaper | Talking head; text-behind-subject (his head occludes the caps) | "NOT" red heavy caps top, "BECAUSE" yellow behind his head; lower "I ran out of" serif white + "IDEAS" yellow caps. At ~15.0 "NOT" -> "BUT" white, "BECAUSE" switches to yellow **outline-only**; at ~16.5 "IDEAS" -> "DEPTH" | Peaks 16.67-17.73 |
| 16.78-16.85 | Orange flare | Light leak (2-3 frames) | "BUT ... DEPTH" burns out | - |
| 16.85-18.70 | Light grey bg, blue macOS folder "Trips - 241 files, 8 folders", hand cursor | Folder pops in with blur; cursor clicks; words appear on the folder face; photos fan out of the folder and fly toward camera with motion blur (~6 frames, 18.4-18.6), push into the Japan photo | Single words on the folder: "so", "I", "lived", "it", "instead" (black heavy sans) | Click/whoosh onsets (inferred) |
| 18.70-20.50 | Sepia map: pinned photo cards with white pill labels "Japan" (pagoda), "Dubai", "Vietnam"; printed map label "EUROPE" | Background crossfades grey -> map (18.65-18.8); camera pans from card to card with motion blur | Pill labels | Peaks 19.13-19.70 |
| 20.50-22.00 | A-set | Talking head | "billion-dollar" yellow, "brands" white, slide-up pop | Onsets 20.67-21.30 |
| 22.00-24.76 | C-set: curtain + green velvet, closer framing | Talking head | Right stack: "But / what / changed / my work / forever" (changed, forever yellow); lower-left "wasn't" white, "the Travel" yellow | Onsets 22.37-23.40 |
| 24.76-24.92 | White frame | White wipe-down flash (2-3 frames) | - | Peaks 24.93-25.00 |
| 24.92-27.25 | Sepia map, black portrait card fades up (exposure ramp) showing an old cinematic clip (him lit by slats of light) | Card hold with slow push | Header above card: "it" / "was" serif + "LEARNING" yellow caps; below: "how to" serif + "LIGHT" yellow caps + "a face" serif; word captions inside card bottom in small serif ("so it", "means", "something") | Peaks 27.27-27.70 at the next move |
| 27.25-30.00 | Next card slides in from right, canvas pans left | Infinite canvas pan, ~4-frame slide with blur | "how to move a" serif + "CAMERA" caps; inner captions from the old reel visible | - |
| 30.00-33.40 | White-bordered landscape card with a 3-frame film strip (table with papers, candle, dark interior) | Card slides in, then shrinks to ~60 % as text continues | "how to make a" + "FRAME"; inner captions "stops", "someone", "without", "a", "single", "word", "on", "screen" | Peaks 30.07-30.47 |
| 33.40-34.70 | B-set (sofa) | Light-leak-ish cut (detected x3); text behind head | "SO THIS" white caps, "PAGE" yellow caps behind his head, "is" serif + "DIFFERENT" yellow caps + "now" serif | Peak 34.07 |
| 34.70-37.27 | C-set close-up | Talking head | Right stack "If you / been / here / since / the start"; lower-left "you" white, "waited" yellow, "long" white, "enough" yellow tilted | Onsets 35.1, 37.63 |
| 37.27-37.40 | Orange flare | Light leak | - | - |
| 37.40-41.54 | A-set wider | Talking head; caption mode switches to one centred word | "Comment", "\"INTRO\"" yellow, "and", "send", "you", "breakdown", "how", "I shoot", "everything" yellow, "about", "to", "see" | Onsets 37.63-38.90 |
| 41.54-41.60 | Orange flare | Light leak | - | - |
| 41.60-43.04 | Warm room, he adjusts a softbox on a light stand (BTS) | B-roll | "if you wanna" serif + "LEARN" yellow caps + "EVERYTHING" white caps | Peaks 42.10-42.20 |
| 43.04-44.78 | He works at a laptop on a round wooden table | B-roll; light leak at ~44.0 | "that I" serif + "MENTIONED" yellow caps + "in this" serif + "VIDEO" white caps; end: "STAY TUNED" yellow caps (held ~0.75s to end) | - |

## Techniques observed

### 1. Serif + heavy-caps caption pairing
Where: 11.3 onward (strongest at 11.3-16.8, 24.9-34.7, 41.6-44.8). Small
light serif words (Times/Georgia look-alike) carry the connective words;
the one key word per line is in heavy wide caps (Archivo Black / Anton-ish
but wider), usually yellow. Lines are spaced across the frame width, not
centred in a pill.
- AE/CapCut: two text styles; key word layer animates in separately with
  a scale-down slam (110 -> 100 %, 3 frames) and a blur fade; serif words
  fade/slide up softly.
- Repo: kinetic-typography with a two-family system (same rule as the
  metros study: serif = emotion/connective, sans = key information);
  per-word `style: serif|caps`, `accent: yellow|white|red`.

### 2. Text behind subject (head occlusion)
Where: 13.4-16.8 ("BECAUSE"), 33.4-34.7 ("PAGE"). Big caps sit behind his
head; the head and hair cut through the letters.
- AE: rotobrush/AI matte of the subject, duplicate the plate on top with
  the matte; text between. CapCut: "Remove background" on a duplicated
  layer above the text.
- Repo: generate a per-frame subject matte offline (e.g. rembg / MediaPipe
  selfie segmentation run once, saved as PNG sequence), then layer order
  plate -> text -> matted plate in the HTML composition.

### 3. Fill-to-outline style switch
Where: ~15.0. "BECAUSE" goes from solid yellow to outline-only yellow when
"NOT" swaps to "BUT" - the sentence pivots and the typography pivots with
it. Also "IDEAS" -> "DEPTH" swaps in place.
- AE: animate Fill opacity to 0 with Stroke on; CapCut: duplicate text with
  stroke-only style, cut between.
- Repo: CSS `-webkit-text-stroke: 3px #FFD21F; color: transparent` toggled
  at the word's frame.

### 4. Map canvas with cards on a red string (infinite canvas)
Where: 6.1-10.0 and 18.7-20.5 and 24.9-33.4. A sepia world map is a huge
background plane; rounded video cards with white pill labels are placed
along a red curved line; the "camera" pans/pushes from card to card.
Cards enter with 3D swing + motion blur.
- AE: one large 2D/3D precomp holding the map, cards and a stroked path;
  animate a 3D camera (or the precomp's position/scale) between card
  positions with easy ease; Trim Paths on the red stroke drawing ahead of
  the camera; CC Force Motion Blur / Pixel Motion Blur on moves.
- Repo: motion-graphics card cascade - one big absolutely positioned
  `<div class="canvas">` translated per frame along keyframed
  waypoints (ease-in-out, ~12-20 frames per move); cards as `<video>`
  elements with `border-radius: 24px`; red path as SVG with
  `stroke-dashoffset` animated; fake motion blur by rendering 3 sub-frame
  samples and averaging in ffmpeg (`tmix=frames=3`).

### 5. Device-mockup reveal
Where: 4.10-6.10 (iPhone), 10.6-11.3 (tablet frame sliding up). The live
frame scales down into a phone on a light grey stage, then the phone
pushes in.
- AE: precomp the footage, place in a phone PNG mockup, animate scale
  100 -> 40 % in 3-4 frames with a white gradient wipe, then slow push
  40 -> 80 % over ~55 frames.
- Repo: phone frame SVG/PNG over a `<video>` clip; transform scale keyed to
  frames; white linear-gradient wipe layer for the 2-3 transition frames.

### 6. Folder-UI "file explosion"
Where: 16.85-18.70. A blue macOS-style folder pops in; a hand cursor clicks;
spoken words appear on the folder face; then photos burst out of the folder
toward camera and the move continues into the map world.
- AE: folder + cursor as shape layers; photos as 3D layers with staggered
  position/rotation/Z keyframes (2-frame stagger); camera push through.
- Repo: HTML folder component; photos spawned with seeded random
  rotation, staggered by 2 frames, translated in Z with CSS perspective;
  crossfade background grey -> map over ~5 frames.

### 7. Light-leak transition kit
Where: 0.0, 10.0, 16.78, 33.4, 37.27, 41.54, ~44.0 (orange/yellow), 1.30
(yellow-green tint), 24.76 (white wipe). Each is 2-4 frames.
- AE/Premiere: stock light-leak on Screen/Add centred on the cut.
- Repo: radial orange gradient layer, opacity 0 -> 1 -> 0 over 4 frames
  (cut-1..cut+2); white flash variant with a top-down linear-gradient wipe.

### 8. Tracked eye box ID frame
Where: 1.40-2.13. The frame shrinks into a smaller window on black and a
yellow rectangle, in perspective, tracks his eyes while "My Name is Zache"
types on.
- AE: track the eyes with a planar/point track, apply corner pin to a
  rectangle stroke; scale the plate precomp to ~75 %.
- Repo: face-landmark track to JSON, SVG polygon from four tracked points,
  plate container scaled with a 3-4 frame ease.

### 9. Vanish in the corridor
Where: 11.31-12.0. Same locked-off plate trick as the imzache reel (the
corridor shot appears to be the same footage, used here for "I
disappeared"). Clean plate + crossfade of the subject.

## Typography & colour

- Fonts (look-alikes): heavy wide caps = Archivo Black / Anton Wide /
  Druk Wide; serif = Times New Roman / Georgia / EB Garamond Regular;
  default word captions = heavy grotesque (Inter Black / SF Pro Heavy);
  pill labels = Inter Medium dark grey on white.
- Sizes (estimates on 1280-tall frame): heavy caps key words ~5-7 % frame
  height (~65-90px); serif connectives ~2.5-3 % (~35px); centred CTA words
  ~3.5 % (~45px).
- Colours (estimates): accent yellow ~#FFD21F with soft glow; white
  #FFFFFF; one red accent for "NOT" ~#E0262B; sepia map ~#C8A065 /
  #8A6A3A; grey stage ~#ECEEF1; folder blue ~#5DB8F5; red string ~#D9262A.
- Grade: warm, low-key A-roll with lots of tungsten amber; set dressing
  carries colour (white zig-zag art, red cushions, green velvet). The UI
  worlds are bright and flat by contrast (light grey) or warm paper (map),
  so cutaways read as "another layer" instantly.

## Pacing numbers worth stealing

- Average shot length: 1.72s (44.78s / 26 merged shots). Raw detector
  density 55 cuts/min is inflated by light-leak doubles; merged density is
  ~33.5 cuts/min.
- Longest talking-head holds: 4.1s (37.4-41.5 CTA), 3.4s (13.4-16.8).
- Map-canvas moves: ~12-20 frames per card-to-card pan, card entrance
  ~4 frames with blur, cards held 1.0-2.8s.
- Transitions: light leak 2-4 frames, white wipe 2-3 frames, tint flash
  3 frames, scale-into-mockup 3-4 frames.
- Caption cadence: stacked phrases build at ~1 word per 6-8 frames; the
  CTA switches to one centred word every ~7-10 frames.
- End card: "STAY TUNED" held ~0.75s - short; the video ends on the line.

## Audio / sound design

- Voice-led; energy data suggests a soft bed (cannot confirm by listening).
- Onset clusters line up with designed moments: opening hit (0.07-0.73),
  each map card arriving (6.23-7.80), the folder click/explosion
  (16.67-17.73), card slides at 27.25 and 30.0 (peaks 27.27, 30.07) and the
  light leak at 37.27 (peak 37.63). Treat these as whoosh/click SFX on
  motion events (inferred from timing, not heard).
- Mean -16.4 dB, peak 0.0 dB - normalise our build to ~-14 LUFS with a
  true-peak ceiling (the reference clips at 0 dB).

## Step-by-step recreation plan

1. Write a personal story script in five beats: re-intro, promise, absence,
   what changed (3 items), CTA. Mark the 3-4 places where a "world" (device
   mockup, folder, map) will carry the story.
2. Shoot talking head in 2-3 dressed sets with different colour accents;
   collect old clips/posts for the cards; shoot 2 BTS inserts for the CTA.
3. Transcribe with word timings; split captions into phrase stacks and mark
   one key word per line (caps + yellow) and connectives (serif).
4. Generate subject mattes for the 2 text-behind-head shots.
5. Build the worlds as reusable components: phone mockup, folder +
   cursor + photo burst, map canvas with cards, pills and red string.
6. Animate the map canvas as one camera path through card waypoints;
   red string draws ahead of the camera.
7. Lay light leaks on every world-to-A-roll boundary (2-4 frames), white
   wipe for the map entrance.
8. Grade A-roll warm/low-key; keep UI worlds flat and bright.
9. SFX: whoosh per card, click for the cursor, soft hit on light leaks;
   loudnorm to -14 LUFS.
10. QA against the reference at the timestamps above.

## Which skills in this repo apply

- `kinetic-typography` - serif + caps pairing, text-behind-subject,
  outline switch.
- `captions` - word-timed stacks and the centred-word CTA mode.
- `motion-graphics` - map canvas card cascade, device mockup, folder UI,
  pill labels, tracked eye box.
- `colour-theory` - one yellow accent + one red word, warm A-roll vs flat UI
  worlds.
- `audio-sync` - whooshes on card moves and light leaks.
- `edit-planning` - beat sheet with "worlds" as chapter devices.
- `asset-sourcing` - map texture, phone mockup, light-leak overlays and
  fonts need licences.
- `deterministic-render`, `qa-and-delivery` - build and check.
- `reference-deconstruction`, `video-reverse-engineering` - this teardown.
