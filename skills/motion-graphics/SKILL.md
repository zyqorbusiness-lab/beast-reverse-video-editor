---
name: motion-graphics
description: Reusable motion-graphics patterns observed in top reels - branded wrappers, overlays, UI-typing animations, card cascades, and 2.5D fakes for 3D looks. Use when an edit needs graphic moments beyond captions.
---

# Motion graphics patterns

Ground truth: `docs/reference-analysis/02` (barsol), `04` (yunsan),
`05` (adito).

## Branded wrapper (showreel packaging)

Background (brand pattern) + rounded video window (~80-85% frame width,
consistent corner radius) + header sticker + progress element + end card.
The wrapper never changes mid-reel. See yunsan study.

## Overlay library (talking-head)

- **Context map**: dotted world map with pins, full width, under subject.
- **B&W photo cards**: desaturated photo + accent-colour numbers/labels.
- **Colour-block punch**: full-screen brand-accent block with one huge word
  (~1.5s minimum hold).
- **Masked pop-out**: subject cut-out over a graphic (arrow, burst).

## UI-typing animation

Frosted-glass card + animated cursor; type at ~3-4 chars per 10 frames
@24fps with a blinking caret; results stagger in 2-3 frames apart. Fake the
glass with: semi-transparent white panel, background blur, 1px light border.

## Card cascade

Duplicate a card into a curved array; each lands 2-3 frames after the
previous with slight rotation/scale decay. Cap at ~10 visible cards.

## 2.5D instead of 3D

On a free CPU-only toolchain, fake the adito look: layered PNGs with
parallax (background moves less than foreground), scale+blur for depth,
soft shadows. State plainly in delivery notes that it is 2.5D, not 3D.

## Evidence from studies 06-22

Measured in `docs/reference-analysis/06-22` (study number in brackets;
"estimate" where the study marks it so). Words and numbers only - no
reference media in this repo.

- **Portfolio wrappers** extend the yunsan wrapper: Source vs Signature
  dual card (10) and Before/After panel (21). The wrapper is static, the
  edit plays inside, name + DM line live on the wrapper. Build recipes in
  `skills/transitions-and-wrappers`.
- **Insert timing.** Graphic inserts last 2.4-7.6s and the speaker is
  never on screen >~6s without a graphic or reframe (06); first graphic
  beat at 0.25s (06). Poster cutaways 0.9-1.4s, B-roll card ~2s (12).
- **Element motion (frames).** Bubble fly-in ~10 to settle, pill grow 1,
  ribbon wipe-out ~10, scale-to-card ~6 (06); poster fly-in ~4, card pop
  1 white frame, card montage clip every ~0.25-0.5s (13); map-canvas pan
  ~12-20 per card, card entrance ~4 with blur, cards held 1.0-2.8s (16);
  3D notification front card settles ~8 (19); window-to-caret morph ~10,
  lockup morph ~10 then hold ~2s (20); face tiles scale up ~4-6 staggered
  ~3-4 (22); chapter tiles stagger ~2, arrow write-on ~8 (15); logo
  draw-on ~10 then fade to black ~12 (10).
- **Continuous virtual camera** through a UI world (19) and over screen
  recordings (15) replaces cuts with camera moves - 5 detected shots but
  ~14 designed beats in 27.3s (19).
- **Fake-native UI** (press ripple, spring popup, toggles, cursor paths)
  reads as craft only when it behaves like the real app (19, 20).
