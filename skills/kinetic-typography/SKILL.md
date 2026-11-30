---
name: kinetic-typography
description: Build word-by-word kinetic type sequences with measured timing, two-family type pairing, and frame-exact entrance animations. Use for title sequences, lyric/quote reels, and text-led hooks.
---

# Kinetic typography

Ground truth: `docs/reference-analysis/01-metros-kinetic-typography.md`.

## Type system

Two families maximum:
- **Emotional/display** - serif or script; carries the feeling word.
- **Information** - heavy sans; carries the fact word.

Mixing them within one phrase creates hierarchy for free. A third family
reads as a mistake.

## Timing rules (frames, at 30fps)

- Word entrance: 3-5 frames scale-up (1.0 -> ~1.1) with 2-3 frame settle.
- Minimum word hold: 12 frames before the next word lands.
- Phrase gap: 6-10 frames between phrases.
- A/B cut alternation for energy: ~15 frames per framing.
- End card: hold 60-90 frames (2-3s).

## Text-behind-subject

Layer order: background -> text -> masked subject. The subject cut-out sits
above the text so words pass behind it. Get the mask from a still frame
(remove.bg-style offline tools, or a rotobrush pass in any editor) and keep
it static unless the subject moves significantly.

## No-AI-feel checklist

- Easing is explicit (e.g. cubic-bezier(0.22, 1, 0.36, 1)), never "smooth".
- Every entrance is 3-5 frames, not 0 - instant pops read as template.
- Kerning/wrapping checked per word; no automated full-sentence dumps.
- Numbers in frames, not seconds-fractions like "0.33s".

## Evidence from studies 06-22

Measured in `docs/reference-analysis/06-22` (study number in brackets;
"estimate" where the study marks it so). Words and numbers only - no
reference media in this repo.

- **Text behind a roto'd subject** is the most repeated premium move in
  06-22 (09, 12, 13, 16, 22). Behind-subject words run 20-40% of frame
  height (13) and hold 0.7-1.4s (13).
- **Path text.** Arc/circle/ring/spiral words locked to the scene (10, 12,
  13, 15, 18, 22); arc captions ~5-6% of frame height (12), ~4-5% (13).
- **Type systems in practice run 3 styles, not 2,** when the third has one
  fixed job: condensed caps punch + rounded sans base + script accent
  (10, 12, 22); serif connectives ~2.5-3% vs heavy caps keys ~5-7% (16).
  Keep the two-family rule as the default and add a third only with a
  single job (estimate of intent, from the frames).
- **Build speeds.** Type-on ~1 letter per frame (10); condensed stacked
  type ~1 letter per frame at 24fps, "STORY" ~2-3 frames per letter (18);
  title word fades 3 and 5 frames, type-on ~1 char per 2-3 frames, step
  title stagger ~5 frames (11); text after an icon ~6 frames to full
  sharpness, ~2 frames stagger between words (19); hero-word slide-in
  ~12 frames ease-out, then a slow ~6% scale drift for ~12 frames (19).
- **Entrances.** Pixel-smear in 2-4 frames, snap zoom-out ~3 frames (07);
  pixel-mosaic reveal 6-8 frames, pixel morph ~5 frames (08); ellipse
  draw-on ~4 frames, list items ~6 frames each and ~0.6-0.8s apart (21).
- **Stop-motion texture.** Swaps every 2 frames at 24fps (07); ransom-note
  letters re-randomise every ~2 frames (15). This frame-held texture is a
  human-made tell worth copying.
