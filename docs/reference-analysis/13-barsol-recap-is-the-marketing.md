# Study: barsolmedia - "the recap is the marketing" event-recap pitch (talking head + flash-transition chain)

- Reel: https://www.instagram.com/barsolmedia/reel/DcW33C-zyaN/
- Format: 720x1280 @ 30fps (native vertical 9:16), 32.33s, 970 frames
- Cuts: 28 detections at native fps (threshold 0.3): 3.80, 6.47, 9.40, 9.43, 9.47, 9.57, 9.60,
  9.67, 12.23, 13.07, 13.93, 14.07, 14.13, 14.17, 14.23, 15.90, 17.57, 17.63, 21.83, 21.90,
  22.07, 23.50, 23.57, 24.43, 25.47, 26.33, 26.40, 26.47s. Most are frames inside multi-frame
  transitions (9.40-9.67, 13.93-14.23, 21.83-22.07, 26.33-26.47), so by eye there are ~19
  distinct sections before the outro (table). Changes the detector missed: 2.83 (hard cut to a
  wider angle), 5.77 (cut under a bloom), 19.80 (whip), 21.10 (blur dissolve).
- Audio: 58 RMS onsets from `/workspace/work/editref_s10/barsolmedia_DcW33C-zyaN_events.json`,
  "225 BPM" estimate (meaningless - speech density). Strongest onset 9.567s (18.5k RMS, ~1.6x
  any other) sits inside the 9.40-9.67 flicker transition. Not listened to.
- Speech (`/workspace/web/downloads/DcW33C-zyaN.en.srt`, one block 0.00-28.96): "You thought the
  win was filling the room? Wrong. The win is what the room does for you after. The recap is
  what sells the next event. It recruits sponsors, it convinces venues to give you a better
  deal. The Recap is not a bonus. It's not if extra budget allows. It is the marketing.
  Everything else was just production. Next event we're in the room. DM us the date." (On-screen
  caption reads "Dm us to date".)
- Sampling: all 6 contact sheets viewed (4fps, 0-32.33s). Native-fps 18-frame strips viewed at
  0.80-1.37, 2.50-3.07, 5.50-6.07, 6.30-6.87, 9.30-9.87, 12.97-13.53, 13.97-14.53, 15.70-16.27,
  17.40-17.97, 19.50-20.07, 20.90-21.47, 21.70-22.27, 23.37-23.93, 26.20-26.77, plus a 10fps
  strip 27.90-29.60. Colours sampled from full-res frames at 2.3, 6.9, 10.0, 13.3, 16.8, 18.8,
  22.9, 25.0, 30.5s (8-level quantised). Timings outside the strips are at 0.25s resolution.

## What it is

A Barsol Media agency ad aimed at event organisers. Same studio, chair, laptop and visual
language as study 12 (dark red set, orange chair, practical bulbs, a blue spot, crimson/oxblood
accent): one host delivers a 28s argument that the recap video is the real marketing, and every
sentence gets its own device - a 3D poster flying out of the wall, torn-paper "WRONG", a pile of
event-photo cards, an LED "SPONSORS" screen, white-cyc cutaways with a red thread line, 3D
sticker labels, giant letters rising behind her, a neon "MARKETING" - joined by a chain of
2-10-frame flash, bloom, silhouette and whip transitions. Ends with a lights-out fade into a
~3s logo card.

Hook (0-2.83s): a provocation in the first line ("You thought the win was filling the room?").
At ~0.75 a thumbnail poster is visible on the wall behind her shoulder; at 1.27 it flies forward
and scales up behind her in 3D with motion blur, landing as a full poster with "WIN" in giant
condensed letters and a fake UI transform box and mouse cursor - the visual equivalent of
"let me show you something". Then a hard "Wrong." beat at 5.6s gets a bloom cut and torn-paper
type.

## Timeline breakdown

