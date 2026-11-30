# Study: johnbucog - "AI that can edit" (invideo Video Editor MCP) ad, pixel-glitch kinetic captions

- Reel: https://www.instagram.com/johnbucog/reel/DePG8Iquotn/
- Format: 960x720 @ 24fps (as downloaded; 4:3 file, 842 frames). Pixel
  sizes below are relative to this 4:3 frame.
- Duration: 35.08s (content ends 34.33s; last 0.75s is black)
- Cuts: 9 scene-cut detections at threshold 0.3. Under-counts badly on this
  dark footage: a 0.12 re-run gives 28 detections and the contact sheets
  show ~22 real shot changes (plus one 12-frame foreground-pillar wipe and
  one ~12-frame pixel-block transition).
- Audio: 48 RMS onsets, ~130.9 BPM (rough autocorrelation estimate,
  `tools/audio_events.py` at 24fps). Mean -15.8 dB, peak -1.0 dB.
- Speech: transcribed (English, 126 words; VO + to-camera).
- Sampling: contact sheets at 4fps (6 sheets, all viewed); cuts from
  native-fps scene detection (0.3, cross-checked at 0.12); specific moments
  checked at native fps (0.00-0.75, 1.40-2.15, 2.60-3.35, 3.80-4.55,
  13.60-14.35, 23.60-24.35).

## What it is

A sponsored tech-reveal ad (same creator and caption system as study 07,
here pushed further into glitch/pixel effects). Product: invideo's Video
Editor MCP, connected to ChatGPT, Claude and Cursor. Cinematic B-roll of
the creator in a moody wood-panelled studio; every spoken word is a placed,
animated caption; payload words in distressed red, a teal/cyan second
accent for "wow" words. CTA: comment keyword "MCP".

Hook (0-1.5s): the opening wide shot arrives through a red pixel-mosaic
glitch; a cyan pixel-font "10" morphs into a red pixel "AI" in 5 frames,
then "video just got even CRAZIER" builds with the letters of CRAZIER
tumbling in like dropped blocks. Glitch + a big claim in the first second.

VO (transcript, condensed): "AI video just got even crazier. Take a look
at this, it's insane. AI that generates video? Sure. But an AI that can
edit? That's new. This is invideo Video Editor MCP. Connected straight to
ChatGPT, Claude and Cursor. I can give it one job. Build the first cut,
add titles, correct colour and mix audio. And watch what happens in my real
timeline. It can even generate an image, video or audio I'm missing, and I
drop it straight into the edit. But I'm still in control. I can jump into
the timeline anytime I want and we just keep editing together. There's no
more switching between 5 tools just to finish one video. Comment MCP and
I'll send you how to connect it."
(Transcript renders "in Video Editor"/"many"; on-screen text reads
"invideo editor MCP".)

## Timeline breakdown

