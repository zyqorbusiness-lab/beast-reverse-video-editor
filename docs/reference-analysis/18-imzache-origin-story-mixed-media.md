# Study: imzache - creator origin story, mixed-media documentary montage

- Reel: https://www.instagram.com/imzache/reel/Dd7GCoqTkPs/
- Format: 960x720 @ 24fps (as downloaded; 4:3 file, 1866 frames). The
  content is framed 4:3 with a thin dark strip along the bottom edge in most
  shots (cropdetect still reports full 960x720, so it is part of the picture,
  probably a letterbox baked into the master). Treat pixel sizes below as
  relative to this 4:3 frame.
- Duration: 77.75s
- Cuts: 47 scene-cut detections at threshold 0.3; 31 after merging
  detections that sit within 0.25s of each other (flash/glitch transitions
  fire 2-4 times each, e.g. 8.04/8.08/8.13, 10.42-10.67, 67.00-67.17)
  -> 32 detected shots. The detector badly UNDER-counts this reel: many
  scene changes inside designed sequences (13.25, 15.5, 17.5, 18.0, 20.0,
  21.4, 22.0, 24.0, 30.0, 50.0, 57.0, 58.25, 58.6, 59.75, 64.0, 72.0, 76.0)
  were seen on the sheets but not detected. Visual count of distinct
  shots/plates: ~50 (estimate).
- Audio: 109 RMS onsets, ~55.4 BPM (rough autocorrelation estimate from
  `tools/audio_events.py` at 24fps; voice dominates so the BPM is not
  trustworthy as a music tempo). `audio_events.json` was not present in the
  workspace; the script was re-run on `assets/ref_audio.wav` into scratch.
- Speech: transcribed (English, 248 words, VO + talking head throughout).
- Sampling: contact sheets at 4fps (13 sheets, all viewed); cuts from
  native-fps scene detection; specific moments checked at native fps
  (0.60-1.50, 7.90-8.40, 10.30-11.10, 23.00-23.50, 52.80-53.30,
  62.20-63.90, 65.00-65.70, 66.80-67.40).

## What it is

A 78-second "3 years ago I was folding clothes at Zara" origin story told in
third person ("a kid went from...") with a twist reveal ("That kid was me")
and a comment-for-lead-magnet CTA ("comment DREAM"). The spine is a seated
talking head in a warm living-room set (red cushions, plants, lamp); every
sentence of the backstory cuts away to a *differently designed* plate:
paper-collage, 3D product shots, cork-board stickers, black-and-white
documentary footage, risograph travel posters. The edit is essentially a
mixed-media scrapbook where each beat of the story gets its own visual
language, glued together by one consistent subtitle style and a set of very
short (1-4 frame) flash/glitch/whip transitions.

Hook (0-2s): talking head says "Let me tell you a story" with the active
word highlighted yellow, and at 0.75s a 1-frame glitch + 1-frame ink-flash
throws us onto a cream paper plate where a red "STORY" assembles letter by
letter inside a Figma-style selection box. The design-tool UI chrome is the
hook: it signals "made by an editor" before the story even starts.

Speech (transcript, verbatim condensed): "Let me tell you a story of how
three years ago, a kid went from folding clothes in Zara to getting paid to
make videos anywhere in the world. At 17, he was obsessed with one thing
that nobody else took seriously, creating. He saved every dollar for one
PC... it was a way out. Within months, he [was] juggling Zara shifts with
paid filming and editing work. Then one random night, everything changed.
Waiting on his laundry, he films a Tide bottle in his room. 2.8 million
views! Client messages rolling in, even a client teaser video ending up on
the Times Square billboard. And right when it was working, he threw it all
away. 19, wrong crowd, wrong focus, until he's kneeling on a shoe store
floor... wearing the name tag he swore he'd never wear again. That broke
something in him. Not his spirit, but the version of him that chose
comfort, that chose the crowd. That version [died] on that floor. So he
started over, from zero. Sixth video blew up. First $10,000 a month, then
the same PC he saved for at Zara took him to Japan, Dubai, anywhere he
wanted. That kid was me. And now I help others find their own way out...
If this sounds like you, comment DREAM and I'll send you the exact posting
framework that got my sixth video to blow up."

