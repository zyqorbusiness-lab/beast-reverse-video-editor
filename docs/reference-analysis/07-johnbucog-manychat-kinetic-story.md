# Study: johnbucog - "10 TB of footage" ManyChat story ad, kinetic captions on cinematic B-roll

- Reel: https://www.instagram.com/johnbucog/reel/Dc3mgNJO73W/
- Format: 960x720 @ 24fps (as downloaded; 4:3 file, 780 frames). Pixel
  sizes below are relative to this 4:3 frame.
- Duration: 32.50s
- Cuts: 13 scene-cut detections at threshold 0.3. That under-counts: a
  0.12 re-run plus the contact sheets show ~18 real shot changes (missed at
  0.3: ~3.83, ~7.08, ~10.17, ~21.29 whip, ~24.67). Plus one stop-motion
  product-swap run (2.79-3.83) that changes the product every 2 frames.
- Audio: 39 RMS onsets, ~72.0 BPM (rough autocorrelation estimate,
  `tools/audio_events.py` at 24fps). Mean -15.6 dB, peak -0.7 dB.
- Speech: transcribed (English, 128 words, VO throughout + to-camera line).
- Sampling: contact sheets at 4fps (6 sheets, all viewed); cuts from
  native-fps scene detection (0.3, cross-checked at 0.12); specific moments
  checked at native fps (0.45-1.20, 2.70-3.45, 6.80-7.55, 12.50-13.25,
  21.00-21.75, 24.60-25.35).

## What it is

