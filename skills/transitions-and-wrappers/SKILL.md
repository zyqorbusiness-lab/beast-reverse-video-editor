---
name: transitions-and-wrappers
description: Frame-exact transition recipes (flash family - negative, silhouette, white, invert, 2-6 frame chains; whip/blur; pixel/mosaic wipes; letterbox collapse; ink/smoke/flame mattes; page wipes; match cuts; accelerating montage) and portfolio wrappers (Source vs Signature, Before/After panel), measured from reference studies 06-22. Use whenever an edit needs a cut that is more than a hard cut, or when packaging an edit as portfolio proof.
triggers:
  - "flash transition" / "negative flash" / "silhouette flash" / "invert flash" / "white flash"
  - "whip" / "blur transition" / "defocus cut" / "light leak"
  - "pixel" / "mosaic" / "glitch transition" / "grid transition"
  - "letterbox" / "bars close" / "frame-in-frame"
  - "ink reveal" / "smoke" / "flame wipe" / "torn paper" / "page wipe"
  - "match cut" / "montage" / "speed ramp of cuts"
  - "source vs signature" / "before after" / "portfolio reel" / "showreel wrapper"
---

# Transitions and wrappers

Measured examples (recipes are examples, not defaults; apply one only if it matches the chosen Instagram reference, else measure the reference): `docs/reference-analysis/06`-`22` (numbers below cite the
study number in brackets, e.g. "(12)" = study 12). The wrapper family
extends `04` (yunsan). Frames are at the reference's native fps - always
state the fps with a frame count; "2 frames" means 83ms at 24fps but 67ms
at 30fps.

Choosing a transition starts in `WHEN-TO-USE.md` (which style for which
video). This skill is the how.

## Quality bar (owner's standing rule - applies to every transition built here)

- **Looks fully human-made.** Nobody should be able to tell an edit is AI.
  For transitions that means: lengths vary with the cut they serve (2f on
  one, 3f on the next, a 6f chain where the idea changes) - never one preset
  length repeated across the reel; real motion blur on whips (2x-fps render
  + `BLEND=1`, or directional blur derived from actual velocity), not a
  uniform gaussian; flash frames built from the actual subject matte and
  actual footage, not stock overlays dropped on top; grain/texture carried
  through the flash frames so they don't read as clean digital white.
- **True 4K delivery.** Build transition plates and mattes at the delivery
  resolution - 3840x2160 (16:9) or 2160x3840 (9:16). A 1080p ink/flame/light
  -leak plate upscaled to 4K is the classic tell; source 4K-or-better
  mattes or generate them procedurally at 4K. Export through
  `tools/encode.sh` with `PRESET=4k-prores` (master) or `4k-h265`/`4k-h264`
  (10-bit, CRF 14). Full rules: README "Quality bar", `qa-and-delivery`,
  `deterministic-render`.
- **QA side-by-side** against the reference before delivery
  (`tools/side_by_side.sh`), checking transition lengths frame by frame.

## Measured numbers (the table to build from)

| Transition | Measured length | fps | Studies |
|---|---|---|---|
| Negative (invert) flash, per band | 2 fr (83ms) | 24 | 12 |
| Negative -> bloom -> radial zoom chain | 2 + 2 + 2 = 6 fr | 24 | 12 |
| Bloom flicker | 4 fr alternating bright/normal | 24 | 12 |
| Silhouette flash, red matte -> white glow matte | 2 fr red + 1-3 fr white | 30 | 10 |
| Silhouette flash, open | 2 fr red (+ "???") + 3 fr white glow | 30 | 22 |
| Silhouette flash, mid-reel | 2 fr red + 1 fr white | 30 | 22 |
| Silhouette strobe | white-normal-white or normal-white-normal, 1 fr each | 30 | 09 |
| Bloom -> silhouette -> invert chain | 9 fr | 30 | 13 |
| White ground -> glow silhouette | 8 fr | 30 | 13 |
| Flicker transition | 8 fr | 30 | 13 |
| Dip / bloom | 4 fr | 30 | 13 |
| Invert flash | 1 fr; bright + negative pair, both radial-blurred, 2 fr | 30 | 15 |
| Light-grey flash | 2 fr | 30 | 15 |
| White flash / halftone frame / glitch frame | 1 fr | 24 | 18 |
| White-flash chain (bloom -> vertical smear -> speaker silhouette ->
  dotted-pattern resolve) | ~9-10 fr total: 1 fr bloom, 2-3 fr full white
  with vertical directional smear, 2-3 fr silhouette hold, 2-3 fr pattern
  resolve; next section's first caption starts on the settle frame | 30 | 02 |