## Timeline breakdown

| Time (s) | On screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-0.75 | Talking head (TH) on couch, warm practical light | Straight TH open, no intro | Words placed left/right of head, white bold sans; active word ("me") on yellow | VO from 0.0 |
| 0.75-0.83 | 1 frame horizontal datamosh smear, 1 frame white with black ink specks | Glitch + ink-flash transition, 2 frames total (native-checked) | - | (no onset detected; VO continues) |
| 0.83-2.00 | Cream paper plate with palm-leaf shadow and a large blurred head-silhouette shadow; footer: "2026" left, red gradient bar centre, "imzache" script right | Shadow-matte reveal; letters typed in one at a time, each with its own random rotation, inside a dashed selection box with square corner handles; at ~1.5s letters curl onto a circular path (1-2 frames) and a photo card (bedroom footage) replaces them in the same box | "STORY" red heavy condensed sans; "OF HOW / THREE YEARS" black heavy sans top-left, word-by-word | Onset 1.46 |
| 2.00-3.33 | Black frame, then bedroom wide (kid at desk) with large out-of-focus black ring shapes swinging in the foreground | Hard cut on black; foreground "bokeh object" parallax | "a kid" white bold small + "went / from" white heavy stacked bottom-right | Onset 1.92 |
| 3.33-4.08 | Top-down bedroom; small "IMZACHE" label | Cut | "Folding clothes" white bold + "ZARA" big yellow italic brush script + "at" | - |
| 4.08-6.50 | Fantasy collage: snow mountain, Tokyo tower, torii, pagodas, skyscrapers composited around him walking away from camera | Static composite plate with slow push; words pop in scattered | Yellow rounded handwritten font, each word rotated a few degrees; "the world" larger | Onset 5.54 |
| 6.50-7.50 | Framed graduation photo on a table under a spotlight; camera pushes into the frame until the photo fills | Push-in "enter the picture" transition | "At 17" small yellow, top | Onsets 6.63-6.83 |
| 7.50-9.00 | Portrait on purple scratched studio backdrop; 8.04 glitch frame, then tighter crop | Glitch punch-in (detections 8.04/8.08/8.13 = 3 one-frame events) | "he was" white hand font + "OBSESSED" yellow caps; "with one" white + "THING" red brush caps written on with blur | Onsets 7.71, 8.29 |
| 9.00-10.42 | Pull back out to the framed photo on the table | Reverse push (exits the picture) | "that nobody else / took seriously" ("seriously" yellow, bigger) | Onsets 9.13-9.29 |
| 10.42-10.67 | Silhouette at desk; 1 white matte frame, 2 ink/inverted frames, 1 white flash frame | 4-frame flash/ink transition (native-checked) | - | - |
| 10.67-11.17 | Hyperspace tunnel of red/purple light streaks, silhouette centred | Speed-ramp feel via streak background | "CREATING" 3D chrome/purple extruded letters with chromatic glow, per-letter jitter | - |
| 11.17-13.25 | B&W archival-look photo of hands reaching for a dollar bill, vignette, slow push | Still with Ken Burns | Small yellow-orange italic subtitle bottom-centre, word-additive ("He / He saved / He saved every") | Onsets 11.54-12.00 |
| 13.25-13.33 | Motion-blurred bill | Whip-pan transition (~2 frames) | - | Onset 13.58 |
| 13.33-17.50 | TH; 15.5 punch-in reframe; yellow hand-drawn arc stroke over face at ~16.25 | Jump-cut punch-in; caption group slides off left as next group enters right | Stacked left of head: white bold "To him, / it wasn't just a" + keyword "COMPUTER" / "WAY OUT" in yellow heavy condensed italic ~1.5x the white words; letter-scramble reveal on some words | Onsets 16.46-17.71 |
| 17.50-20.00 | Warm blurred close-up pulls out to become one panel of a 3D tri-fold booklet (Zara store, nightclub crowd, selfie panels); panels fold shut 19.0-20.0 | 3D layer fold / page-turn transition | Small yellow italic subtitle ("juggling Zara shifts / with paid filming and editing work.") | Onsets 17.96-18.92 |
| 20.00-21.40 | Dark desk lit by a lamp, him writing | Cut through dark | "Then / one / random / night" one word at a time; each word appears as yellow blocks that resolve into letters (scramble/decode) | Onsets 20.42-20.96 |
| 21.40-22.90 | Magnifying glass over a screenplay page; macro of typewriter text "(V.O.) everything changed." with ghosting | Macro insert, slow drift; grey streak whip out at ~22.75 | Screenplay page is the text | Onsets 22.04, 22.21 |
| 22.92-23.37 | Him on the floor in a corner, warm spotlight; 23.33 one white frame; hands-on-head shot | 1-frame (42ms) white flash cut (native-checked) | "Waiting on his" white + "laundry" yellow script | Onsets 23.08-23.29 |
| 24.00-26.83 | Black with golden ember/spark streaks (warp); Tide bottle spins in; phone mockup; camera flies into an IG profile grid | 3D type + product fly-throughs, "into the screen" move | 3D bubbly heavy rounded type with white-to-yellow/orange gradient faces and deep extrusion ("he films", "a", "tide bottle", "in his room") | Onset 24.25 |
| 26.83-28.21 | 1 black frame with tiny "2.8"; macro of phone screen pixels "2.8M" with eye icon, cyan cast | Macro "screen pixel" insert | Small subtitle "2.8 million views" | Onsets 27.00-27.67 |
| 28.21-33.33 | Kraft/cork board with window-blind shadow stripes drifting; DM chat bubbles and an IG logo sticker pop in; 30.0 pan right to a retro CRT TV sticker playing footage | Sticker pops (scale overshoot), gobo shadow drift, lateral pan | "CLIENT" huge dark-brown stamped/letterpress type; then white bold rounded words placed around the TV in an orbit ("even a client teaser video ending up on the Times Square Billboard"), upcoming words faint, spoken words solid | Onsets 28.38-29.88, 32.54 |
| 33.33-36.50 | House of matchsticks/cards on black; slow-mo ace of hearts falling, shallow DOF; fades to black | Slow-motion insert, fade | Small yellow subtitle | Onsets 33.63-35.50 |
| 36.62-38.96 | B&W nightclub crowd, sparklers, handheld; 38.5 a selfie clip of him at the shoe store pops in as picture-in-picture | Desaturated act starts; PiP inset | Subtitle "19 / wrong crowd" | Onsets 36.83-38.75 |
| 38.96-45.58 | B&W stockroom shoe, him kneeling, hands lacing shoes, him looking up | Handheld B&W, crushed blacks, grain; plain cuts | Subtitle only ("wrong focus", "until he's kneeling on a shoe store floor lacing a stranger's shoes, wearing the name tag") | Onsets 39.79-44.63 |
| 45.58-47.62 | Macro of name tag "Hello, my name is Zache", slow drift | Detail insert, hold 2s | Subtitle "he swore he'd never wear again." | Onset 47.79 |
| 47.62-49.00 | TH (colour returns) | Cut back to colour | "That BROKE something in him": "BROKE" as cracked/shattered 3D orange-yellow letters | Onset 48.04 |
| 49.00-50.00 | Black; a single glowing yellow flame centred | Symbolic insert | Subtitle "not his spirit" | Onset 49.17 |
| 50.00-53.03 | Dark room, him at PC in profile, slow push | Text-on-path: words land one at a time along a spiral around his head, each word rotated tangent to the curve | White bold sans with soft shadow | Onsets 50.25-50.92 |
| 53.03-54.25 | Image lifts milky over 2 frames, then pure white | Dip to white; "that" enters as 1 frame of blocky pixel-glitch letters, then clean black sans shrinking ~10% over 3-4 frames | Black small sans centred on white ("that version") | - |
| 54.25-55.25 | Black | Hard cut to black | "died on that floor." small white italic with glow; "on" flashes red briefly | - |
| 55.25-56.29 | 1 frame of dithered/halftone B&W image, then new TH (grey tank top, blinds, camera on table) | Halftone flash transition | "So he started over" ("started", "over" yellow; "over" italic script) | Onsets 55.42-55.92 |
| 56.29-57.04 | Same TH, hard punch-in with motion blur | Digital punch-in (~1.0 -> ~1.4 scale, estimate) | "from zero..." huge white heavy sans at bottom (first frame tinted yellow) | Onset 56.46 |
| 57.04-58.25 | Macro of a screen view counter, red/yellow bokeh | Number roll 4K -> 146K -> 245K -> 280K -> 295K | Subtitle "Sixth video blew up." | Onsets 57.33-57.79 |
| 58.25-59.75 | Black, "first" slides in with horizontal motion blur; grid background with green glow vignette; "$10,000" inside a glossy chrome pill, green digits rolling then white; "month" | Counter + glass pill UI | "first" white/yellow italic; "$10,000" white heavy in pill; "month" yellow italic | Onsets 58.42-59.25 |
| 59.75-62.58 | Purple RGB gaming PC, slow push; fan lights cut out at ~62.25 | "Lights off" motivated transition | Subtitle "Then the same PC he saved for at Zara took him" | - |
| 62.58-63.13 | 2 frames off-white paper; red band rises from bottom with motion blur; "JAPAN" and a black pagoda rise into place in ~3 frames; ink stroke + bird splatter drop in at +0.25s | Risograph collage card, masked rise-in (native-checked) | "JAPAN" red distressed heavy sans | Onset 63.42 |
| 63.13-63.75 | UAE flag halftone + photocopied Burj Khalifa (1 tilted entry frame), "DUBAI" distressed type; fades to black over ~2 frames | Hard cut card-to-card, threshold/halftone photo treatment | "DUBAI" distressed condensed | Onset 63.54 |
| 63.75-65.17 | Sepia desert, him arms out, back to camera | Slow push | "anywhere he wanted" with scramble reveal (yellow -> white) | Onsets 64.17-64.92 |
| 65.17-65.37 | 4 frames of brown/grey horizontal smear | Whip-pan transition, 4 frames (native-checked) | - | Onset 65.46 |
| 65.37-67.00 | Candle-lit desk, his face pixel-mosaic censored, then close-up reveal | Mosaic "identity hidden" -> reveal | "THAT / KID / WAS / ME" super-condensed cream letters, stacked and interlocked, KID rotated 90 degrees, built ~1 letter per frame | Onsets 65.71-66.79 |
| 67.00-67.37 | 4 frames cream/black whip smear; TH lands defocused and racks sharp over ~5 frames | Whip + focus-pull landing (native-checked) | - | Onset 67.33 |
| 67.37-71.50 | TH | Plain hold | Small yellow italic subtitle only ("and now I help others find their own way out... is not finished") | Onsets 67.88-70.58 |
| 71.50-75.75 | Whip (~2-3 frames) to closer TH; 1-frame defocus between caption groups | CTA captions scattered around the head; "DREAM" pops up from below; huge "DREA..." scrolls up from the bottom edge | White bold sans + yellow emphasis ("sounds", "you" italic); "comment" yellow heavy condensed with glow; "DREAM" in quotes, 3D bubbly yellow/orange extruded with blue-ish rim glow; "EXACT" yellow heavy italic | Dense onsets 71.92-75.50 |
| 75.75-77.75 | Black frame, then a 3D-floating collage of his own IG thumbnails ("CREATIVITY is DEAD", "how to Film Yourself?"), push into one thumbnail with bloom | Proof-of-work collage outro | Subtitle "that got my sixth video to blow up" | Onset 76.88 |