| Time | What's on screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-1.27 | Wide: host seated in orange chair, laptop on lap, red-lidded cup; dark red wall, yellow couch left, plant right, two practical bulbs, blue spot upper left. From ~0.75 a small poster thumbnail sits on the wall behind her left shoulder | Talking head; poster placed behind subject (roto) | Small poster text only | Onsets 0.17, 0.40, 0.70, 0.83, 1.03 |
| 1.27-1.40 | The thumbnail swings forward and scales up behind her in ~4 frames, perspective-turned, heavy motion blur | 3D layer fly-in behind subject | "You thought" serif visible on the poster | Onset 1.57 just after |
| 1.40-2.83 | Poster now fills the space behind her: first white with black outlined condensed "WIN" and a mouse-pointer arrow (seen on the sheet ~1.5), then red with giant dark-red "WIN"; a thin white bounding box with red corner dots frames it (held through 2.80) | Fake design-UI frame (bounding box + cursor) + colour change, behind subject | White serif italic "You thought" left of her head, "was filling the Room" right of it ("Room" larger), soft shadow | - |
| 2.83-3.80 | Wide 'behind the scenes' angle from the left: teal and red walls, a spotlight on a rig and a big softbox edge in frame, a stand in the foreground; she gestures with the cup | Hard cut at 2.83 (missed by the detector) | - | - |
| 3.80-5.63 | Low-angle close-up, she sips through the straw, eyes rolling up, practical bulb overhead | Cut | - | - |
| 5.63-5.77 | 5.63 one dark frame; 5.67-5.70 face blooms to white; 5.73 blur | Exposure dip -> bloom -> blur (~4 frames) hiding the cut | - | - |
| 5.77-6.43 | Wide again but the room behind her is darkened and desaturated (she stays in colour); a white torn-paper blob grows behind her head 5.80-5.97 and resolves into "WRONG" in red torn-paper letters across the top ~40% | Background desaturate/darken + torn-paper reveal behind subject (~6 frames) | "WRONG" red torn paper on white paper, striped texture | Onsets 5.83, 6.00 |
| 6.43-6.47 | Horizontal smear left | Whip pan (~2 frames) | - | - |
| 6.47-9.40 | Host standing on a beige textured paper backdrop (cutout with soft shadow); rounded photo cards of event footage (party, DJ, cars, yacht) pop in behind her one by one, each flashing as a blank white card for 1 frame then filling with the photo | Card-pile build behind subject; white-frame pop per card | "The" small white rotated; "win" red heavy lowercase with dark drop shadow; "is" small; "what the" white; "ROOM" red serif italic with shadow; "does for" rotated; "AFTER" white distressed caps with dark outline; small red "you" | Onsets 6.60, 6.80, 6.87, 7.60, 8.27 |
| 9.40-9.67 | 9.40 background flips dark grey; 9.43-9.47 light grey with blank white cards; 9.50-9.53 host becomes a light-grey silhouette; 9.57 single card with B&W party photo on light grey; 9.60 blank glowing white card on black; 9.63 photo card on light grey; 9.67 settles on dark | ~8-frame flicker transition alternating light/dark grounds, the card pile collapses into one card | - | Strongest onset 9.567 |
| 9.67-12.23 | Black/charcoal ground; one rounded-square card with event clips cutting inside it every ~0.25-0.5s (B&W dancing woman, blue-tinted dancer, man with chain, cyan crowd with a light-arc swoosh) | Card-as-window montage | "The" white + "RECAP" giant dark-red condensed with 3D extrusion at top; small "is sells what"; "the next"; "EVENT" bold italic white with black stroke label | Onsets 9.83, 9.97, 10.17, 10.50, 10.73, 10.93, 11.77 |
| 12.23-12.97 | Side angle of the seated host from the right, teal wall, yellow couch, rig visible; enters blurred, sharp by ~12.5 | Cut with blur-in | "It" small white + "RECRUITS" red bold on an arc, tilted | Onsets 12.33, 12.50, 12.77 |
| 12.97-13.07 | Vertical smear | Vertical whip (~3 frames) | - | - |
| 13.07-13.93 | Black ground with thin red lines; a red LED/dot-matrix panel drops in from the top with vertical blur (13.07-13.13), settles 13.17 and drifts down; barrel/CRT-style rounded vignette; the "P" tips over ~13.4 | Dot-matrix screen graphic + drop-in + letter fall | "SPON / SORS" dot-matrix, "S"/"O"/"S" red, others white; tiny UI label top-left and logo mark top-right | Onset 13.27 |
| 13.93-14.23 | 13.97 white line strokes on the screen; 14.00-14.03 the screen blooms to a glowing white rectangle; 14.07-14.10 glowing white silhouette of the next shot's figure on black; 14.13 black silhouette on white; 14.17-14.20 figure on mid-grey; 14.23 figure on near-white | ~9-frame bloom -> silhouette -> invert -> settle transition | - | Onset 14.17 |
| 14.23-15.73 | MCU of a woman on a white/very light pink cyc (hair down, round-neck top - may be a different presenter or the host restyled; not certain); a thin dark-red line curves behind/around her | White-cyc cutaway + animated red line | "It" black; "convinces" black typing on; "VENUES" red heavy condensed; blurred ghost duplicates of the words trail behind them | Onsets 14.40, 14.53, 14.63, 15.07 |
| 15.73-15.93 | Incoming profile shot slides in from the right and pushes the old frame left; the red line stays continuous across | Horizontal push (~6 frames) | Old captions slide out with the frame | - |
| 15.93-17.57 | Host in profile (ponytail, zip top) on the white cyc, red line looping around her shoulder | Cutaway | "to give you" letters fly in individually on an arc with blur ("you" big black); "a better DEAL", "DEAL" giant dark-red condensed vertical, dropping with vertical blur | Onset 16.03 |
| 17.57-17.73 | 17.57-17.60 outgoing smears left; 17.63 incoming close-up arrives heavily blurred, sharp by ~17.73 | Whip-pan transition (~5 frames) | - | Onsets 17.73, 17.93 |
| 17.63-19.73 | Close-up of host from her left, red wall with red/cream patterned panels | Talking head + 3D sticker stack | Stacked labels on a diagonal: "The" white on dark red pill; "RECAP" red on white 3D tile; "is", "not" white on red tilted pills; "a"; "BONUS" big red-on-white 3D tile slides in with motion blur (~19.0); tiles have drop shadows | Onsets 18.27-18.77 |
| 19.73-19.90 | Outgoing smears left (19.73-19.77); incoming medium shot slides in blurred (19.80), sharp ~19.90 | Whip pan (not detected) | Stickers smear out | Onset 19.90 |
| 19.80-21.07 | Medium shot, host seated, red wall, blue spot | Talking head | "It's" white with glow + "NOT" red behind it; "if" small; "budg..." white; "EXTRA" red bold italic | Onsets 20.10-20.90 |
| 21.07-21.13 | Directional blur on outgoing, then a desaturated, violet-tinted double exposure of outgoing + incoming | Blur + tinted cross-dissolve (~3 frames) | Captions carried in the blend | - |
| 21.13-21.83 | Wide, background desaturated and darkened (she stays in colour), violet lights; giant letters of "ALLOWS" rise one by one behind her, grey then red | Background desaturate + letters rising behind subject (roto) | "ALLOWS" huge red condensed, staggered per letter | - |
| 21.83-22.07 | 21.83-21.87 background replaced by white, "ALLOWS" gets a diagonal light sweep; 21.90 "ALLOWS" turns glowing white on dark; 21.93 host is a glowing white silhouette; 21.97 incoming high-angle host on white with RGB split; 22.00-22.03 incoming host as glowing white silhouette on a dark red stage; 22.07 clean | ~8-frame white-ground / glow-silhouette transition | - | Onset 22.07 |
| 22.07-23.47 | High-angle full body on a dark stage with red floor glow, hand on chin | New set-up | "It", "is", "the" white, each appearing with a glow flash; "MARKETING" red neon condensed italic with strong red glow behind her; then "It is the" stacked above, glow settles | Onset 22.43 |
| 23.47-23.60 | 23.47 dark dip; 23.50-23.53 whole frame blooms (white/red glow); 23.57 near black | Dip -> bloom -> dip (~4 frames) | - | - |
| 23.60-24.43 | Wide, front, lights back on (red wall, yellow couch); enters slightly soft | Cut | "Everything" white letter-spaced on an arc over her head; "else" larger | Onset 23.67 |
| 24.43-25.47 | MCU three-quarter from right, red patterned wall | Cut | "was just" small white lowercase; "production" red heavy rounded with dark outline/shadow | Onset 24.93 |
| 25.47-26.30 | Wide side angle, teal-lit, light stands and a big softbox visible | Cut | "Next" white rotated diagonally; "EVENT" white bold on an arc | Onsets 25.53, 25.63, 25.87, 25.97 |
| 26.30-26.47 | 26.30 a white neon streak whips across; 26.33-26.37 red/white curved light leak over the outgoing; 26.40 incoming with horizontal red/white streaks; 26.43 near-white; 26.47 clean | Light-streak + leak transition (~6 frames) | - | - |
| 26.47-28.20 | Wide, front, seated, lights on | Talking head | Style drop: plain white sans, one or two words at a time at chest level: "we're", "in", "the room", "Dm us", then bold "to date" | Onsets 26.67, 27.80, 27.97 |
| 28.20-28.90 | Background goes dark first (28.2-28.4) while she stays lit, then she fades out (28.5-28.9); a white light orb floats down | Lights-out fade, background before subject | "Dm us / to date" fades with her | - |
| 28.90-29.40 | Black, single orb drifting | Hold | - | Onsets 28.97, 29.30 |
| 29.40-32.33 | Black: "BARSOLMEDIA" condensed logotype glitches in with a red bar (29.40-29.60), pink/white orbs; a red/white "B" bracket icon appears ~30.5; email and website small below (from sheets) | Glitch logo in + ~2.9s hold | Condensed caps logotype | - |

