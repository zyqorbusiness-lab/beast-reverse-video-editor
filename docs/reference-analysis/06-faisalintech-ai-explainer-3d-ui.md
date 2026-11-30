# Study: faisalintech - AI explainer, talking head + 3D UI motion graphics

- Reel: https://www.instagram.com/faisalintech/reel/DfSLmowPcAr/
- Format: 960x720 @ 25fps (as downloaded; 4:3 file, 1556 frames). The
  content is framed 4:3; the original upload may be a different crop, so
  treat absolute pixel sizes below as relative to this 4:3 frame.
- Duration: 62.24s
- Cuts: 21 scene-cut detections; 17 after merging 1-frame doubles (the
  defocus/blur transitions trigger twice: 3.04/3.08, 40.36/40.40,
  47.80/47.84, 54.56/54.60) -> 18 shots. Several graphic-to-graphic moves
  inside the 3D scenes are not detected as cuts (they are camera moves).
- Audio: 93 RMS onsets, ~93.8 BPM (rough autocorrelation estimate from
  `tools/audio_events.py` at 25fps; the bed is soft and the voice dominates,
  so the BPM is not trustworthy). Mean -16.8 dB, peak 0.0 dB.
- Speech: transcribed (English, 191 words, voice-over/talking head
  throughout).
- Sampling: contact sheets at 4fps (11 sheets, all viewed); cuts from
  native-fps scene detection; specific moments checked at native fps
  (1.60-2.32, 2.90-3.62, 18.10-18.82, 25.60-26.32, 31.60-32.32, 40.10-40.82,
  51.40-52.12, 56.30-57.02).

## What it is

Educational "creator explains tech" reel - episode 1 of a 4-part series on
generative AI. A seated talking head in a warm living-room set, interrupted
by fully designed motion-graphics inserts: dark-mode chat UI, 3D-tilted
prompt cards, particle "diffusion" reveals, and lime pill labels. One accent
colour (acid lime) ties every graphic together.

Hook (0-3s): first spoken line "If you want to create realistic AI images
or videos" is captioned on screen while a lime ribbon swoops into frame; at
1.76s a 1-frame zoom-blur punches into a black dot-grid burst where ~20
circular AI-portrait bubbles orbit a lime pill reading "Images or Videos".
The visual payoff lands inside the first 2 seconds, before the sentence
ends.

Speech (transcript, condensed): "...I share all my secrets in this 4 video
series... how it works, how to prompt it and which model to use... two
types of AI models... language models or LLMs like GPT or Claude. They
predict the next word... image and video generators... use something called
diffusion. It starts with pure noise like TV static and removes it step by
step... Video works the same, with time added... motion, camera movement
and detail consistent... These models predict, they don't truly understand.
So you have to provide them clear instructions... In the next video I'll
show you how to write prompts... See you in the next one."

## Timeline breakdown