| Time (s) | On screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-0.25 | Wide studio (creator at desk, red rug) behind a red pixel-mosaic grid that dissolves block by block | Pixel-mosaic glitch reveal, ~6 frames | Cyan pixel-font "10" appears at 0.125 | Onsets 0.25-0.71 |
| 0.25-0.50 | "10" morphs to red pixel "AI"; a white smoke/pixel puff near the chair | Pixel morph, ~5 frames | Red blocky "AI" ~20% frame height | - |
| 0.50-1.45 | Same wide; text builds | Word-by-word | White bold "video", "just got", "even"; red letters of "CRAZIER" stacked and tumbling vertically | Onset 1.0 |
| 1.45-1.95 | A dark foreground pillar/door frame crosses L->R and reveals the same room graded teal | Foreground-object wipe + grade change warm -> cool (~12 frames) | Text layer stays on top | Onset 1.46-1.67 |
| 1.95-3.75 | Teal room; ghost/echo trails of the creator walking (overexposed white figures) | Frame-echo / time-lapse ghosting; teal pixel squares scatter | White "Take a", "at this,"; huge teal rounded "look"; teal curved "it's insane." squashes in | Onsets 2.13-2.46 |
| 3.75-5.25 | Dark: creator lifts a teal vintage camera toward lens | Cut; push-in | Red "AI" builds in pixel steps from top-right; white "that generates video?" decodes from low-res pixels over ~6-8 frames; micro-text column top-right | Onset 3.96 |
| 5.25-5.71 | Dark grey textured bg | Graphic card | Red distressed "SURE." rotated, squash | Onset 5.42 |
| 5.71-7.00 | Monitor/hands close | Cut | White words slide in with motion blur: "but an AI that can"; red "AI", red "EDIT?" | Onset 7.04 |
| 7.00-7.71 | Dark grey textured bg | Graphic card; 3D skew/flip | Red distressed "THATS NEW" | - |
| 7.71-9.63 | To-camera MCU | Defocus cut | Red arc "invideo" over head; white arc "editor", "MCP" left side; "This is" | Onset 7.96 |
| 9.63-12.79 | Wide desk | Cut | "Connected straight to:" white; app tiles (ChatGPT, Claude, Cursor) in rounded squares joined by a pink-purple gradient line; "*ChatGPT *Claude" list; red "&" | Onsets 9.54-12.33 |
| 12.79-13.83 | Overhead keyboard + mouse on teal mat; briefly desaturated | Cut | "I can give it", red "ONE", white heavy "job." on a diagonal | Onsets 13.08-13.17 |
| 13.83-14.33 | Grid of ~8x6 blocks flips to red with a white blob shape (two eye holes, mascot-like) and then to the next shot | Pixel-block grid transition, ~12 frames | - | Onsets 13.92-14.17 |
| 14.33-17.50 | Teal-lit MCU, shelves; creator counts on fingers | Cut | List builds: "build the first cut", "add titles,", "correct the colour", "and mix audio" - payload words red distressed; pink-purple light streak sweeps | Onsets 16.25-16.83 |
| 17.50-19.54 | Low-angle macro past monitor bezel, lamp; creator's profile slides in | Cut; rack | "and watch what happens in my real", red curved "timeline" | - |
| 19.54-21.04 | Over-shoulder at monitor | Cut | "It can even generate an image", red curved | Onsets 19.79-20.29 |
| 21.04-22.54 | Wide over-shoulder | Cut | Red "video", white "or", red "audio", "I'm missing." | - |
| 22.54-23.17 | Screen macro: "+" upload button, "Sample Clip.MOV" pill dragged by cursor | Cut; screen-capture macro with shallow DOF | UI type | - |
| 23.17-23.71 | Screen macro of caption text in app | Cut | App UI text + small white "And I drop it straight into the" | Onset 23.83 |
| 23.71-24.17 | Red-dark bg | Graphic card; strobe | "edit." alternates every ~2 frames between white 3D-extruded and dark/teal letters with a neon-green outline | - |
| 24.17-25.58 | To-camera MCU | 2-frame dark defocus then ~4-frame focus pull | "but", "I'm still in", red arc "CONTROL" over head | Onset 24.92 |
| 25.58-26.63 | Wide from behind, creator at desk | Cut | "I can", red curved "jump", "in into the", red "timeline" | - |
| 26.63-27.83 | Macro: hands on backlit orange keyboard | Cut | White "timeline", red huge curved "anytime", "I want." | - |
| 27.83-29.46 | Low-angle from keyboard, creator typing; phone-style UI cards float in 3D layers | Cut; 3D card layer | Big white "we just keep", red "editing", white curved "together" | Onsets 28.71-28.96 |
| 29.46-32.33 | To-camera wide, warm lamp | Cut | "There's no more", red arc "switching", "between", red "5" large behind his torso, white "tools", "just to", red "finish", "video one" | Onsets 29.67-30.92 |
| 32.33-34.33 | MCU, creator on phone, slow push-in | Cut | White "Comment", red quoted "MCP"; "and I'll send you how to", red "connect it." | Onsets 32.71-33.75 |
| 34.33-35.08 | Black | Hard cut to black | - | - |

## Techniques observed