| Step card build (script word + outlined numeral + glow sans) | 3-element
  composition parks lower-left, static once in | 30 | 11 |
| Glitch + ink, milky dip | 2 fr | 24 | 18 |
| White/ink cluster | 4 fr | 24 | 18 |
| Card pop | 1 white frame on entry | 30 | 13 |
| Rounded-rect silhouette chain | 1 fr black + 2-4 fr rounded-rect bloom + 2-4 fr white-silhouette hold | 30 | 13 |
| Photo-swap flash | 1 fr solid-white rounded square between photos | 30 | 13 |
| Glass-block wipe, glow edges | 6-7 fr to full cover, blocks slide down-left | 30 | 11 |
| 3-shot alternation pulse | 1 fr per shot, 3 shots | 30 | 01 |
| Red wash flash | 1 fr full red wash over panel | 30 | 21 |
| Whip | 2-5 fr | 30 | 13 |
| Whip (directional blur) | 2-3 fr | 30 | 10 |
| Whip | 2 fr | 30 | 22 |
| Whips | ~2 fr and 4 fr | 24 | 18 |
| Gimbal whip pan, captions carried in blur | ~3 fr blur | 30 | 09 |
| Whip / match-on-action into prop | ~4 blurred fr before prop resolves | 24 | 07 |
| Tilt-up whip | ~8 fr | 30 | 14 |
| Rotational whip + white flash | 3 fr spin + 1-2 white fr | 30 | 17 |
| Light-leak whip | ~3 fr flare + 2 fr smear | 30 | 17 |
| Light leak | 2-4 fr | 29.97 | 16 |
| Light leak (full) | ~10-11 fr total, 1-2 near-white, cut under the white | 30 | 09 |
| Light-streak leak | 6 fr | 30 | 13 |
| White wipe | 2-3 fr | 29.97 | 16 |
| Tint flash | 3 fr | 29.97 | 16 |
| Blur / defocus cut | 1 fr smear out + 1 fr blurred in = 2 fr | 25 | 06 |
| Defocus-in | 2 dark fr + ~4 fr focus pull | 24 | 08 |
| Defocus-out before hard cut | 3 fr | 30 | 11 |
| Blur-swap between caption blocks | ~3-5 fr | 30 | 09 |
| Pixel-mosaic reveal | 6-8 fr | 24 | 08 |
| Pixel morph (font) | ~5 fr | 24 | 08 |
| Pixel-block grid transition | ~12 fr (~8x6 cells) | 24 | 08 |
| Pixel smear-in (words) | 2-4 fr | 24 | 07 |
| Diamond pixel-mosaic wipe | ~14 fr total, full cover 2-3 fr | 30 | 11 |
| Pixelate-out to PiP | ~4 fr ramp; PiP card in within 1 fr | 30 | 11 |
| Mosaic-to-reveal (face) | mosaic held under build, clean cut on reveal word | 24 | 18 |
| Letterbox collapse | ~6 fr | 30 | 10 |
| Letterbox collapse into strip | ~3 fr | 24 | 12 |
| Letterbox squeeze (+ 3D prop past lens) | ~12 fr | 30 | 22 |
| Letterbox band close | ~10-13 fr | 30 | 14 |
| Ink / smoke reveal | ~10 fr | 24 | 12 |
| Particle background dissolve | ~6 fr | 24 | 12 |
| Flame wipe | 3 full fr + ~4 fr burn-off | 30 | 15 |
| Torn-paper open | ~6 fr | 30 | 10, 13 |
| Dark-blob wipe (into end card) | ~5 fr | 30 | 22 |
| Page-edge wipe | ~6 fr | 30 | 14 |
| Held-layer dissolve (fg persists) | ~17 fr | 30 | 14 |
| Scan-line material swap | 17+ fr | 30 | 14 |
| Foreground-pillar wipe | ~12 fr | 24 | 08 |
| Push transition | 6 fr | 30 | 13 |
| Ribbon wipe-out | ~10 fr | 25 | 06 |
| Scale-to-card | ~6 fr | 25 | 06 |
| Scale-into-mockup | 3-4 fr | 29.97 | 16 |
| Window-to-caret morph | ~10 fr | 30 | 20 |
| Dip to grey | ~8 fr | 30 | 20 |
| Feed scroll whip | ~17 fr blur + ~5 fr slide-out (0.73s); short version 2 fr | 30 | 19 |
| Stop-motion swap | new item every 2 fr | 24 | 07 |
| Style-transfer flicker | 1-2 fr per style | 30 | 20 |
| Accelerating montage | 15 -> 10 -> 10 -> 7 -> 7 -> 6 (x8) -> 4 -> 5-6 fr; 19 cards in 4.27s | 30 | 20 |
| Card-as-window montage | a clip every ~0.25-0.5s | 30 | 13 |