## Techniques observed

### 1. One visual language per story beat (mixed-media scrapbook)
Where: the whole backstory 0.75-67.0s. Paper/Figma (0.8), bedroom
footage (2.0), fantasy collage (4.1), framed photo (6.8), hyperspace 3D
(10.7), archival B&W still (11.2), 3D folding booklet (18.0), screenplay
macro (21.4), 3D product type (24.0), cork board stickers (28.2), B&W
documentary (36.6), risograph posters (62.6).
How (AE/CapCut/Premiere): build each beat as its own precomp with its own
background texture and type treatment; keep ONE constant across all of
them (the small yellow italic subtitle). In CapCut, use separate compound
clips per beat with overlay textures; in Premiere, nested sequences.
How (repo pipeline): in the beat sheet (`edit-planning`) give every beat a
`look` field (paper, archival, 3D-type, corkboard, doc-BW, riso) and map
each look to a scene template in the renderer (`deterministic-render`);
the caption layer is a global track on top that never changes style.

### 2. Micro transitions: 1-4 frame flash, glitch, ink, whip
Where: glitch+ink 0.75 (2f), white matte/ink 10.42 (4f), single white frame
23.33 (1f), milky dip 53.03 (2f + white), halftone frame 55.25 (1f),
whips 13.25 (~2f), 65.17 (4f), 67.0 (4f).
How (AE/CapCut/Premiere): place a 1-frame solid white or a 1-frame ink
texture on the cut; for whips, offset + directional blur on the last 2
frames out / first 2 frames in (or CapCut "Whip" transition trimmed to
4 frames). Glitch: 1 frame of displacement/datamosh (AE "Wave Warp" +
"Channel Shift" or a stock glitch overlay).
How (repo pipeline): a transition table in the edit spec keyed by frame
count: `flash(1)`, `ink(2)`, `glitch(1)`, `whip(4, dir)`; render as
generated frames (solid white, noise-thresholded ink, horizontal smear =
frame shifted + motion-blur kernel). Never let any transition exceed 4
frames at 24fps in this style.

