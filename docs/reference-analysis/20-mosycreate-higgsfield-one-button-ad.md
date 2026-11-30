# Study: mosycreate - Higgsfield "one button for every AI" ad

- Reel: https://www.instagram.com/mosycreate/reel/Dbk_ON0AjWD/
- Format: 1280x720 @ 30fps (as downloaded; 16:9 file, 870 frames). Pixel
  sizes are relative to this frame; the original upload may be a
  different crop.
- Duration: 29.00s (designed content ends ~27.5s, then a fade on the logo
  lockup)
- Cuts: 21 scene-cut detections (3.30 ... 17.00). The detector missed
  several real cuts that native-fps strips show (5.13 Upgrade That ->
  Gemini, 9.87 type page -> Creation of Adam, the 1-2 frame style swaps at
  11.37-11.70, 15.10 grey -> dark floor). Counted by hand: ~38 shots
  (estimate), 19 of them in the 4.27s button montage.
- Audio: 48 onsets in `/workspace/work/aud/mosycreate_Dbk_ON0AjWD.json`
  (BPM estimate 45 - unreliable). No onsets at all between 2.10 and 7.73;
  per-second RMS (ffmpeg astats, my own pass) drops from -14/-18 dB to
  -33/-36 dB for 3-6s and recovers to -16 dB at 8s. Not listened to.
- Speech: transcript `/workspace/web/downloads/Dbk_ON0AjWD.en.srt`
  (English VO, 0.07-26.1s, 38 words).
- Sampling: 5 contact sheets (4fps; sheets 1 and 4 re-viewed for this
  write-up, earlier notes in `/workspace/work/notes_mosy2.md` cover all
  five); native strips a-b from the notes; new native strips (absolute
  timestamps burned in) at 3.2-7.7, 8.0-8.6, 9.6-10.2, 11.1-11.7,
  12.1-12.7, 14.9-15.5, 16.9-17.5, 18.4-19.0, 20.3-20.9, 22.6-23.7,
  25.0-25.6. The pre-made strips c-g in `/workspace/work/nf/` have no
  absolute time stamps, so I re-extracted rather than guess their
  offsets (c was viewed: same meadow-window-to-caret morph as 8.17-8.5).
  Colours sampled with PIL from single frames.

## What it is