## Rules

1. **Transitions sit on cuts, never mid-shot, never on a text entrance**
   (01-05 rule, held across 06-22).
2. **Flash budget: 2 frames at 24fps, 2-3 at 30fps per flash element.**
   More looks cheap (`WHEN-TO-USE.md`). Chains are built from 2-frame
   elements, not one long flash: 6 fr (12), 8-9 fr (13).
3. **Micro-transition style ceiling: nothing over 4 frames at 24fps**
   except one deliberate fade to black (18).
4. **Pitch reels: a new transition "event" on almost every section** -
   barsol's plain hard cuts are the exception (5 of ~19 sections) (13).
   Tutorials: one transition type reused at every layout hand-off (the
   diamond mosaic at every TH -> screen change) (11).
5. **The cut hides under full cover** - the white frame (09, 16), the
   fully covered mosaic frame (11), the burn (15). Never let both shots be
   readable through the transition peak.
6. **Accent-coloured or white only.** Flash/leak colours come from the
   palette (`colour-theory`); a negative flash reads cyan on a red scene
   because it is the red inverted - that is allowed (12).
7. **Detection doubles are the signature, not extra shots.** Multi-frame
   transitions fire 2-4 times in scene detection (06, 12, 13, 16, 18);
   count from sheets (see `reference-deconstruction`).
8. **SFX: one per transition maximum** (`audio-sync`). The loudest onsets
   in 13 (9.567s inside the flicker) and 14 (push into book, match cut,
   whips) sit on transitions - inferred, not listened to.
9. **Vary lengths with intent.** Same idea continuing = shortest
   transition (1-2 fr) or hard cut; new idea = chain (6-10 fr); act change
   = the longest move in the piece (5s push for the joke in 19).

## Build recipes

### Flash family

- **Negative flash** (12): `negate` on 2 frames at the cut (optionally
  only the top or bottom half for the split version).
  - AE: Invert on an adjustment layer, 2 frames; mask to half for split.
    CapCut: "Invert" effect clip at 0.08s. Premiere: Invert on adjustment
    layer.
  - Repo: ffmpeg `negate` with `enable='between(n,N,N+1)'`; split version
    = negate a cropped half and overlay.