### 3. Design-tool UI as graphic (selection box, handles)
Where: 0.83-2.0, "STORY" typed inside a dashed bounding box with corner
handles; a photo card then occupies the same box.
How (AE): shape layer rectangle with dashed stroke + 4 small squares
parented to its corners; per-character text animator with "Rotation"
randomised (Wiggly selector off, use expression `seedRandom(index,true);
random(-12,12)`) and Opacity revealed by index. CapCut: import a PNG of the
handles and keyframe; type letters as separate text layers.
How (repo pipeline): `kinetic-typography` per-glyph layout with a seeded
random rotation per glyph; draw the selection box as an SVG overlay sized
to the text bbox + padding.

### 4. Text on a path that wraps the subject
Where: 50.0-53.0 (spiral around his head); 30.0-33.3 (orbit around the TV).
How (AE): text layer with a mask path set as "Path Options > Path", animate
"First Margin" per word or reveal words with an opacity range selector
driven by the VO timings. CapCut has "Curve" text only (single arc), so
place words individually.
How (repo pipeline): compute a spiral/ellipse parametrically, place each
word at arc-length positions, rotate each word to the tangent, reveal at
word timestamps from the transcript (`captions` word timings).

### 5. Two-tier caption system: designed keywords vs. plain subtitles
Where: high-energy beats get designed keywords placed around the head
(0.0, 13.3-17.5, 47.6, 55.5-57.0, 71.5-75.7); everything else (most of the
montage, all of the B&W act, the reflective close) gets a small
yellow-orange italic subtitle bottom-centre, additive word-by-word.
How (AE/CapCut): two caption presets; the subtitle preset is auto captions
restyled; the keyword preset is manual. Rule observed: designed type only
when the VO is energetic; subtitle-only when the story is sad (36.6-47.6).
How (repo pipeline): `captions` with an `emphasis_mode` per beat:
`subtitle` (small, additive, bottom) vs `designed` (placed, mixed sizes,
yellow keyword). Keyword detection = noun/number/adjective in the beat's
key phrase, chosen in the beat sheet, not automatically.