## Techniques observed

### 1. Transition chain: every scene change is a 2-10 frame "event"
- Where: 2.83 (plain hard cut), 5.63 (dip/bloom), 6.43 / 12.97 / 17.57 / 19.73 (whips), 9.40 (flicker), 13.93
  (bloom -> silhouette -> invert), 15.73 (push), 21.07 (tinted blur dissolve), 21.83 (white
  ground -> glow silhouette), 23.47 (dip/bloom/dip), 26.30 (light streak + leak), 28.2 (lights
  out). Plain hard cuts are the exception: 2.83, 3.80, 12.23, 24.43, 25.47.
- AE: whips = Transform with Shutter Angle 360+ or Directional Blur keyed over 2-3 frames each
  side; bloom = Exposure +2-4 / Glow on 1-2 frames; silhouette = matte filled white + Glow;
  invert = Invert on 1 frame. CapCut: "Whip", "Flash", "Blur" transitions trimmed to 0.1-0.2s,
  plus "Invert" effect on single frames. Repo: a `transition_library` with frame-exact recipes
  (whip = `tblend`/directional blur on 2+2 frames; bloom = `eq=brightness`/`gblur` stack;
  silhouette = segmentation mask * white + blur glow).

### 2. Text and objects behind the subject (roto)
- Where: poster (0.75-2.83), "WRONG" (5.8-6.4), card pile (6.5-9.4), "ALLOWS" (21.1-21.8),
  "MARKETING" (22.1-23.5).
