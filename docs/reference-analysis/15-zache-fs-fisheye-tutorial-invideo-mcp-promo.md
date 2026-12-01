# Study: zache.fs - "The Fisheye Effect" tutorial that turns into an InVideo x Claude MCP promo

- Reel: https://www.instagram.com/zache.fs/reel/Dehjq7QqHeo/
- Format: 960x720 @ 30fps (as downloaded; 4:3 file, 1552 frames). Pixel
  sizes are relative to this 4:3 frame; the original upload may be a
  different crop.
- Duration: 51.73s (no end card; it ends on the talking head mid-CTA)
- Cuts: 19 scene-cut detections (0.10, 2.23, 2.73, 2.77, 2.87, 4.60, 9.90,
  10.43, 10.47, 10.50, 11.57, 12.27, 15.80, 19.77, 22.57, 24.23, 37.47,
  37.53, 48.70) -> 20 detected shots. Several detections are single-frame
  flash/invert frames, not real shots (2.73/2.77, 10.43/10.47, 37.47/37.53),
  so ~15 real shots (estimate). Inside the 24.2-48.7 screen-recording block
  the "beats" are virtual-camera moves, not cuts.
- Audio: 48 onsets found with a simple per-frame RMS rise detector
  (ffmpeg astats at 1 frame = 1470 samples, +5 dB over the previous 3-frame
  mean, floor -35 dB; `tools/audio_events.py` could not run because numpy
  is missing in the sandbox). Per-second RMS stays between -11 and -18 dB
  the whole reel. Not listened to.
- Speech: existing transcript `/workspace/web/downloads/Dehjq7QqHeo.en.srt`
  (English, VO/on-camera, ~0.3-51.6s).
- Sampling: all 9 contact sheets (4fps) viewed; native-fps strips checked
  at 0.0-0.6, 2.2-2.8, 4.4-5.0, 10.3-10.9, 11.4-12.0, 24.1-24.7,
  37.3-37.9, 48.6-49.2. Colours sampled with PIL from single frames at
  0.05, 2.4, 3.5, 6.5, 11.0, 30.0, 49.3s.

## What it is

A creator-tutorial reel: "Let me show you the fisheye effect, and there are
three ways to use it." The first ~24s is a heavily designed mixed-media
lesson (comic-book collage backgrounds, ransom-note lettering, a yellow
silhouette, a circular fisheye "bubble" frame, numbered 1/2/3 chapter
tiles). At 24.2s it pivots, with no transition card, into a sponsored-style
walkthrough: Claude connected to InVideo's editor through MCP, shown as
dark-mode screen recordings filmed by a virtual camera with one-word
captions. It closes on the talking head with a comment-keyword CTA
("Comment 'Effect' and I'll send you the link").

Hook (0-2.7s): three frames of solid yellow flame, the flames burn off to
the top right revealing the creator as a white-outlined cut-out sticker
over a black/white radial speed-line burst and tilted yellow-framed photo
tiles; yellow glow words "So", "you", "started" pop around him, then
"VIDEOS" in ransom-note letters. The promise ("your ideas were ahead of
your editing skills") lands on a yellow comic burst by 4.4s.

Speech (transcript, verbatim): "making videos and realize your ideas were
ahead of your editing skills. Let me show you the fisheye effect, and
there are three ways to use it in your video, so save this for later. This
is visual storytelling. First, use fisheyes to make a moment feel chaotic.
Next, keep your subjects centered and bend the world around them. And
lastly, let the distortion grow as the pressure builds. Same scene,
different feeling. One way to do this is to connect Claude to InVideo's
editor through MCP. Describe the edits and Claude changes the timer[line].
Add InVideo through Claude's connectors using the setup shown here. I
asked Claude to put my clips together and generate audio. Then, I told
InVideo's editing assistant, give this a fisheye look. Curve the edges,
darken them, and add some lens shine. I adjust the strength until you feel
the tension without losing the subject. Comment effect and I'll send you
the link to try out the tool for yourself." (The on-screen captions show
the opening words as "So you started making VIDEOS / then realised".)

## Timeline breakdown