- **Negative -> bloom -> radial chain** (12): incoming shot inverted as a
  silhouette over the outgoing for 2 fr, 2 overexposed white fr (Exposure
  +3 / `eq=brightness`), 2 fr radial zoom blur, then clean.
  - AE: Invert -> Exposure +3 -> CC Radial Blur (Zoom), 2 fr each.
    CapCut: "Invert" + "Flash" + "Zoom blur" clips at 0.08s each.
  - Repo: `negate` -> `eq=brightness=0.6` -> `zoompan` + `tblend`
    approximation of radial blur, 2 fr each.
- **Silhouette flash** (10, 22, 09, 13): person matte from the frame
  before the cut, filled flat red for 2 fr, then white + soft glow
  (radius ~60, intensity ~2 in AE terms) for 1-3 fr, then hard cut.
  Strobe version: white matte on single frames (09).
  - AE: Roto Brush (or segmentation alpha) -> Fill red / Fill white + Glow.
    CapCut: freeze frame -> "Remove background" -> "Fill" colour + "Glow",
    stack 2-3 one-frame clips.
  - Repo: segmentation matte once (rembg/MediaPipe), composite
    `mask * colour` over black or over the darkened plate; glow =
    gaussian-blurred mask added back; generate as a 3-5 frame clip.
- **White flash** (18, 16, 17): 1 frame solid white on the cut; carry
  grain into it (Quality bar).
- **Invert flash** (15): 1-2 fr, both radial-blurred. AE: Invert + CC
  Radial Fast Blur; CapCut: "Flash"/"Invert" trimmed to 2 frames; Repo:
  `invert_flash(frames=2, radial_blur=True)` generated transition.
- **Bloom / dip / flicker** (12, 13): bloom = Exposure +2-4 / Glow on 1-2
  frames; flicker = alternate bright/normal every frame for 4-8 fr.

### Whip / blur

- **Directional whip** (10, 13, 22): position jump + directional blur on
  the last 2 frames out / first 2 in. AE: Transform + Directional Blur or
  Motion Tile + Directional Blur; CapCut: "Whip"/"Swipe"/"Blur" at
  0.1-0.2s; Repo: render at 2x fps and `BLEND=1` in `tools/encode.sh`, or
  `tblend` / horizontal box-blur ramp on 2-3 frames.
- **Defocus cut** (06, 08, 11): Camera Lens Blur 0 -> 40 -> 0 over 3 fr
  across the cut (06 measured 1 fr out + 1 fr in at 25fps); CapCut "Blur"
  at its minimum (~0.1s); Repo: `gblur` sigma ramp centred on the cut
  frame.
- **Rotational whip + white flash** (17): radial motion blur 3 fr,
  mirrored on the incoming shot, 1 white frame. Repo: 3 stacked
  lower-opacity rotated copies + flash frame.
- **Light leak** (09, 16, 17, 13): leak sweeps in ~4 fr, 1-2 near-white
  fr with the cut under the white, clears 3-4 fr (09); short kit is 2-4 fr
  (16). Repo: animated radial-gradient blobs, additive blend, built at 4K.
- **Match-on-action whip** (07): outgoing motion blurs out, incoming
  prop enters spinning (~45 deg per frame) with ~4 blurred frames.
- **Tilt into inverted shot** (07): incoming clip rotated 180 deg,
  continuing the outgoing velocity for 3-4 fr with vertical blur.
- **Scroll whip** (19): animate the real feed content passing (heavy
  vertical motion blur ~17 fr) then a lateral slide-out ~5 fr - not a
  generic blur.

### Pixel / mosaic

- **Mosaic reveal** (08): nearest-neighbour downscale stepping 8 -> 16 ->
  40 blocks -> off, each held 1-2 fr, total 6-8 fr. AE: Mosaic with hold
  keyframes + Posterize Time; CapCut "Pixelate" in-animation ~0.3s; Repo:
  `scale=W/N:-1,scale=W:-1:flags=neighbor` with N stepping per 2 frames.