A sponsored/affiliate "creator confession" story ad for ManyChat, edited
as a cinematic B-roll montage with a full kinetic-caption layer. Every
spoken word is on screen, but not as subtitles: words are placed, rotated,
sized and coloured as a collage that lives inside each shot (tracked to the
floor, a wall, the sky). Ends on a comment-keyword CTA ("Comment TIME and
I'll send you the exact setup").

Hook (0-2.8s): top-down shot of the creator standing on a white floor while
giant red condensed words "I HAVE OVER 10 TERABYTES OF FOOTAGE" slam onto
the floor diagonally, each with a pixel-smear trail, as the camera snaps
upward. The claim is big, physical and readable on mute.

VO (transcript, condensed): "over 10 terabytes of footage sitting on my
drive, and most of it will never see a timeline. Not because it's bad, but
because I never have enough time, and I know exactly where it went. It's
here, doom scrolling, commenting, and answering DMs. By the time I look up,
that idea is already gone, and the deadline for that video was due
yesterday. Somewhere in there, I stopped being a creator... so I threw my
phone away. And that's when ManyChat came in to do all the dirty work for
me, answering comments, DMs whenever I need. Turns out, I never had a time
problem. I just didn't have ManyChat. Comment TIME and I'll send you the
exact setup."

## Timeline breakdown

| Time (s) | On screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-0.67 | Overhead: creator on off-white floor, red words already partly laid on the floor at ~-55° | Text tracked to floor plane | Red heavy condensed caps "I HAVE / OVER", ~20% frame height per line | VO starts ~0.26 |
| 0.67-0.80 | Camera snaps up (subject halves in size in ~3 frames) | Snap zoom-out with motion blur | New word bands smear in with blocky pixel/mosaic trails | Onsets 0.54-0.83 |
| 0.80-2.79 | Floor fully covered: "10 / TERABYTES / OF FOOTAGE", repeated "I HAVE" bands as pattern, small white "SITTING ON MY DRIVE." on the red | Hold with slow drift | Red words + small white secondary line on the type | - |
| 2.79-3.83 | Top-down red textured carpet; external drives (WD black, Samsung blue, SanDisk navy, LaCie orange) swap in place every 2 frames | Stop-motion product swap (12 swaps/s) | Small white bold sans words "and most of it will" pop in one by one with a vertical smear, left of product; micro footer text | Onset 3.04 |
| 3.83-4.71 | Dark desk, creator at monitor, lamp | Cut | Huge white lowercase "see", "a", red arc "TIMELINE." | Onset 5.17 region |
| 4.71-5.71 | Yellow flat bg, black silhouette with camera | Graphic silhouette (luma key / roto on solid) | Black heavy condensed "NOT / IT'S / BAD," with mosaic reveal, small "BECAUSE" | - |
| 5.71-7.08 | Red flat bg, silhouette + tripod | Same treatment, palette flip | Small black "BECAUSE I NEVER HAVE", big black "ENOUGH / TIME." | - |
| 7.08-10.17 | Creator lying on patterned rug scrolling phone, warm low-key; slow push-in | Hard cut (undetected at 0.3); text group tracked to shot, pushes in with it | Collage: white rounded sans "and I", red rotated "know exactly", white "where it went,", "it's", red "here", white "doomscrolling." (rotated, curved) | Onsets 7.38-9.63 |
| 10.17-11.88 | Blue night interior, creator on phone; dark notification cards stack top-left | UI card cascade | Red "Comment- / -ing," white "and", red "answering", white "DMs" | Onset 10.54 |
| 11.88-12.80 | Rooftop wide, city + mountains; huge red "TIME" across the frame, creator small at bottom | Big-word layer (appears to sit behind him - estimate) | Red condensed caps ~35% frame height; white small "by the", "I look up," | - |
| 12.80-13.00 | Camera tilts up; next shot enters from top upside-down (inverted sky + city) | Tilt match transition into a 180° rotated shot | Text slides out with the move | - |
| 13.00-14.33 | Inverted sky, creator's head enters upside-down from top | Rotated footage | Red "IDEA" ~40% frame height; white "that", "is", "already", "gone." | - |
| 14.33-15.75 | Warm macro of a 2026 wall calendar, "18" circled red; a shadow sweeps across | Cut; practical shadow wipe | Cream/yellow condensed "DEAD / LINE", small "and the", "for that video?" | - |
| 15.75-16.67 | Macro of a red "1" with circle on paper | Push/punch to macro (estimate) | Yellow "DUE", small "was", "yesterday." | Onset 15.88 |
| 16.67-18.46 | Teal: silhouette seated by big factory window | Cut | Red "somewhere" curved in perspective on the floor; white "there, in", "I stopped being a"; red "CREATOR" behind his silhouette | Onset 18.21 |
| 18.46-20.25 | Phone scrolling, multiple layers of social media screenshots double-exposed | Layered screen blend / collage, chaotic | Red "just", "let", "social", "consume", "me", "media" - some mirrored and stacked | Onset 19.5 |
| 20.25-21.29 | Purple-lit couch, creator holding phone | Cut | Red "So.." | Onset 21.17 |
| 21.29-21.88 | He throws the phone -> whip blur -> blurred room; a cut-out phone flies in spinning and lands as the "O" of PHONE | Match-on-action whip + composited prop becomes a letter | Red distressed "PHONE", white bold "AWAY.", small "I threw my" | Onset 21.25 |
| 21.88-23.29 | Desk at night, monitor glow | Cut | White "and that's", red "when", white rounded heavy italic "Many chat", red rotated "came in." | Onset 22.33 |
| 23.29-24.67 | Over-shoulder at monitor | Cut | "to do", red "all", "the", red rotated "DIRTY", white "work for me." | Onset 23.58 |
| 24.67-27.17 | To-camera MCU, dark shelf set | Cut (undetected at 0.3) | Words on circular paths around his head: white "answering", red "COMMENTS,", red "DMs," + tiny "(Direct messages)", white "whenever I need." | Onsets 24.96-25.96 |
| 27.17-29.00 | Silhouette stands up in front of a green garden window and walks across | Cut | White "turns out", "I never had a"; red "TIME / PROBLEM" - he walks in front of it | Onset 28.13 |
| 29.00-30.42 | Profile at bookshelf, warm | Cut | White "I just didn't have", red arched "Manychat" | Onsets 29.25-29.83 |
| 30.42-31.30 | Low-angle vs. sky, creator looking at phone, then drops out of frame | Cut; camera tilts up to clean sky | Black "comment" + red quoted "TIME" | Onsets 30.67-30.92 |
| 31.30-32.50 | Clouds only | End card over plate | White "and I'll", red "send", white "you the", red "EXACT / SETUP" rotated ~-15° | Onsets 31.38-31.67 |

## Techniques observed

1. **Spatial kinetic captions (every word, placed in the scene).** Words
   are not a subtitle line; each phrase is composed per shot - size by
   importance, colour by role (white = connective, red = payload), rotation
   and curve to follow the scene geometry. Words land one at a time on the
   VO, typically 3-5 frames apart.
   - AE: one text layer per word, parented to a tracked null (3D camera
     tracker or planar track for floors/walls); hard-cut opacity on the
     word's start; occasional path text for arcs.
     CapCut: separate text clips per word, keyframe position with the
     shot's drift; "curve" text effect for arcs.
     Premiere: Essential Graphics per word; arcs require AE.
   - Repo: word timestamps from transcription -> layout spec (per word:
     x, y, rotation, size, colour, path) authored per shot; render with
     a per-frame transform that follows a 2D track (from a tracker JSON or
     a linear drift approximation). See `captions` + `kinetic-typography`.
2. **Text tracked onto a surface** (0-2.8 floor, 7-10 bed, 16.7-18.5
   floor arc). The type scales and drifts with the camera, so it reads as
   painted on the set.
   - AE: Camera Tracker -> "Create Text and Camera" on a floor plane, or
     Mocha planar corner pin. CapCut: Tracking on a point, then scale by
     hand.
   - Repo: corner-pin/homography per frame (`cv2.findHomography` from 4
     tracked points), applied to a pre-rendered text plate.
3. **Pixel/mosaic smear reveals** (0.67-1.2, 2.8-3.8, 4.7-5.7). Words slide
   in leaving blocky pixel-stretch trails for ~2-4 frames.
   - AE: Pixel Sorter / Pixel Motion Blur, or a "Mosaic" + directional
     blur pair keyed to 0 over 3 frames. CapCut: "Pixelate" in-animation
     trimmed short.
   - Repo: render the word at 3-4 previous offsets with nearest-neighbour
     downscale (block size 8->1 px) and decreasing opacity.
4. **Stop-motion product swap** (2.79-3.83). Same top-down position, four
   different drives alternating every 2 frames - a visual for "terabytes".
   - Any NLE: stills on 2-frame clips. Repo: array of product cut-outs,
     index = floor(frame/2) % n.
5. **Flat-colour silhouette scenes** (4.71-7.08). Subject reduced to pure
   black on yellow, then red, with the type in black.
   - AE: Roto/Extract luma key -> Fill black, solid colour bg. CapCut:
     Remove background + "Fill" colour, solid bg.
   - Repo: segmentation matte -> fill #000 over a flat colour plate.
6. **Big-word layer interacting with the subject** (11.88 "TIME", 18.0
   "CREATOR", 27.2 "TIME PROBLEM"). Giant red words sit in the depth of the
   shot and the subject passes in front.
   - AE: Roto Brush duplicate above the text. Repo: matte layer order
     bg -> text -> matted subject (same lesson as study 01).
7. **Tilt-up into an inverted shot** (12.8-13.0). The camera tilts up to
   sky, and the next shot (flipped 180°) enters continuing the motion.
   - AE/Premiere/CapCut: rotate the incoming clip 180°, butt it to the
     tilt, add 2-3 frames of vertical motion blur.
   - Repo: `rotate=PI` on the incoming clip + vertical translate continuing
     the outgoing velocity for 3-4 frames.
8. **Match-on-action whip + prop becomes a letter** (21.0-21.6). The
   thrown phone blurs out; a cut-out phone enters spinning (~45° per frame)
   and takes the place of the "O" in PHONE.
   - AE: cut-out phone PNG/roto, rotation keyframes, text with the O
     replaced by a gap. Repo: sprite with rotation per frame, text built as
     tokens "PH" [sprite] "NE".
9. **Words on circular paths around the head** (24.67-27.17).
   - AE: text Path Options on an ellipse mask centred on the face, animate
     First Margin. CapCut: "Curve" text. Repo: SVG `<textPath>` on a circle
     centred on a face-track point; animate `startOffset`.
10. **UI notification cascade** (10.17-11.88): dark comment/DM cards stack
    top-left, each new card pushing the stack.
11. **Double-exposure social collage** (18.46-20.25): screenshots layered
    with screen/lighten blend, mirrored type - visual noise for "social
    media consumed me".
12. **Designer micro-text**: tiny footer/side text (unreadable at phone
    size) on many frames - a print-poster texture cue.
13. **Comment-keyword CTA** (30.42-32.50): the keyword "TIME" in quotes,
    red, and the end card on a clean sky plate.

## Typography & colour

- Payload words: heavy condensed grotesk caps (look-alike: Anton / Bebas
  Neue Pro Bold / Druk Condensed Heavy) - "TERABYTES", "TIME", "IDEA",
  "DEAD LINE", "CREATOR", "PHONE".
- Connective words: rounded geometric sans, mid weight (look-alike:
  Poppins Medium / Circular / Manrope SemiBold), white, ~4-5% of frame
  height.
- Accent script-ish: rounded heavy italic sans for "Many chat" (look-alike:
  Poppins ExtraBold Italic).
- Sizes (estimates, relative to 720px height): connective words 3.5-5%;
  red payload words 10-40% (IDEA and TIME fill ~35-40%).
- Colours (sampled):
  - Payload red on footage `#C40000`-`#C90000`; on the hook floor `#AF1712`
    (lit, shadowed); flat red bg `#FC0509`.
  - Flat yellow bg `#E7C435`; calendar "DEAD LINE" cream-yellow ~`#F0C860`
    (estimate; the scene median `#A78448` is mostly paper).
  - Silhouettes and small type on flat bgs `#000000`; connective words
    `#FFFFFF`.
- Grade: cinematic, scene-by-scene colour worlds - warm amber (bed,
  calendar, bookshelf), teal (window, sky), blue night, purple-pink couch.
  Red type is the constant across all of them.

## Pacing numbers worth stealing

- ~19 shots in 32.5s -> ~1.7s average shot (estimate from visual cuts;
  detector at 0.3 gave 14 shots, avg 2.32s). ~5.5 cuts per 10s.
- Shortest held shots ~0.9-1.0s; longest ~3.1s (bed scene) and ~2.5s
  (to-camera arc text).
- Stop-motion swap: every 2 frames @ 24fps.
- Word landing interval: 3-5 frames for connective words; payload words
  land on the stressed syllable.
- Pixel-smear in: 2-4 frames. Snap zoom-out: ~3 frames.
- Whip/match-on-action: ~4 blurred frames before the prop resolves.
- CTA end card: ~1.2s.

## Audio / sound design

- VO-led with a music bed; onsets cluster on the hook slam (0.54-0.83),
  the phone throw (21.17-21.25) and the CTA build (29.25-31.67).
- The detector can't tell whooshes from VO consonants; by the visuals,
  the hook slam, product swap and phone whip are the likely SFX spots -
  confirm by ear.
- BPM 72 is a rough estimate; word timing, not the beat, drives the cuts.

## Step-by-step recreation plan

1. Write a confession-style VO (problem -> where the time goes -> breaking
   point -> product -> CTA keyword). Record, transcribe to word times.
2. Shot list one location per sentence: overhead floor, product top-down,
   desk, rug, night interior, rooftop, calendar macro, window silhouette,
   couch, desk, to-camera, garden window, bookshelf, low-angle sky.
3. Grade each scene to its own colour world; keep one red for type.
4. Mark payload words (nouns/verbs of the claim) red condensed; all other
   words white rounded sans.
5. For each shot, author a layout: payload word huge and placed along the
   scene's geometry; connective words small around it.
6. Track surfaces (floor, bed, sky) and pin text to them; for faces, centre
   arc paths on a face track.
7. Hook: overhead shot + floor-tracked red type + snap zoom-out with
   pixel-smear reveals; land the hook before 1s.
8. Add one stop-motion run (2-frame swaps) for a "quantity" line.
9. Add flat-colour silhouette beats for the turn ("not because it's bad").
10. Use roto mattes for 2-3 text-behind-subject moments.
11. Build one physical gag transition (prop becomes a letter).
12. End on a clean plate with the CTA keyword in quotes.
13. QA: read the reel on mute - every line must be legible on its own.

## Which skills in this repo apply

- `captions` - word timing, colour-by-role rule.
- `kinetic-typography` - payload word sizing, pixel-smear reveals,
  path text, prop-as-letter.
- `motion-graphics` - notification cascade, silhouettes on flat colour.
- `colour-theory` - one constant red across changing scene grades.
- `edit-planning` - one location per sentence beat sheet.
- `audio-sync` - landing payload words on stressed syllables.
- `deterministic-render` - homography text plates, matte layer order.
- `reference-deconstruction`, `video-reverse-engineering`, `dissect` -
  re-running shot/cut detection (note the 0.3 threshold misses dark cuts
  here; use 0.12 and check by eye).