1. **Pixel-mosaic glitch reveals** (0.0-0.25, 3.75-4.5). Footage or text
   arrives through a grid of mosaic blocks that resolve to full resolution
   over 6-8 frames.
   - AE: Mosaic effect with stepped block count (e.g. 8 -> 16 -> 40 ->
     off, hold each 1-2 frames) + Posterize Time; or Data Glitch presets.
     CapCut: "Pixelate" in-animation, trimmed to ~0.3s. Premiere: Mosaic
     with hold keyframes.
   - Repo: render the word/frame, downscale with nearest-neighbour to
     N px blocks, N stepping down per 2 frames; deterministic.
2. **Pixel-font morph** (0.125-0.33): a cyan "10" becomes red "AI" in a
   pixel typeface.
   - AE: two pixel-font text layers with a block-dissolve matte (Card
     Wipe with no rotation). Repo: per-cell crossfade on a bitmap grid,
     random seeded order.
3. **Foreground-pillar wipe into a re-graded copy** (1.45-1.95). A dark
   vertical shape crosses the frame and the image behind it is the same
   room in a teal grade.
   - Shoot: dolly past a door frame. Edit: track the frame edge and use
     it as a matte between two grades (AE: Roto/mask following the edge;
     CapCut: mask keyframed). Repo: linear wipe whose edge x(t) follows a
     tracked column, feathered ~10 px.
4. **Echo/ghost trails** (1.95-3.0). The walking creator leaves
   overexposed white copies.
   - AE: Echo effect (echo time negative, 4-6 echoes, add/maximum).
     Premiere: Echo. CapCut: "Ghost"/"Shadow" effect.
   - Repo: per-frame max-blend of the last 4-6 frames with decreasing
     gain; or ffmpeg `tmix`.
5. **Pixel-block grid transition with a white blob shape** (13.83-14.33).
   ~8x6 cells flip in random order from outgoing shot -> red with a white
   blob (two eye holes) -> incoming shot.
   - AE: Card Wipe or a grid of solid layers with staggered opacity
     (Stagger script), a shape layer for the blob. Repo: cell order seeded
     random; each cell switches state at frame = start + rank*k, k ~ 0.25
     frame (estimate - about half the grid flips per 2 frames).
6. **Spatial kinetic captions, two accents** (throughout). Same system as
   study 07 (white connective words, red payload words), plus teal for
   reaction words ("look", "it's insane."). Words land on the VO, on arcs
   around the head ("invideo", "CONTROL", "switching") and diagonals.
   - See study 07 technique 1 for the build in AE/CapCut/repo.
7. **Red payload words behind the subject** (29.5-32.3 "5", and the
   arcs that pass behind the head). Same layer order: bg -> text ->
   matted subject.
8. **Graphic punch cards on dark textured grey** (5.25 "SURE.", 7.0
   "THATS NEW", 23.71 "edit."). 0.4-0.7s each, between B-roll shots, with a
   squash/skew or strobe.
   - AE: precomp with a grunge texture bg; scale Y keyframe squash 100 ->
     80 -> 100 over 4 frames. Repo: text plate with `scaleY` spring.
9. **Strobe word** (23.71-24.17): the word "edit." alternates two styles
   every ~2 frames (white extruded vs. dark letters with neon outline).
   - Any NLE: two clips alternated on 2-frame cuts. Repo: style index =
     floor(frame/2) % 2.
10. **App-tile node graph** (9.63-12.79): rounded app icons connected by a
    pink-purple gradient line - "connected to" visualised.
    - Repo: SVG path with gradient stroke, dashoffset draw-on, icons pop
      with a small overshoot.
11. **Screen macro inserts** (22.54-23.71). Real UI shot (or screen
    recording) with shallow depth of field and a moving cursor.
    - AE: screen capture -> 3D layer, camera with DOF and a slight tilt.
      Repo: CSS 3D transform + depth blur on a screen-recording plate.
12. **Defocus whip into to-camera shots** (7.71, 24.17): 2 dark blurred
    frames then a ~4-frame focus pull.
13. **Comment-keyword CTA** (32.33-34.33) and a hard cut to black for a
    0.75s tail (clean loop point).

## Typography & colour

- Payload words: heavy rounded/grotesk display with a distressed
  (eroded/grainy) texture, red (look-alike: "Cooper Black"-ish rounded
  forms for "CONTROL"/"anytime"; distressed via a grain displacement).
  Estimate - identify the exact face by eye before buying.