- **Grid transition** (08): ~8x6 cells flip in seeded random order,
  outgoing -> accent colour (+ shape) -> incoming, ~12 fr. AE: Card Wipe
  or staggered solid grid; Repo: cell switch frame = start + rank*k.
- **Diamond mosaic wipe** (11): rotated squares sweep diagonally from
  bottom-left, full cover 2-3 fr, ~14 fr end to end, cut under the cover.
  Repo: diamond-grid alpha `threshold(distance_along_diagonal - t)`.
- **Pixelate-to-PiP** (11): host pixelates over ~4 fr to ~20 blocks
  across, rounded white-outlined PiP card pops in within 1 fr.
- **Pixel smear words** (07): word rendered at 3-4 previous offsets with
  nearest-neighbour block size 8 -> 1 px and decreasing opacity, 2-4 fr.

### Letterbox collapse / squeeze / band

- **Collapse** (10, 12): top and bottom mask edges ease to centre in 3-6
  fr; the strip can become a torn-paper strip (12). AE: rectangle mask
  edges with Easy Ease or Scale Y of a precomp; Repo: animated crop/pad.
- **Squeeze with prop** (22): bars close ~12 fr while a 3D paper prop
  flies past the lens (CC Page Turn / Bend It + motion blur).
- **Band with subject breaking out** (14): base footage cropped to a
  ~26%-height band on black, the roto'd hero object composited unclipped
  so it pokes out; band closes in ~10-13 fr and can slide to make room.

### Ink / smoke / flame / torn paper / page

- **Ink/smoke reveal** (12): stock or generated ink-bleed alpha as track
  matte, ~10 fr. Repo: pre-rendered alpha via `asset-sourcing`, or
  noise-threshold matte generated at 4K.
- **Flame wipe** (15): 3 full-cover frames + ~4 fr burn-off; yellow
  #FAC919 / #FAE718 in that reel.
- **Torn paper** (10, 13, 22): torn-edge alpha opens ~6 fr over a
  colour page / B-roll strip. Build the torn-edge plates with `motion-graphics`.
- **Page-edge wipe** (14): push into pages, page edge sweeps diagonally,
  next shot shows through the gap, ~6 fr. Animated polygon mask.
- **Particle dissolve** (12): wall behind the host disintegrates over ~6
  fr revealing a new background; segmentation matte + noise-threshold
  dissolve.
- **Dark-blob wipe** (22): organic dark shape wipes into the end card in
  ~5 fr.

### Match cuts

- **Real plate -> restyled plate** (14): same framing, cut on an
  identical frame (26.63, 32.50, 33.13 in that reel). Repo: pair the
  plates and verify alignment by frame difference before cutting.
- **Shape match** (20): window narrows into the typing caret on the next
  page over ~10 fr - `morph_rect(from, to, frames)`.
- **Held-layer dissolve** (14): foreground (hands) stays on top for ~17
  fr while the background dissolves underneath (`xfade` on bg plates,
  fg composited over).

### Accelerating montage

- **Curve** (20): 15, 10, 10, 7, 7, then 6 x8, dipping to 4-5 near the
  end - 19 cards in 4.27s, each with a small push-in.
- **Audio**: duck the bed to near silence under it (RMS -33/-36 dB, no
  onsets 2.10-7.73s), return on the pivot word (20). See `audio-sync`.
- **Repo**: a frame list (e.g. `[15,10,10,7,7,6,6,6,6,6,6,6,6,4,5,6,5,6,5]`)
  drives clip durations; cards from one HTML template.
- Related: stop-motion swap every 2 fr at 24fps (07); card-as-window
  montage every ~0.25-0.5s (13); style flicker 1-2 fr per style (20).

## Portfolio wrappers