A motion-designed ad for Higgsfield (an all-in-one AI creation platform),
built around one visual idea: the purchase button. It opens on "We've all
pressed this [Button] before", then machine-guns 19 AI subscription
buttons (Apple Pay, Buy GPT 5, Try Grok, Buy Claude, Get Gemini, Try
Perplexity, Buy Copilot, Try Runway, Buy Kling 3.0, Luma AI, Get Sora,
"Upgrade This/That"...), each on its own native-looking pricing card,
accelerating from 15 frames to 4-6 frames per button. Then the pivot: "But,
what if one Button could actually save your life" - a "Life saver" button
between the hands of Michelangelo's Creation of Adam, which swaps art
style every 1-2 frames and turns into a "Higgsfield" button. Benefit lines
("No more endless ai subscriptions", "No more unnecessary costs", "Pay
once, And done (:") and a feature list ("Video, Voice, Image, Motion, Pure
Creation") lead to an icon morph and the "Higgsfield / All in one place."
lockup.

Hook (0-3.3s): a soft-focus pastel meadow inside a rounded UI window, tiny
white words "We've all pressed this" appearing one by one, then a camera
dive into a huge sentence with a blue UI button as a word, clicked by a
hand cursor. The click triggers the montage.

Speech (transcript, verbatim): "we've all pressed this button before but
what if one button could actually save your life no more endless ai
subscriptions no more unnecessary costs pay once and done video voice
image motion pure creation all in one place Higgs field"

## Timeline breakdown

| Time (s) | On screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-1.60 | Soft-focus green rolling hills with pink flowers, teal sky, thin rounded-rect window border | Slow drift on a defocused plate | "We've all pressed this" tiny white sans (~1/30 frame height), word by word; small arrow cursor | Onsets 0.30-1.60 |
| 1.60-1.87 | "Button" blue pill fades in at the end of the line over ~4 frames | Word build | Inline UI button as a word | Onset 1.90 |
| 1.87-3.30 | Hard cut to ~4x closer framing, entering with horizontal motion blur, settles in ~3 frames; camera keeps panning right; "pressed this [Button] before"; hand cursor clicks at ~2.5 (button darkens) | Punch-in cut on motion + slow pan | Large white sans; blue rounded button | Onset 2.10 (click?) then silence |
| 3.30-3.80 | "Apple Pay" black button on a grey card ("Total 200$"), hand cursor taps (button dips ~3%) | Montage card 1, 15 frames, slight push-in | Each card has a tiny bracket credit under it, e.g. "[ Upgrade Plus Button ]" | Quiet (RMS ~-33 dB) |
| 3.80-4.13 | "Buy GPT 5" purple pill on a dark purple pricing card ("Core model"); cursor flies off the top with motion blur | Card 2, 10 frames | - | Quiet |
| 4.13-4.47 | "Try Grok" grey pill on a black starfield | Card 3, 10 frames | - | Quiet |
| 4.47-4.70 | "Buy Claude" cream pill with orange sunburst on a grey "Pro" pricing card | Card 4, 7 frames | - | Quiet |
| 4.70-4.93 | "Upgrade This" navy on a desert-dusk wallpaper | Card 5, 7 frames | - | Quiet |
| 4.93-5.13 | "Upgrade That" cream on a blurred landscape | Card 6, 6 frames | - | Quiet |
| 5.13-5.33 | "Get Gemini" | Card 7, 6 frames (missed by detector) | - | Quiet |
| 5.33-5.53 | "Try Perplexity" dark teal on a white strip | Card 8, 6 frames | - | Quiet |
| 5.53-5.73 | "Buy Copilot" blue on a pink gradient; a purple squiggle animates behind | Card 9, 6 frames | - | Quiet |
| 5.73-5.93 | "Try Runway" lime on an olive tile grid | Card 10, 6 frames | - | Quiet |
| 5.93-6.13 | "Buy Kling 3.0" on a dark car interior; a mint glow fills the outlined button | Card 11, 6 frames | - | Quiet |
| 6.13-6.33 | "Luma AI" with concentric rounded-rect rings | Card 12, 6 frames | - | Quiet |
| 6.33-6.53 | "Get Sora" white on starry blue | Card 13, 6 frames | - | Quiet |
| 6.53-6.67 | "GPT 5.5" black on light grey | Card 14, 4 frames (shortest) | - | Quiet |
| 6.67-6.83 | "Buy Claude" cream variant | Card 15, 5 frames | - | Quiet |
| 6.83-7.03 | "Upgrade This" taupe on a taupe grid | Card 16, 6 frames | - | Quiet |
| 7.03-7.20 | "Upgrade That" cream on a maroon grid | Card 17, 5 frames | - | Quiet |
| 7.20-7.40 | "Banana" navy on yellow with 3D cartoon bananas | Card 18, 6 frames | - | Quiet |
| 7.40-7.57 | "Buy Claude" on the Pro pricing card again | Card 19, 5 frames | - | RMS rising |
| 7.57-8.17 | Back to the meadow; "But..." big white, letters rise in blurred | Return to the opening world | Large white sans | Onset 7.73 (music back, RMS -16 dB at 8s) |
| 8.17-8.50 | Meadow window collapses horizontally into a tall dark rectangle that shrinks into the text caret, revealing a cream-to-lime gradient page (~10 frames) | Shape morph: image window -> caret (native-checked) | - | - |
| 8.50-9.87 | "But, what if one Button" typed letter by letter, camera pans with the caret | Typewriter + caret-follow pan | Black heavy sans (~1/5 frame height), black caret bar | Onsets 8.67-9.70 |
| 9.87-11.37 | Hard cut: Creation of Adam detail (warm sepia), blue "Life saver" button between the hands; slow pan right | Cut + pan | White bold on blue pill | Onsets 10.10, 11.00 |
| 11.37-11.70 | Style swaps every 1-2 frames: stained glass (brown button), photoreal sepia (button text crossfades "Life saver" -> "Higgsfield" over 2 frames), cartoon clouds on teal, pencil/crayon sketch, golden clouds, pixel-mosaic | Style-transfer flicker montage (native-checked) | Button text swaps | - |
| 11.70-12.43 | Desaturated fresco clouds, small blue "Higgsfield" pill, slow zoom out | Pull-back | - | Onsets 11.70, 12.00 |
| 12.43-12.70 | Fade to light grey (~8 frames) | Dip to grey | - | Onset 12.73 |
| 12.70-15.10 | Light grey #E4E4E4: "No more endless ai subscriptions" word by word; blue speech bubble pops in and shows a fire emoji; small hand cursor drifts up | Word build + reaction sticker | Small black sans; "endless" bold blue (#1848A8-ish) | Onsets 13.00-14.50 |
| 15.10-17.00 | Hard cut to a dark tilted 3D floor with scattered dark app cards; "No more unnecessary costs" on an arch, "unnecessary" in red letters of different sizes bouncing; camera slowly rotates | 3D floor + arc text, per-letter bounce | "No" big white, "more" small, red #F00000 letters, "costs" white | Onsets 15.17-16.63 |
| 17.00-18.50 | Hard cut to grey; hand cursor flies in from the left with motion blur and drags a blue underline under "Pay once," as it goes; "And done (:" blue bold appears ~17.75 | Cursor-drawn underline | Black sans + blue bold | Onsets 17.13-18.33 |
| 18.50-18.67 | Blur zoom-out of the line (~5 frames) | Defocus + scale-down exit | - | - |
| 18.67-19.25 | "Video" with a ring of ~9 portrait/video thumbnails that scale up and rotate around it | Orbit carousel | Black bold sans | Onset 18.70 |
| 19.25-20.00 | "Voice" letters drop in and bounce ("e" lands last); voice picker card (play button, "Adam", blue "Select voice") | Per-letter drop + UI card | Black bold | Onset 19.40-19.50 |
| 20.00-20.50 | "Image": photo cards fly in 3D and land flat as a collage (geisha face, man in red jacket, "OUT OF THE BOX" poster, volcano, jeep) | 3D card fly-in -> flat grid | Black bold | Onsets 20.03, 20.20 |
| 20.50-20.63 | Green-to-cyan gradient bloom covers frame (~4 frames) | Colour-bloom flash transition | "Motion" blurred inside | Onset 20.70 |
| 20.63-21.50 | "Motion" white on a black label (a keyhole image faintly inside the label), tilts and settles ~4 frames; blurred collage around | Label settle + parallax | White bold on black rect | Onset 20.80 |
| 21.50-22.75 | "Pure Creation" ("Pure" small italic above) on a black label; collage drifts in parallax | Parallax collage | - | Onsets 21.50-21.97 |
| 22.75-23.00 | Fade to light grey (~8 frames) | Dip to grey | - | Onset 22.97 |
| 23.00-25.20 | Thin vertical black line grows, thickens into a rounded bar, then widens into the Higgsfield app icon (black rounded square, lime squiggle) ~23.3-23.75; "All in one place." types below ("place." lime) | Line -> icon morph | Small black sans + lime | Onsets 23.47, 23.97, 24.33 |
| 25.20-25.53 | Background darkens grey -> black while the icon shrinks, slides left and inverts (lime square, black squiggle); "Higgsfield" white bold resolves beside it (~10 frames) | Background fade + logo lockup morph (native-checked) | White bold wordmark + small "All in one place." | - |
| 25.53-27.50 | Lockup hold on black | Hold | - | RMS -17 dB to 26s, then falling |
| 27.50-29.00 | Fade out | Fade to black | - | -23 to -60 dB tail |

## Techniques observed

### 1. Inline UI button as the subject word
Where: 1.6-3.3 ("pressed this [Button] before"), 9.87-12.4 ("Life saver" ->
"Higgsfield" button), 19.25 (voice-picker card).
How (AE): a shape-layer pill with text, sized to a word gap; press = scale
97% + darken over 2-3 frames under a hand-cursor layer. CapCut: PNG
button + keyframed scale dip.
How (repo pipeline): `kinetic-typography` inline token of type `ui_button`
(label, fill colour); cursor path + press from `motion-graphics`.

### 2. Accelerating button montage
Where: 3.30-7.57, 19 cards in 4.27s: 15f, 10f, 10f, 7f, 7f, then mostly
6f, dipping to 4-5f near the end.
How (AE): one precomp per button card (recreated native styling of each
brand), sequence layers with frame-exact durations, each card gets a
small push-in. CapCut: split clips to exact frame counts.
How (repo pipeline): `edit-planning` montage spec with a duration curve
(e.g. [15,10,10,7,7,6x8,4,5,6,5,6,5]); each card rendered from an HTML
template (bg image + pill style + label).

### 3. Silence under the montage
Where: 3-7s; RMS ~-33 to -36 dB and no onsets 2.10-7.73, music/VO back on
"But" at ~7.7. Makes the rapid visuals read as a held breath before the
pivot (interpretation).
How: duck or cut the bed to near silence; keep only tiny clicks if any.
Pipeline: `audio-sync` gain envelope keyed to the montage span.

### 4. Window-to-caret shape morph
Where: 8.17-8.50: the meadow window narrows into a tall rectangle and
becomes the typing caret on a new page (~10 frames).
How (AE): animate the window's mask/rect size (width first, then height)
while the new page is revealed behind; hand off to a caret layer of the
same size at the final frame. Pipeline: a `morph_rect(from, to, frames)`
helper in `motion-graphics`.

### 5. Style-transfer flicker on one composition
Where: 11.37-11.70, the same Creation of Adam framing in 6 art styles,
1-2 frames each, button label swaps mid-run.
How: generate style variants of one plate (img2img with fixed
composition), align them, cut every 1-2 frames. Pipeline:
`asset-sourcing` / image model with a locked layout; `deterministic-render`
sequences them.

### 6. Per-letter playful type on a 3D floor
Where: 15.10-17.00 "unnecessary" in red bouncing letters on an arch over a
tilted dark floor of app cards.
How (AE): text on a circular path + per-character Position/Scale wiggle
via Text Animator (Wiggly Selector); 3D layer floor with camera. Pipeline:
`kinetic-typography` arc layout + per-glyph random scale/offset.

### 7. Cursor-drawn underline
Where: 17.00-17.30, the hand cursor drags the blue swoosh under "Pay once,".
How (AE): Trim Paths on the underline stroke with the cursor parented to
the path end. Pipeline: SVG path + cursor following the dash offset.

### 8. Feature list with one motion idea per word
Where: 18.67-22.75 Video (orbit carousel), Voice (letter drop + picker
card), Image (3D card fly-in), Motion (colour-bloom flash + label),
Pure Creation (parallax collage).
How: one 0.5-1.25s mini-scene per noun. Pipeline: `motion-graphics`
preset library (orbit, drop, fly-in, bloom flash, parallax).

### 9. Line -> icon -> lockup end
Where: 23.00-25.53: a 1px line grows into the app icon, then the icon
inverts and slides into a wordmark lockup while the bg fades to black.
How (AE): rounded rect with animated size + roundness, colour swap on
the bg fade. Pipeline: `motion-graphics` logo-reveal component.

## Typography & colour

- Sentences: clean grotesk (look-alike: SF Pro / Inter), regular for
  body, Bold for the hero lines ("But, what if one Button" heavy, ~1/5 of
  frame height, estimate).
- Benefit lines: small black sans on grey with one coloured bold word.
- Feature words: black bold sans, or white bold on black label rects.
- Colours (PIL samples, estimates): meadow teal #0C5B72 / #367D87 and
  grass #545D2B / #827F3B; UI button blue ~#24549C; "endless"/"And done"
  blue #1848A8-#1848C0; benefit grey bg #E4E4E4 / #DFDFDF; dark floor
  #191919; "unnecessary" red #F00000; type page cream #F6EBC8 to lime
  #E6F5A3; Higgsfield lime #CCFC0C; end card #000000.
- Grade: pastel, slightly hazy meadow; neutral greys for argument beats;
  one saturated accent per scene (blue, red, lime).

## Pacing numbers worth stealing

- ~38 shots in 29s (estimate), but 19 of them in 4.27s.
- Montage curve: 15 -> 10 -> 10 -> 7 -> 7 -> 6 (x8) -> 4 -> 5-6.
- Punch-in settle: ~3 frames; button fade-in ~4 frames.
- Window-to-caret morph ~10 frames; style flicker 1-2 frames per style.
- Dips to grey: ~8 frames each (12.43, 22.75).
- Feature words: ~0.5-1.25s each.
- Lockup morph ~10 frames, hold ~2s, fade ~1.5s.

## Audio / sound design

- VO over a bed; transcript runs 0.07-26.1s.
- The bed and VO drop out under the montage (RMS -33/-36 dB, no onsets
  2.10-7.73), then return on "But" (estimate of what is audible; not
  listened to).
- Onsets 8.67-24.33 are fairly even (~2-3/s), with clusters on scene
  changes: 12.73 (grey dip), 15.17 (dark floor), 17.13 (Pay once),
  18.70 (Video), 20.70 (Motion flash), 22.97 (grey dip).
- Tail: RMS falls from -17 dB (26s) to -60 dB (31s, past video end).

## Step-by-step recreation plan

1. Script ~40 words: shared-experience hook, montage (no VO), "But what
   if", two "No more" lines, "Pay once and done", 4-5 feature words,
   product line.
2. Build a soft pastel opening plate inside a rounded window.
3. Recreate 15-20 real-looking purchase buttons on their native cards
   (HTML templates), each with a bracket credit line.
4. Cut the montage to the frame curve above; silence the bed under it.
5. "But..." back on the opening plate; morph the window into a caret;
   type the pivot line with a caret-follow pan.
6. Generate 6 style variants of a famous image with the button between
   them; flicker 1-2 frames each, swap the label to the product name.
7. Benefit beats: grey + one blue word; dark 3D floor + red bouncing word;
   cursor-drawn underline.
8. One mini-scene per feature word.
9. Line -> icon -> inverted lockup on black; fade.
10. QA: every montage card is readable at 6 frames on a phone.

## Which skills in this repo apply

- `motion-graphics` - UI buttons and cards, cursor paths, orbit/drop/fly-in
  presets, window-to-caret morph, logo lockup.
- `kinetic-typography` - inline button tokens, typewriter with caret, arc
  text with per-letter bounce.
- `edit-planning` - montage duration curve and the pivot structure.
- `audio-sync` - silence under the montage, cuts on onsets.
- `asset-sourcing` - style variants of one composition, brand button
  references.
- `motion-doctrine` - 3-frame settles, 1-2 frame flicker.
- `deterministic-render` / `vidbucks` - HTML-rendered cards at exact frame
  counts.
- `colour-theory` - one accent per scene on neutral grey.
- `reference-deconstruction` - scene detector misses 1-2 frame style
  swaps; hand-count shots.
- `qa-and-delivery` - legibility of 4-6 frame cards.