- Connective words: clean geometric sans, mid weight, white (look-alike:
  Poppins Medium / SF Pro Display Medium), 3.5-5% of frame height.
- Pixel font: blocky bitmap face for "10"/"AI" (look-alike: Press Start 2P
  scaled up, or a custom 5x7 grid).
- Reaction words: rounded heavy teal (look-alike: Nunito Black).
- Colours (sampled):
  - Red payload: `#C00000`-`#C90000` on lit scenes; `#A02219`-`#A82013`
    on darker/graded scenes.
  - Teal accent: `#098BA0` (teal room); `#2E9396` in the list scene.
  - Connective text `#FFFFFF`; punch-card bg dark textured grey/red
    (~`#2E1614` mean on the "SURE." card).
  - Pink-purple gradient line on the app-tile graph (estimate
    ~`#E040A0` -> `#8040E0`).
- Grade: low-key cinematic, wood-panel warm tungsten with teal practicals;
  teal-graded variant used once as a "reveal" state.

## Pacing numbers worth stealing

- ~23 shots in 34.33s of content -> ~1.5s average shot (estimate from
  visual cuts; detector at 0.3 gave 10 shots, avg 3.51s).
- Punch cards: 0.46-0.71s. Screen macros: 0.54-0.63s.
- Longest holds: 2.9s (to-camera "5 tools") and 3.2s (list in MCU) -
  long holds carry the most text.
- Pixel-mosaic reveal: 6-8 frames. Pixel morph: ~5 frames. Grid
  transition: ~12 frames. Pillar wipe: ~12 frames. Strobe: 2-frame period.
- Defocus-in: 2 frames dark + ~4 frames focus pull.
- Black tail: 0.75s (18 frames).

## Audio / sound design

- VO-led over a driving bed (~131 BPM rough estimate).
- Onset clusters at the hook glitch (0.25-0.71), the CRAZIER tumble
  (~1.0-1.67), the grid transition (13.92-14.17) and the CTA (32.71-33.75)
  - consistent with glitch/whoosh SFX on the visual events, but the
  detector can't separate SFX from VO; confirm by ear.

## Step-by-step recreation plan

1. Script: hook claim -> "but this is new" turn -> product name -> what it
   does (list of 4) -> proof (real timeline) -> control -> pain removed ->
   comment keyword.
2. Shoot one moody location from many angles (wide, overhead, macro
   keyboard, over-shoulder, to-camera MCU, low-angle) plus a dolly past a
   door frame for the wipe.
3. Grade warm tungsten; prepare a teal-graded copy of the wipe shot.
4. Transcribe to word times; tag each word connective (white), payload
   (red, distressed), or reaction (teal).
5. Hook: pixel-mosaic reveal of the wide shot, pixel "10" -> "AI" morph,
   tumbling payload word; finish inside 1.5s.
6. Pillar wipe into the teal grade; add echo trails on the walk.
7. Insert 0.5-0.7s punch cards on dark texture for one-word reactions
   ("SURE.", "THATS NEW").
8. Build one pixel-block grid transition at the "one job" -> list turn.
9. Show the product with real screen macros (cursor, upload, captions).
10. Arc payload words around the head in to-camera shots; put one big
    number behind the subject.
11. CTA: comment keyword in quotes; cut to black for a ~0.75s tail.
12. QA: re-run cut detection at 0.12 to count shots; read on mute.

## Which skills in this repo apply

- `captions` - word timing and the three-role colour rule.
- `kinetic-typography` - pixel-font morph, distressed payload words,
  path text, strobe word.
- `motion-graphics` - app-tile node graph, punch cards, grid transition.
- `colour-theory` - red + teal accents over warm/cool grades.
- `edit-planning` - one-location multi-angle shot list.
- `audio-sync` - glitch hits on onsets.
- `deterministic-render` - seeded mosaic/grid transitions, echo blend.
- `video-clone` - for cloning the glitch/pixel-art look.
- `reference-deconstruction`, `video-reverse-engineering` - re-run with a
  lower scene threshold on dark footage.