The wrapper is static for the whole reel; the edit plays inside; the name
and the DM/CTA line live on the wrapper, not in the edit. Same family as
the showreel wrapper in 04 (yunsan). Detection note: a full-frame scene
detector sees ~nothing (10: 2 cuts; 21: empty `cuts.txt`) - crop the
detector to the inner panel (see `reference-deconstruction`).

### Source vs Signature (10)

- Two rounded cards with a slight 3D tilt (right edge further away), drop
  shadow, both playing in sync. On 720x1280: Signature card ~59% of frame
  width (x~268-690, y~200-960); Source card ~28% width (x~65-265,
  y~432-885), partly tucked behind it. Multiply coordinates by 3 for
  2160x3840.
- Y-rotation ~-8 to -12 deg, corner radius ~16px at 720w (~48px at
  2160w), Drop Shadow black 60%, softness ~40.
- Labels: "SIGNATURE"/"SOURCE" small caps in dark pills with an accent
  sparkle; creator name bold sans ~3% frame height; CTA "For your own
  version" light ~2.3% + "DM Me" bold italic ~4.5%; big outlined italic
  monogram in the background. Background dark red gradient #4e0e05 ->
  #210502 with a pinstripe band.
- Outro: logo stroke draw-on ~10 fr behind the subject, whole frame
  (wrapper included) fades to black ~12 fr / ~0.4s.
- AE: precomp each version, CC Power Pin or 3D layers, rounded mask, Drop
  Shadow, label pills parented to cards. CapCut/Premiere: overlay tracks
  with rounded rectangle Mask + Basic 3D/perspective + shadow.
- Repo: fixed template in `deterministic-render` - background plate + two
  video layers with a perspective transform (ffmpeg `perspective` or CSS
  `perspective(...) rotateY(...)`), rounded mask, shadow, both layers
  driven from the same timeline offset so they stay frame-locked.

### Before/After panel (21)

- White page #FDFBFC; two rounded panels with tiny black "Before" /
  "After" tabs; Before ~60% the size of After, offset behind it to the
  left; Before is desaturated B&W, After is the graded edit on deep purple
  #210056 -> #340A74.
- Wrapper type: name heavy grotesk #2E2C2D; CTA regular with the key word
  bold in curly quotes.
- Inside the After panel: ~13-15 shots in 45.5s; energy from caption pops
  (~2-3/s in captioned stretches); chapter cards 1.6-2.6s.
- Repo: template inputs = raw clip, edited clip, name, CTA line; render
  the layout once, sync both clips on one timeline.

### Wrapper rules

- The wrapper never changes mid-reel (04, 10, 21).
- Both versions are time-locked; drift between Source and Signature
  breaks the comparison.
- At 4K delivery the inner panels are still far below full frame
  (Signature ~59% width) - render the inner edit at its panel size x the
  4K scale or larger, never a 720p re-edit scaled up into the panel.

## How to build in this repo's pipeline

1. Mark each transition in the beat sheet (`edit-planning`) as
   `{type, frames, fps, cut_frame, colour}` - e.g.
   `{type: "silhouette_flash", frames: [2, 2], colours: ["accent", "white_glow"]}`.
2. Generate mattes once per shot (person segmentation, cached PNG
   sequence at render resolution).
3. Render frames deterministically (`deterministic-render`), transitions
   as generated frames that read the frame clock - no wall-clock, no
   random without a seed.
4. Whips: render the segment at 2x fps and encode with `BLEND=1`; never
   blend across a hard cut.
5. Encode: `PRESET=4k-prores tools/encode.sh <ws> master.mov <fps>
   <audio>` for the master; `PRESET=4k-h265` for the upload file.
6. QA: `tools/qa_sheets.sh` + `tools/side_by_side.sh` against the
   reference; check each transition's frame count against the table above.

## Where else

- Captions inside transitions, path text, roto text: `captions`,
  `kinetic-typography`.
- Palette for flashes/leaks: `colour-theory`.
- SFX and ducking: `audio-sync`.
- Detecting these in a reference: `reference-deconstruction`.