- AE: Roto Brush on the host; plate -> graphic -> roto. CapCut: duplicate clip with "Remove
  background" above the graphic. Repo: per-shot person matte cached, composite `bg -> gfx -> fg`.

### 3. Background desaturate/darken behind a full-colour host
- Where: 5.77-6.43, 21.13-21.83, and the lights-out ending (28.2-28.9: background darkens before
  she does).
- AE: inverted roto matte on an adjustment layer with Hue/Saturation (sat -100) + Curves down.
  Repo: apply `hue=s=0` + `eq=brightness` through the inverted person mask.

### 4. Poster fly-in with fake design-UI
- Where: 0.75-2.83. Poster starts as a small thumbnail on the wall, swings forward and scales up
  in ~4 frames with motion blur, then shows a transform box with red corner handles and a mouse
  cursor while it changes from white to red.
- AE: 3D layer with Y-rotation + Scale keyframes, motion blur on; shape-layer box + handles;
  cursor PNG with a short position move. Repo: perspective-warped layer animation + SVG overlay.

### 5. Card pile with white-frame pops, then a card-as-window montage
- Where: 6.5-9.4 (cards pile behind her, each enters as a blank white card for one frame),
  9.67-12.23 (single rounded card cycling event clips every ~0.25-0.5s under a 3D "RECAP").