### 6. Colour-drop act for the low point
Where: 36.62-47.62, full black-and-white with crushed blacks and grain;
colour returns on the cut to the TH at 47.62.
How (AE/Premiere): adjustment layer with Lumetri saturation 0, contrast up,
grain; CapCut: "B&W" filter + grain. Cut the adjustment exactly at the act
boundary.
How (repo pipeline): per-beat grade LUT (`colour-theory`), grade `doc_bw`
applied to a whole act range.

### 7. Counters and UI proof
Where: views 4K -> 295K (57.0-58.2); "$10,000" pill with rolling digits
(58.6-59.5); "2.8M" pixel macro (27.0).
How (AE): Slider Control -> text expression with `Math.round` and "K"
suffix, eased; glass pill = rounded rect with gradient + inner glow + specular
stroke. CapCut: number counter text template.
How (repo pipeline): `motion-graphics` counter component (start, end,
format, ease); pill component with gradient fill and highlight stroke.

### 8. Risograph/paper collage cards with masked rise-in
Where: JAPAN 62.58-63.13, DUBAI 63.13-63.75.
How (AE): paper texture BG; red band and cutouts on separate layers rising
from below a horizon mask over ~3 frames with motion blur; halftone the
photo (Effect > Color Halftone or Threshold + noise); ink splatter PNG drops
in 6 frames later. Each card ~0.55s.
How (repo pipeline): card template `riso_card(country, colour_pair,
cutout)` - threshold/halftone the cutout image with ffmpeg/PIL, compose on
paper scan, animate y from +20% to 0 over 3 frames with a blur.