| Time (s) | On screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-0.25 | Speaker, starts defocused, resolves sharp | Focus-pull open (blur -> sharp) | - | VO starts immediately (0.0s) |
| 0.25-1.76 | Wide seated talking head; thick lime ribbon arcs in from bottom-left to top-right | Ribbon stroke reveal (trim-path) | Top-centre 2 lines: small white "If you want to" + black bold text on lime pill "Create Realistic" | Onsets 0.40-0.88 (VO) |
| 1.76-1.80 | 1 frame zoom/motion blur on footage | Blur punch transition, 1 frame | - | Onset 1.80 (whoosh-ish) |
| 1.80-3.04 | Black bg, radial lime dot-grid burst; lime pill grows from a thin bar (1 frame) to full width; ~20 circular image bubbles fly in from edges with DOF blur and settle into an orbit | Radial burst + particle fly-in, ~10 frames to settle | Pill text "Images or Videos", black bold sans on lime | Onsets 1.88, 2.00 |
| 2.75-3.08 | Lime ribbon sweeps across the bubble scene | Ribbon wipe transition (double-detected cut 3.04/3.08) | - | - |
| 3.08-6.24 | Black: stacked statement "I'll share / [secrets] all my / in this [4 video thumbs]" with lime audio-waveform strip below, ribbon S-curve trailing | Word-by-word build on black, inline icons/pills replace words | White bold sans; keyword "secrets" in lime pill; 4 mini video thumbnails used as a word | Onsets 3.28-5.20 |
| 6.24-7.00 | Speaker MCU (punched in) then quickly zooms back to wide | Jump cut + digital push-out | - | - |
| 7.00-11.00 | Wide speaker; segmented lime ring (4 arcs) rotates around his head; translucent lime "spotlight" cone points from ring to a label that moves position (right, left, top) | Tracked HUD ring + rotating cone; labels blur-swap | Two-tier label: small white kicker ("how it", "how to", "which") + big white bold word ("works", "prompt", "models to use") | VO list rhythm, onsets 7.16-9.80 |
| 11.00-12.76 | Ring scales out; slow push-in on speaker | Digital zoom 100% -> ~115% (estimate) | - | - |
| 12.76-18.36 | Wide; lower-third box: thin white outline rectangle, lime pill tag "Categories" on its top edge, soft lime glow from bottom | Lower-third card, holds ~5.4s | "There are two main types of AI models you'll hear about" white regular sans, 2 lines | - |
| 18.36-19.84 | MCU; ChatGPT and Claude logos (white) right of head, separated by a lime vertical divider | Jump cut with 1-frame defocus; logos reveal | Logos as text | - |
| 19.84-25.04 | Black 3D space: dark chat input bar ("+", mic, lime send button) + lime chat bubble "How does AI generate images?"; text lines stack upward word by word ("It / It turns / It turns text into...") with newest word glowing lime | Dot-grid burst open; 3D camera drift/tilt; next-token cascade | Mono-weight sans, older lines grey, active token lime | Onsets 20.0-20.92 (UI ticks, estimate) |
| 25.04-25.84 | Wide speaker, quick push-in | Push-in | - | Onsets 25.24-25.68 |
| 25.84-27.60 | Pale lime-white bg: huge black "Images & Videos / GENERATORS"; floating pills "+ Midjourney", "+ Runway", "+ Nano Banana", "+ Seedance", "+ GPT Image", "+ Sora" at different depths with DOF blur; ribbon passes | 1-frame horizontal motion-blur whip in; parallax drift | Heavy grotesk all-caps title; pills alternate lime/black and black/lime | Onsets 26.08-26.84 |
| 27.60-31.84 | Black UI: input bar; a lime "prompt card" (dense small black text, "IMPORTANT:" in bold) tumbles in 3D; an image card below is assembled by lime pixel squares | 3D card + pixel-scan build | Tiny body text on card (not meant to be read) | Onsets 27.6-31.12 |
| 30.90-31.84 | Ribbon loops through frame with text on its path | Text-on-path ribbon | "They use something called" black on lime ribbon | - |
| 31.84-32.80 | Light noisy bg, "DIFFUSION" in tall condensed black 3D type | Slit/whip transition in and out (~1-2 frames each) | Condensed display caps | Onset 31.84/32.0 |
| 32.80-40.36 | Front view: prompt card + image card starting as scattered noise points, lime particles converge, image sharpens; thin white wires curl between card and image; second pixel scan | Particle denoise reveal; plexus-style wire strokes | - | Onsets 33.68-39.28 |
| 40.36-42.72 | Wide speaker | 2-frame defocus transition (graphics smear -> blurred footage -> sharp) | - | Onsets 40.48-40.88 |
| 42.72-47.80 | 3D: a rounded video card with stacked frame layers beneath it (time = depth), lime diamond icon, wires to lime pills "Motion", "Camera", "Consistent" | Orbiting camera, shallow DOF, pills drop in one per VO keyword | Small bold sans in lime pills with line icons | Onset 43.0, 44.84, 45.92 |
| 47.80-51.50 | MCU then wide; lower-third outline box with lime "Important" tag | Defocus cut; typewriter reveal | "These models predict, they don't truly understand" in white, quoted | Onsets 47.9-51.28 |
| 51.50-52.00 | Lime ribbon starts at the lower third, eats it, exits top-right | Ribbon wipe-out, ~10 frames | - | - |
| 52.00-54.56 | Footage scales down into a rounded-corner card on a pale lime-white gradient; ribbon lassos his head and runs under him | Scale-to-card (~6 frames), text on path | "So you have to provide them clear instructions" black on lime ribbon | Onsets 52.44-53.64 |
| 54.56-56.48 | MCU then wide | 1-frame defocus cut | - | Onsets 54.72-55.52 |
| 56.48-57.80 | A fan of tilted image cards (AI images of himself) with lime edge glow spreads out BEHIND his head, then folds back | Behind-subject insert (roto/segment matte) + simultaneous push-in over ~12 frames | - | Onsets 56.52-57.48 |
| 57.80-60.64 | Wide talking head | Hold | - | - |
| 60.64-62.24 | MCU; handwritten lime "See u Soon!" with squiggle writes on next to his head | Write-on stroke, ~0.75s | Handwritten script, lime | End |