- AE: rounded-rect precomps, first frame of each filled white; for the montage, sequence clips
  inside one precomp. Repo: card layer with `frame0=white` flag; montage = concat of short
  clips masked by a rounded rect.

### 6. Dot-matrix LED screen
- Where: 13.07-13.93. Red panel with dot-matrix "SPON/SORS", barrel vignette, thin red lines,
  vertical drop-in, one letter tipping over.
- AE: text + CC Ball Action or a dot-grid Track Matte, Optics Compensation for the barrel; drop
  with Position + motion blur. Repo: render text, multiply by a dot-grid mask, lens-distort.

### 7. White-cyc cutaways with a continuous red thread line
- Where: 14.23-17.57. A thin dark-red curve wraps behind/around her and survives the push
  transition into the profile shot. Words carry blurred ghost echoes ("VENUES") or fly in
  letter-by-letter on an arc ("to give you").
- AE: Trim Paths on a bezier stroke, roto to pass it behind; Echo effect on text. Repo: SVG
  path animation over the cutout; echo = 3-4 offset, blurred, lower-opacity copies.

### 8. 3D sticker labels stacked on a diagonal
- Where: 17.63-19.73 ("The RECAP is not a BONUS"). Pills/tiles with extrusion and drop shadow,
  red-on-white and white-on-red alternating, the payload tile ("BONUS") slides in with blur.
- AE: text in rounded-rect shape layers, Bevel Alpha / CC Cylinder or duplicated offset layers
  for depth, Drop Shadow. Repo: `kinetic-typography` sticker component.

### 9. Neon word behind subject
- Where: 22.07-23.47 ("MARKETING"). Red condensed italic with a wide red glow on a dark stage;
  connector words pop with a brief glow flash.
- AE: Glow x2 or Deep Glow on red text behind the roto. Repo: two-pass additive glow.

### 10. Style drop for the CTA + lights-out outro
- Where: 26.47-28.9. Captions switch to plain white sans, 1-2 words at a time; then the room
  goes dark before she does, an orb drifts down, black, glitch-in logo. Same strategy as study
  12 (plain CTA, glitch logo), but here the outro uses a "lights off" fade instead of a fade to
  black.

## Typography & colour