### 9. Mosaic-to-reveal for the twist
Where: 65.37-67.0, his face pixelated while "THAT KID" builds, then a
close-up reveal for "WAS ME".
How (AE): Mosaic effect on a tracked mask over the face; cut to the clean
close-up on the reveal word. CapCut: Mosaic effect + mask.
How (repo pipeline): box blur/pixelate a tracked rect (static rect is
enough here, the shot barely moves).

## Typography & colour

- Designed keywords: heavy condensed italic caps (look-alike: Anton or
  Bebas Neue with faux italic) in yellow; supporting words in a bold
  geometric sans (look-alike: Montserrat ExtraBold / Poppins Bold) in white.
  Keyword cap height roughly 1/8-1/6 of frame height; supporting words
  ~1/3 of that (estimates from sheets).
- Subtitle: small italic sans (look-alike: Inter/Helvetica Italic), cap
  height ~1/45 of frame height (estimate), yellow-orange, bottom-centre,
  no box, no stroke.
- Script accents: yellow brush script ("ZARA", "laundry", "over").
- Display one-offs: 3D bubbly extruded rounded type (look-alike: Lilita
  One / Bowlby One with bevel+extrude), super-condensed stacked type
  (look-alike: Druk Condensed / League Gothic) for "THAT KID WAS ME",
  stamped letterpress "CLIENT".
- Colours (sampled with PIL from single frames; estimates): keyword yellow
  #E5D132 to #F8FA46 (CTA), #D7AE34 (COMPUTER, warmer); subtitle
  yellow-orange ~#AE8847-#C2903A (thin text, anti-aliasing darkens it);
  STORY red ~#A05142 on cream paper #F4EECB-#FBF6D5; JAPAN red #ED5C4A on
  paper #EBE6DC; UAE card green #2B8D55 + red #D71540; BROKE orange
  #D76615; B&W act greys #7E7D7D on #060606.
- Grade: warm practical-lit TH (orange lamps, red cushions, deep shadows),
  backstory alternates warm amber and desaturated/B&W; blacks are crushed
  everywhere; light grain on the archival and B&W plates.

## Pacing numbers worth stealing

- Average detected shot length: 2.43s (32 detected shots / 77.75s); with
  the ~50 visual plates counted from sheets, ~1.6s per plate (estimate).
- Fastest run: 62.58-63.75, two full designed cards in 1.17s (~0.55s each).
- Longest holds: TH 67.4-71.5 (~4.1s, reflective close), TH 13.3-17.5
  (~4.2s, with internal punch-in at 15.5), cork board 28.2-33.3 (~5.1s,
  but with constant sticker pops and a pan inside).
- Transitions: 1 frame (white flash, halftone, glitch), 2 frames
  (glitch+ink, milky dip), 4 frames (white/ink cluster, whips). Nothing
  longer than ~0.17s, apart from the one fade to black at 36.0-36.5.