## Techniques observed

1. **Single-accent system (acid lime on dark).** Every graphic - ribbon,
   pills, ring, waveform, particles, prompt card, write-on - uses one lime.
   Footage stays warm and natural; graphics carry the brand.
   - AE: one colour control on a null, linked via expressions to every
     fill. CapCut/Premiere: save a colour preset / Essential Graphics brand
     colour.
   - Repo: one `ACCENT` token in the composition theme
     (`skills/colour-theory`), referenced by every overlay component.
2. **Ribbon as connective tissue** (0.25, 2.75, 31.0, 51.5, 52.0). A
   thick lime stroke that enters, wipes, carries text on its path, and
   erases the previous graphic. Width ~4-5% of frame height (estimate).
   - AE: shape layer path + Trim Paths (start/end offset, ease-out),
     taper on; text layer with Path Options on the same mask.
     CapCut: no native text-on-path - prerender from AE or use a ribbon
     PNG sequence. Premiere: Essential Graphics can't path-text; prerender.
   - Repo: SVG path + `stroke-dasharray`/`stroke-dashoffset` animated per
     frame; text via `<textPath>` with `startOffset` keyed in frames
     (`skills/motion-graphics`, `skills/deterministic-render`).
3. **Blur/defocus transitions of 1-2 frames** (0.0, 18.36, 40.36, 47.80,
   54.56). They replace hard cuts between framings and between
   graphics/footage. Measured: 1 frame smear on the outgoing shot, 1 frame
   blurred incoming, then sharp.
   - AE: Camera Lens Blur keyed 0 -> 40 -> 0 over 3 frames across the cut.
     CapCut: "Blur" transition trimmed to its minimum (~0.1s). Premiere:
     Gaussian Blur on adjustment layer, 2-3 frames.
   - Repo: per-frame CSS/ffmpeg `gblur` with sigma ramp centred on the
     cut frame; detection doubles (cuts 1 frame apart) are the signature.
4. **Zoom-blur punch into a radial dot-grid burst** (1.76). Footage gets a
   1-frame zoom blur, then a black frame with a radial halftone dot field
   and a lime pill that grows from a sliver to full width in 1 frame.
   - AE: CC Ball Action / Grid + Polar Coordinates for the dot field,
     scale keyframes with overshoot on the pill. CapCut: "Zoom blur"
     transition + overlay a prerendered burst.
   - Repo: canvas-drawn dot grid with radius-dependent scale, pill width
     spring (overshoot ~10%, settle ~8 frames - estimate).