- Display: tall condensed grotesque caps for punch words ("WIN", "ALLOWS", "MARKETING",
  "DEAL", "RECAP"; look-alike: Bebas Neue / Anton / Druk Condensed), sometimes extruded or
  neon. Heavy rounded sans for lowercase punch words ("win", "production"; look-alike: Poppins
  ExtraBold / Montserrat Black) with dark outline or shadow. Serif italic for "ROOM" and the
  poster text (look-alike: Playfair Display Italic). Distressed caps for "AFTER". Dot-matrix
  for "SPONSORS". CTA and connectors: clean geometric sans (look-alike: Poppins Medium; "to
  date" in Bold).
- Arc layouts for running captions ("RECRUITS", "to give you", "Everything else", "EVENT").
- Sizes (estimates from sheets, % of 1280px height): connectors 2.5-3.5%; arc captions ~4-5%;
  punch words 8-12%; "WRONG"/"ALLOWS"/"MARKETING" behind-subject words 20-40% of frame height.
- Colours (sampled, 8-level quantised):
  - Accent oxblood/crimson `#780800`-`#800808` (poster at 2.3s, "win" at 6.9s, "MARKETING" at
    22.9s, logo bar at 30.5s); brighter `#980800` on "production" (25.0s); thread line /
    "DEAL" `#701818`-`#702020`; LED panel reds `#702828`.
  - Beige paper backdrop ~`#988D7D` (corner mean at 6.9s); white cyc ~`#EFE6E5` (16.8s).
  - LED white `#F8F8F8`; text white `#FFFFFF`-ish; outro black `#050404` mean.
  - Studio frame means: `#3B2328` (2.3s), `#2B1416` (22.9s dark stage).
- Grade: low-key, warm red set with a cool blue spot; the white/beige cutaways are the only
  high-key frames and act as palate cleansers.

## Pacing numbers worth stealing

- ~19 sections in 29.4s before the outro -> ~1.55s average section (estimate; 28 detector hits
  include transition frames).
- Transitions: whip 2-5 frames; dip/bloom 4 frames; flicker 8 frames; bloom-silhouette-invert
  9 frames; white-ground/glow-silhouette 8 frames; light-streak leak 6 frames; push 6 frames.
- Poster fly-in: ~4 frames. Torn-paper reveal: ~6 frames. Card pop: 1 white frame.
- Card montage inside "RECAP": a clip every ~0.25-0.5s (from sheets).
- Captions: 1-3 words per beat; behind-subject words hold 0.7-1.4s.
- Outro: background dark ~0.2s, subject fade ~0.4s, black ~0.5s, logo hold ~2.9s.

## Audio / sound design

- VO-led. Onset clusters line up with graphic beats: 0.17-1.57 (poster fly-in), 5.83/6.00
  ("Wrong" bloom + torn paper), 9.567 (the loudest event, on the flicker transition - very
  likely a hit/impact SFX), 9.83-11.77 (card montage), 17.73/17.93 (whip into stickers),
  25.53-25.97 ("Next EVENT"). Treat SFX placement as likely, not verified by ear.
- Speech is cut tight; the "Wrong." beat at ~5.6 is given its own visual punctuation.

## Step-by-step recreation plan

1. Shoot the host in the dark red set (wide front, low-angle close, side angles, high-angle
   stage set-up) plus a standing pass on a beige backdrop and on a white cyc (front + profile).
2. Edit the VO tight; mark one device per sentence.
3. Roto every shot that gets graphics behind her; cache the mattes.
4. Hook: poster thumbnail on the wall, 4-frame 3D fly-in, fake transform box + cursor, colour
   flip to red "WIN".
5. "Wrong": 1 dark frame + 2 bloom frames into a desaturated wide; torn-paper "WRONG" grows
   behind her in ~6 frames.
6. Build the transition library (whip, dip/bloom, flicker, bloom-silhouette-invert, white
   ground + glow silhouette, light streak + leak) and give every section change one.
7. Graphic devices: card pile with white-frame pops; RECAP card montage; LED "SPONSORS";
   white-cyc red thread line with echo text; 3D sticker stack; rising "ALLOWS"; neon
   "MARKETING".
8. Keep oxblood `#780800` as the only saturated accent; use white/beige cutaways as relief.
9. CTA: switch to plain white sans, 1-2 words per beat.
10. Outro: darken the background, then the subject; orb drift; glitch logo; ~3s hold with
    contact details.
11. QA: check the caption text against the VO (reference shows "Dm us to date" for "DM us the
    date"), check roto edges on every behind-subject graphic.

## Which skills in this repo apply

- `reference-deconstruction`, `video-reverse-engineering` (transition frames inflate the cut
  count; count sections by eye)
- `kinetic-typography` (behind-subject words, arc captions, sticker labels, echo text)
- `motion-graphics` (poster fly-in, card pile/montage, LED screen, thread line, light leaks)
- `captions` (word timing, CTA style drop), `colour-theory` (single oxblood accent, desaturated
  backgrounds)
- `audio-sync` (hits on transition frames), `edit-planning` (one device per sentence),
  `asset-sourcing` (torn paper, leaks, orbs), `deterministic-render`, `qa-and-delivery`

## Frame-stepped measurements (2026-12-01, 30fps extraction, sequence seq_b13_flash.jpg)

Flash chain at the 9.40s section break (f281-293), cross-checked against
study 02's chain: f283 = 1 black frame; f284-287 = white rounded
rectangles bloom in behind the subject (2-4 frames, multiplying blocks -
this reel's variant of the dotted-pattern resolve); f288-292 = subject
becomes a full white silhouette while the caption dims (2-4f hold); then
hard cut into a B&W photo-montage section where photos swap with 1-frame
solid-white rounded-square flashes between them (f294). Same skeleton as
reel 02 (black/bloom -> white smear -> silhouette hold -> resolve), motif
here is rounded rectangles instead of dots.

Composition vocabulary at f281 (richest single frame): FOUR type styles
in one caption - tiny cream script satellites ("The", "is", "looks",
"more"), a red script word on an arc ("win"), small white bold sans
("what the"), red ultra-condensed hero ("ROOM"), and white serif italic
caps ("AFTER"). Words sit at mixed positions around the subject, not in a
centered stack. This is the full barsol caption grammar in one frame.