- Text build speed: condensed stacked type ~1 letter per frame at 24fps;
  "STORY" ~2-3 frames per letter (estimate); word-additive subtitle tracks
  speech.
- Rack-focus landing after a whip: ~5 frames to sharp.
- Act lengths: hook 0-2.0; rise 2.0-33.3 (31s); fall 33.3-49.0 (16s);
  comeback 49.0-67.0 (18s); close + CTA 67.0-77.75 (11s).

## Audio / sound design

- VO is wall-to-wall (transcript covers 0.0-77.6s); the music bed sits low
  under it. 109 RMS onsets over 77.75s (~1.4/s), mostly syllable peaks.
- Onsets cluster where the edit is busiest: 27.0-27.7 (the "2.8 million"
  reveal), 40.4-41.1, 63.4-68.9 (the Japan/Dubai/"that kid was me" run,
  onsets every ~0.5s: 64.17, 64.92, 65.46, 65.71, 66.25, 66.79, 67.33,
  67.88 - a regular ~0.54s spacing that reads as a beat, ~111 BPM if real;
  estimate), and the CTA 71.9-75.5.
- Several transitions have no detectable onset (0.75, 10.42, 23.33,
  53.03): whatever whoosh/glitch SFX exist are quieter than the VO peaks.
  Listen before assuming; the numbers alone cannot confirm SFX.
- The near-silent black cards (49.0 flame, 54.25 "died on that floor")
  read as deliberate breathing room (no onsets 50.9-55.4).

## Step-by-step recreation plan

1. Write the script in third person with a twist line ("That kid was
   me") at ~85% of runtime, and a keyword CTA at the end.
2. Record the TH in one warm practical-lit set; record a second set (or
   outfit) for the "started over" beat to signal a new chapter.
3. Split the script into ~20 beats (one per sentence). For each beat
   assign a look: paper/UI, collage, framed photo, 3D type, archival
   still, cork board, B&W doc, riso card, black card.
4. Build the global subtitle track first from word timestamps: small
   yellow-orange italic, bottom-centre, word-additive.
5. Build designed keyword captions only for energetic TH beats: white
   bold sans + one yellow condensed keyword ~1.5x larger, placed beside
   the head, letter-scramble or pop reveal.
6. Build each beat plate (2-5s, or ~0.55s for list items like
   Japan/Dubai) with its own texture, and a slow push (~3-5% over the
   shot) on every still.
7. Join plates with 1-4 frame transitions only: white flash (1f), ink
   or glitch (1-2f), whip with directional blur (4f) + 5-frame focus
   pull on landing.
8. Grade the low-point act B&W with crushed blacks + grain; return to
   colour on the cut back to TH.
9. Add counters (views, money) with eased number rolls, and one
   text-on-path moment wrapping the subject for the emotional line.
10. Twist: pixelate the face while "THAT KID" builds; reveal on "WAS ME".
11. CTA: 3D extruded keyword in quotes ("DREAM"), then a proof collage
    of past thumbnails pushing in with bloom for the last 2s.
12. QA: check every transition is <= 4 frames at 24fps and every caption
    clears the bottom strip.

## Which skills in this repo apply

- `edit-planning` - beat sheet with a per-beat `look` field and act timings.
- `captions` - two-tier system (subtitle track + designed keywords).
- `kinetic-typography` - per-glyph rotation, text-on-path, condensed
  stacked type built letter by letter.
- `motion-graphics` - counters, glass pill, stickers, selection-box UI,
  3D booklet fold, riso cards.
- `colour-theory` - single yellow accent + per-act grade (warm vs B&W).
- `audio-sync` - word timings for subtitle reveals; transitions placed on
  VO phrase boundaries rather than music onsets.
- `deterministic-render` - generated 1-4 frame transitions and plate
  templates.
- `reference-deconstruction` / `video-reverse-engineering` - note that
  threshold-0.3 scene detection under-counts designed-plate edits like
  this one; verify on sheets.
- `qa-and-delivery` - frame-count check on transitions.