5. **Orbit of image bubbles around a keyword** (1.8-2.75). ~20 circular
   thumbnails fly in from offscreen with blur and settle on a loose ring.
   - AE: images on 3D layers parented to a rotating null; CC
     Particle World with texture layer is the fast route.
   - Repo: deterministic seeded positions; each bubble lerps from an
     offscreen radius to its ring slot over ~10 frames with a stagger of
     ~1 frame.
6. **Inline icons replacing words** (3.08-6.24). "secrets" becomes a lime
   pill; "4 video" becomes four mini-thumbnails sitting in the line.
   - Repo/AE: treat the line as flex-row tokens where a token can be text,
     pill, or image group.
7. **Tracked HUD ring + spotlight cone pointing at labels** (7.0-11.0).
   - AE: track the head (Tracker or Mocha null), parent a dashed-arc
     shape layer; cone is a trapezoid with gradient opacity rotated toward
     each label. CapCut: keyframe the ring manually (head barely moves).
   - Repo: head position from a face/pose tracker JSON (or a static
     anchor - the subject is seated), ring rotation in degrees/frame.
8. **Lower-third outline card with pill tag** (12.76, 48.0). Thin white
   1-2px rectangle, lime tag pill straddling its top edge, lime glow from
   below, typewriter text.
   - Any NLE: rectangle + text; repo: a reusable `LowerThirdCard`
     component (tag, body, reveal mode = typewriter).
9. **3D UI mock-ups** (19.84, 27.60, 42.72): dark chat input bar, tumbling
   prompt card, stacked video frames with wires to pills; camera drifts in
   3D with shallow depth of field.
   - AE: 3D layers + camera with DOF, Plexus-style wires via Trapcode or
     shape paths. Blender is a valid alternative.
   - Repo: CSS 3D transforms (`perspective`, `rotateX/Y`) on HTML cards
     in a Remotion/HyperFrames-style render, blur via `filter` by z-depth.
10. **Pixel-scan / particle denoise reveal** (29-31, 33-36, 39). The image
    is assembled from lime square pixels, or resolves from scattered noise
    points - a literal visual of the word "diffusion".
    - AE: Card Dance / CC Pixel Polly, or a noise matte with stepped
      threshold. Repo: grid of cells, each with a seeded reveal frame;
      lime overlay square fades as the photo cell appears.
11. **Next-token text cascade** (20.5-25). New line = previous line + one
    word, lines stack upward, newest token lime.
    - Repo: generate lines from the sentence programmatically; one token per
      N frames.
12. **Scale-to-card on pale bg** (52.0). Footage shrinks to ~75% (estimate)
    into a rounded rectangle over ~6 frames, revealing a lime-white
    gradient, so the ribbon can wrap around it.
13. **Behind-subject card fan** (56.48). Image cards emerge from behind
    the speaker's head and shoulders while the shot pushes in.
    - AE: Roto Brush 3 matte duplicated above the cards. CapCut: "Remove
      background" on a duplicate track above the overlay.
    - Repo: segmentation matte (e.g. rembg/MediaPipe) per frame; layer
      order bg -> cards -> matted subject (same lesson as study 01).
14. **Handwritten write-on sign-off** (60.64). Script "See u Soon!" stroke
    reveal, ~0.75s.

## Typography & colour

- Display: heavy geometric/grotesk sans (look-alike: Inter Black / General
  Sans Bold / Satoshi Black) for "GENERATORS"; tall condensed caps
  (look-alike: Anton / Bebas Neue extruded) for "DIFFUSION".
- Body/labels: clean sans (look-alike: Inter Medium/Semibold), white.
- Pill text: bold sans, black on lime; or lime on near-black.
- Handwritten: casual marker script for the sign-off.
- Sizes (relative to 720px frame height, estimates): hook caption ~4%
  (small kicker) and ~5% (pill line); lower-third body ~3.5%; spotlight
  label big word ~6-7%; "GENERATORS" ~12%.