| Time (s) | On screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-0.10 | 3 frames of solid yellow (#FAC919) with lighter flame shapes | Flame/ink wipe, already covering frame on frame 1 | - | VO starts ~0.3 |
| 0.10-0.23 | Flames peel off toward top right (~4 frames) revealing cut-out creator (white sticker outline) on black/white radial speed-line burst + 6 tilted photo tiles with yellow borders (pocket watch with "CRUNCH" text, chessboard, night temple, pink star figure...) | Shape-wipe reveal; yellow particle shards fly with the flames | - | - |
| 0.23-1.75 | Same collage; slow push-in; words pop around the cut-out; "VIDEOS" builds letter by letter; letters fall out at the end with a yellow lightning glyph | Cut-out + collage world, scale drift | "So" big, "you", "making" yellow bold with white outline + yellow glow; "started" smaller; "VIDEOS" ransom-note letter tiles (white/teal/red/blue) | Onset 1.70 |
| 1.75-2.23 | Raw talking head, blue-lit room (blue wall, white window-shadow pattern), grey sofa | Plain A-roll | "then realised" arcs round his shoulder, white + "realised" yellow | - |
| 2.23-2.73 | Solid yellow silhouette of his head/shoulders on black, scales down and settles in ~3-4 frames; "your ideas" arcs over the head letter by letter | Rotoscoped silhouette fill + settle; text on a circular path | White bold on arc | Onset 2.70 |
| 2.73-2.87 | 1 frame invert (blue silhouette on white), then 1-2 frames zoom/radial blur into the next scene | Invert flash + zoom-blur transition (native-checked) | - | - |
| 2.87-4.60 | Yellow comic burst background (black lightning shapes, white speed lines), yellow silhouette left with a white handwritten scribble inside the head, collage of 5-6 tilted thumbnail tiles right | Thumbnails swap content every 1-2 frames (stop-motion flicker, native-checked 4.4-4.6) | "were ahead of your editing skills." white bold, stair-stepped and overlapping words | Onset 4.57 |
| 4.60-6.70 | Black; circular fisheye "bubble" of the B-roll (man in zebra-print jacket at a red/black temple) slides in from the left with motion blur, settles ~3 frames; glassy white rim highlight on the top-right edge | Circular mask + lens distortion + rim light | "Let me show you" arcs above the bubble ("show" yellow); "The Fisheye Effect" on a lower arc ("Fisheye" yellow) | Onset 6.23 |
| 6.70-9.90 | Blurred warm brown bokeh background; three rounded-square tiles "1 2 3" (gold outline, handwritten numerals); white hand-drawn curved arrow; camera tilts ~30 deg (estimate) and pans right to "So save this [yellow bookmark icon] for later." then zooms out | 2.5D camera move across a type layout | "And there are 3 ways" yellow bold; "to use it in your video." white/yellow; bookmark icon used inline as a word | Onsets 7.20-9.53 |
| 9.90-10.43 | Talking head | Cut | "This" big white bold, centre | Onset 9.90 |
| 10.43-10.50 | 1 white/bright frame with radial blur, 1 negative (inverted) frame with radial blur | 2-frame invert flash + radial blur (native-checked) | - | - |
| 10.50-11.57 | Talking head with yellow lightning shapes composited behind him over the room | Background shape replacement | "This is" white; "VISUAL STORYTELLING" ransom-note letters whose colours/fonts re-randomise every ~2 frames | - |
| 11.57-12.27 | Brown bokeh; tiles 1, 2, 3 slide in staggered ~2 frames apart; arrow writes on over ~8 frames and points at 1 | Chapter-marker card | Handwritten numerals | Onset 11.53 |
| 12.27-14.70 | B-roll in a rounded-corner card on dark, mild barrel distortion, slow push | Card frame + push | "Use fisheye to make a moment feel chaotic." stacked top-left, words typed on; "fisheye/moment/chaotic" yellow | Onsets 12.23, 13.40, 14.10 |
| 14.70-15.80 | Tiles again, tile 2 highlighted, arrow writes on | Chapter-marker card | - | Onsets 15.50, 15.73 |
| 15.80-17.20 | Wider B-roll card | Card frame | "Keep your subject centered" one centred line ("centered" yellow) | - |
| 17.20-18.70 | Card edges bulge outward into a barrel/pillow shape | Animated distortion of the frame itself | "and bend the world around them." arcs over the top ("bend" yellow) | Onsets 16.83-17.33, 18.77 |
| 18.77-19.77 | Tiles, tile 3, arrow | Chapter-marker card | - | - |
| 19.77-22.57 | Full circular bubble with glass rim; bubble grows from ~65% to ~85% of frame height (estimate) while distortion increases | Distortion ramp tied to the line | "Let the distortion grow" left cluster, "as the pressure builds." right cluster ("distortion/pressure" yellow) | Onsets 21.30, 21.50, 22.13 |
| 22.57-24.23 | Talking head: one tight punch-in frame then wide | Punch-in cut | "Same scene" and "different feeling" on diagonal baselines left/right ("scene/feeling" yellow) | Onset 22.50 |
| 24.23-30.70 | Dark UI (#131313): search bar with glowing blue outline typing "invideo"; Claude Connectors panel "Invideo Editor - Community - New"; prompt box "Use invideo editor to arrange my clips in sequence and generate matching background audio." | Screen recording under a virtual camera: entry frame scaled/blurred then settles; tilted planes (text lines slant ~10 deg at 25.0-25.5); follows the cursor | One word at a time, white bold centred below the UI with soft glow; keywords yellow ("Claude", "Describe") with a logo glyph before "Invideo's Editor" | Onsets 26.57-30.73 |
| 30.70-34.40 | "Add custom connector" modal, URL https://mcp.invideo.io/mcp; modal in 3D perspective (rotateY), slowly turning | Blur-dissolve in, 3D tilt drift | One-word captions; "through", "setup" yellow | Onsets 32.03-34.33 |
| 34.40-37.47 | Prompt box typing "Use invideo editor to put my clips together and generate audio."; camera pans with the caret | Caret-follow pan | "together" yellow | Onsets 36.13, 36.63, 37.27 |
| 37.47-37.53 | 2 light-grey flash frames | Flash transition | - | - |
| 37.53-44.50 | InVideo editor UI (lighter greys, heavy fake depth-of-field blur around the focus area); assistant chat types "Give this a Fisheye look, curve the edges, darken them, and add some lens shine." | Zoom into chat panel; DOF blur | "fisheye", "curve", "darken", "lens" yellow | Onsets 38.57-43.57 |
| 44.50-46.70 | Zoom-blur out; Fisheye effect controls (Strength, Curvature, Zoom Compensation, Edge Darken, Lens Shine; blue values ~0.3); cursor drags sliders; very close, tilted camera | Close macro of UI controls | "strength", "tension" yellow | Onsets 45.33, 45.87 |
| 46.70-48.70 | Camera pulls back to the preview window showing the fisheye'd temple clip | Pull-back reveal of the result | "losing", "subject" (yellow) | - |
| 48.70-49.40 | Talking head, enters as a blurred push-in that settles in ~3 frames | Punch-in | "Comment" white + big "\"Effect\"" yellow with quotes and glow | - |
| 49.40-51.73 | Talking head | Hold | One small white word at chest height; "link" yellow | Onsets 49.97, 50.50, 51.13 |

## Techniques observed

### 1. Comic-collage world around a cut-out presenter
Where: 0.1-1.75 (speech-line burst + photo tiles), 2.87-4.6 (yellow burst +
flickering tiles), 10.5-11.57 (lightning shapes behind the A-roll).
How (AE): roto the presenter (Roto Brush / green screen), add a white
Stroke (sticker outline, ~6-8px at this size, estimate) and Drop Shadow;
background = radial speed-line PNG + tilted photo layers with yellow
Stroke; slow scale drift on a parent null. CapCut: "Remove background" +
"Stroke" effect, overlay sticker packs.
How (repo pipeline): segmentation matte per frame (e.g. rembg/SAM) ->
outline via dilated matte; collage = pre-rendered layer stack in the scene
spec; `motion-graphics` handles the tile layout and drift.

### 2. Stop-motion thumbnail flicker
Where: 2.87-4.6, tiles change picture every 1-2 frames.
How (AE): each tile is a precomp of 10+ stills with Time Remap / posterize
time at 15fps. Pipeline: tile source = image list cycled every N frames.

### 3. Ransom-note lettering that re-randomises
Where: "VIDEOS" (1.0-1.5), "VISUAL STORYTELLING" (10.5-11.57); letter
colours/fonts swap about every 2 frames.
How (AE): one layer per letter with a random choice of tile colour + font
driven by `posterizeTime(15)` + `seedRandom`. Pipeline: `kinetic-typography`
token style `ransom` = per-glyph random font/bg from a palette, reseeded
every 2 frames.

### 4. Circular "fisheye bubble" frame with glass rim
Where: 4.6-6.7, 19.77-22.57, and the final result at 46.7-48.7.
How (AE): CC Lens or Optics Compensation (Reverse Lens Distortion) on the
clip, circle mask with feather, a thin white arc (stroke, partial Trim
Paths) + Glow for the rim highlight on the top-right, dark vignette inside
the edge. Animate size + distortion together for "grow as pressure
builds". CapCut: "Fisheye" effect + circle mask + a white ring sticker.
How (repo pipeline): ffmpeg `lenscorrection`/`v360` barrel warp with an
alpha circle; rim = SVG arc overlay; keyframe radius and k1 on the beat.

### 5. Text on a path around the subject
Where: 1.75 ("then realised" round the shoulder), 2.23 ("your ideas" over
the silhouette), 4.6-6.7, 17.2-18.7 (arcs over the bubble), 22.57 diagonal
baselines.
How (AE): Path Options -> Path on a mask, reveal per letter with a Range
Selector. Pipeline: `kinetic-typography` `path` layout (arc radius +
centre tied to the bubble).

### 6. Flash and invert transitions (1-2 frames)
Where: 2.73 (1-frame invert), 10.43-10.47 (bright frame + negative frame,
both radial-blurred), 37.47-37.53 (2 light-grey frames).
How (AE): adjustment layer with Invert + CC Radial Fast Blur for 1-2
frames. CapCut: "Flash" / "Invert" effect trimmed to 2 frames.
Pipeline: a generated `invert_flash(frames=2, radial_blur=True)` transition (`deterministic-render`).

### 7. Chapter tiles 1/2/3 with a write-on arrow
Where: 6.7-9.9 (intro), 11.57, 14.7, 18.77 (one per tip).
How (AE): three rounded rects on a blurred warm still; Trim Paths on the
arrow (~8 frames); stagger tiles ~2 frames. Pipeline: reusable
`chapter_card(n_active)` component.

### 8. Screen recordings under a virtual camera
Where: 24.23-48.7 (24.5s, nearly half the reel).
How (AE): screen capture in a 3D layer, camera with gentle Y-rotation,
eased push/pan that follows the cursor or caret; Camera Lens Blur / CC
Radial blur outside the focus area for fake depth of field. CapCut:
keyframe scale/position/rotation + "Blur" with a mask.
How (repo pipeline): a camera track (`motion-graphics`) with per-segment
focus rect (x, y, w, h) + tilt; render as 3D-transformed plane in the HTML
renderer, blur outside the focus rect.

### 9. One-word glow captions with yellow keywords
Where: 24.23-51.73.
How: one word on screen at a time, white bold with soft white glow,
keyword list in yellow. Pipeline: `captions` mode `single_word`, keyword
colour #FCF226-ish, glow 8-12px (estimate).

## Typography & colour

- Hook / lesson words: heavy rounded sans (look-alike: Gilroy Black / SF Pro
  Rounded Heavy) in white or yellow with white outline and yellow glow.
- Ransom-note letters: mixed fonts on coloured paper tiles (white, teal,
  red, blue, pink, black).
- Chapter numerals: thin handwritten script inside gold-outline tiles.
- Screen captions: bold geometric sans (look-alike: Inter Bold), white
  with glow; keywords yellow.
- Colours (PIL samples, estimates): flame wipe #FAC919 / #FAE718; comic
  burst yellow #FBF22C / #FCF226; silhouette #F9C642 on #000000; screen-UI
  background #131313 / #1E1E1C; talking-head room blue #5169B6 / #6785B6
  with highlights #D8ECEF; chapter-card brown ~#3C3631 / #211C19.
- Grade: A-roll cool blue room; B-roll neutral/slightly desaturated; the
  only saturated accent across the whole reel is the yellow.

## Pacing numbers worth stealing

- ~15 real shots in 51.7s (estimate); 0-24.2s (lesson) has ~13 of them
  (~1.9s each), 24.2-48.7 is one long screen-recording sequence with a
  single flash break.
- Flame wipe: 3 full frames + ~4 frames burn-off.
- Silhouette and bubble settles: ~3-4 frames.
- Invert/flash transitions: 1-2 frames.
- Chapter tiles: stagger ~2 frames, arrow write-on ~8 frames, card on screen
  ~0.7-1.1s per tip.
- Ransom letter re-randomise: every ~2 frames (15 fps feel).
- Screen captions: one word per ~0.25-0.5s.

## Audio / sound design

- On-camera VO the whole way; per-second RMS -11 to -18 dB with no
  dropouts, so a constant bed under the voice (estimate; not listened to).
- 48 detected onsets (~0.9/s); several sit right on visual events:
  1.70 (VIDEOS letters), 2.70 (invert flash at 2.73), 4.57 (cut to bubble
  at 4.60), 9.90 (cut to "This"), 11.53 (chapter card at 11.57), 22.50
  (punch-in at 22.57), 37.27 (flash at 37.47 is ~6 frames later, so not a
  clean match). Whether these are whooshes or VO consonants was not
  verified.

## Step-by-step recreation plan

1. Script ~150 words: hook ("ideas ahead of your skills"), "let me show you
   X", 3 tips (one line each), "same scene, different feeling", tool pivot,
   2-3 setup steps, result, comment-keyword CTA.
2. Shoot A-roll in a coloured room; shoot one B-roll clip that carries all
   three tips.
3. Roto the presenter; build the comic collage (speed lines, tilted
   yellow-framed photo tiles), flame-wipe open (3 frames full + burn-off).
4. Hook words around the cut-out; ransom-note title word.
5. Silhouette beat with arc text, 1-frame invert, zoom-blur into the yellow
   burst with flickering tiles.
6. Fisheye bubble title ("The Fisheye Effect") with rim highlight and arc
   text.
7. Chapter-tile card before each tip; each tip shows the B-roll with the
   distortion matching the tip (card -> bulging card -> growing bubble).
8. Pivot to screen recordings: capture at high res, animate a virtual
   camera with tilt and DOF blur, one-word captions with yellow keywords.
9. End on A-roll punch-in with a big quoted keyword for the comment CTA.
10. QA: every flash is 1-2 frames, captions readable on the dark UI.

## Which skills in this repo apply

- `motion-graphics` - mixed-media comic collage around a white-outlined
  cut-out presenter.
- `kinetic-typography` - path/arc text, ransom-note glyph randomiser,
  stacked word builds.
- `captions` - single-word glow captions with keyword colouring.
- `motion-graphics` - chapter tiles, write-on arrow, bubble frame + rim
  highlight, screen-recording virtual camera with tilt and DOF.
- `edit-planning` - two-act structure (lesson -> tool promo) with a
  per-beat look.
- `audio-sync` - snapping flashes and punch-ins to onsets.
- `deterministic-render` - lens warp + circular
  matte on B-roll, generated 1-2 frame invert transitions.
- `colour-theory` - single yellow accent against a blue room and dark UI.
- `reference-deconstruction` / `video-reverse-engineering` - several
  scene-cut detections here are flash frames, not shots.
- `qa-and-delivery` - 4:3 file vs vertical delivery check.

## Spot-check verification (2026-12-01, 30fps extraction)

Re-checked the 10.43s transition (f312-317, seq_z15_check.jpg): claim
holds - f314 is the bright frame with radial blur, f315 the negative
frame with radial blur, scene resumes f316. Additional observation: the
caption ("This") PERSISTS through the flash and reads as a doubled ghost
("Thi sis") on the flash frames themselves - captions are not hidden
during the 2-frame invert, they ride it.