- Colours (sampled from frames):
  - Lime accent `#A2EF4A` (ribbon, pills; median of saturated greens at
    1.6s and 26.5s); brighter UI lime `#88ED04` on the black prompt-card
    scenes; `#C8F045` where it blends over warm footage.
  - Graphic bg: near-black `#000000`-`#0A0A0A`; light scenes pale
    lime-white gradient (mean `#CCDEB4`, estimate).
  - Text: white `#FFFFFF`; pill text `#000000`.
- Grade: warm practicals (amber lamp), teal-navy sofa and jacket - a mild
  teal/orange look; graphics are kept neutral black so they read as a
  different "layer" of the video.

## Pacing numbers worth stealing

- 18 shots in 62.24s; average shot 3.46s; 2.73 cuts per 10s; shortest
  0.84s, longest 6.76s (the 3D diffusion insert).
- Talking-head/graphic alternation: graphics inserts last 2.4-7.6s; the
  speaker is never on screen for more than ~6s without a graphic or a
  reframe.
- Blur transitions: 1 frame out + 1 frame in (2 frames total) at 25fps.
- Bubble fly-in: ~10 frames to settle; pill grow: 1 frame.
- Ribbon wipe-out of lower third: ~10 frames; scale-to-card: ~6 frames.
- Behind-subject fan + push-in: ~12 frames out, held ~0.8s, ~3 frames back.
- Lower-third holds: ~5.4s and ~3.5s.
- First graphic beat: 0.25s; first full-screen graphic: 1.80s.

## Audio / sound design

- Voice-led; a soft music bed under it (BPM estimate unreliable).
- Onset clusters line up with graphic entries (1.80, 25.24-26.84,
  31.84) - consistent with whooshes/UI ticks on transitions, but the
  detector cannot separate SFX from VO plosives; label by ear before
  copying.
- No audible gap between VO sentences at graphic insert boundaries - the
  graphics ride over continuous VO (J/L style).

## Step-by-step recreation plan

1. Record a seated talking head, locked-off wide, warm practical in frame;
   shoot at 4K so MCU punch-ins (~150%) are digital.
2. Cut the VO tight; transcribe to word timestamps.
3. Mark beats: hook keyword, each list item, each concept noun ("LLM",
   "diffusion", "motion/camera/consistent"), the "important" line, the
   sign-off.
4. Build the theme: lime `#A2EF4A`, black, white; Inter/Satoshi + one
   condensed display + one script.
5. Hook: ribbon trim-path (0.25-1.5s) + two-line caption with pill; at the
   end of the sentence, 1-frame zoom blur into the dot-grid burst with
   orbiting bubbles.
6. Alternate wide/MCU on sentence boundaries with 2-frame defocus
   transitions.
7. For each concept noun, build one 3D UI insert (chat bar, prompt card,
   stacked frames) with a slow camera drift and DOF; 3-7s each.
8. Visualise the process literally (pixel-scan for generation, noise ->
   image for diffusion, token cascade for LLM).
9. Two lower-third cards with pill tags for the "category" and "important"
   lines; typewriter in, ribbon wipe out.
10. One behind-subject moment (segmentation matte) near the end.
11. Close on a handwritten lime write-on.
12. QA: check every lime matches the token; check blur transitions are
    2-3 frames, not a default 0.5s dissolve.

## Which skills in this repo apply

- `captions` - hook caption and lower-third typewriter text.
- `motion-graphics` - ribbon, pills, HUD ring, lower-third cards, 3D UI
  inserts, card fan.
- `kinetic-typography` - token cascade, inline icon words, "GENERATORS"
  / "DIFFUSION" cards.
- `colour-theory` - single lime accent on dark/warm footage.
- `edit-planning` - beat sheet from transcript keywords.
- `audio-sync` - snapping graphic entries to VO words.
- `deterministic-render` - SVG/CSS-3D graphics rendered per frame.
- `reference-deconstruction`, `video-reverse-engineering`, `rea-video` -
  for re-running this teardown at shot level.
