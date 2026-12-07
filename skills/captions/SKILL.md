---
name: captions
description: Word-by-word animated captions for talking-head and voiceover clips - timing, emphasis words, pop animation, and placement. Use on any speech-driven footage.
---

# Captions

Measurement source: the Instagram reference chosen for this video -
every video follows its own Instagram reference. The studies in
`docs/reference-analysis/` (e.g. `02-barsol-podcast-captions.md`)
are measured examples of how to measure, not a fixed style to copy.

## Strict rule (owner, 2026-12-01)

Caption style comes ONLY from the Instagram reference reel picked for
this video: colours, fonts, sizes, placement and animation are measured from it
(`docs/reference-analysis/`). Never invent a caption style and never
default to purple (or any) captions - the accent and base colours are
whatever the chosen reference measures to. If no reference is fixed for the edit, ask the owner before
styling captions.

## Timing source

Word timings come from a transcript with word-level timestamps (any local
whisper build gives these). Never estimate by ear for the final pass; the
ear pass is for choosing emphasis, not timing.

## The pop

- How many words are visible at once (single words or phrase chunks) is
  measured from the chosen reference - frame-step its captions. No fixed
  chunk-size default.
- Entrance, size and settle timing: measure from the chosen reference
  (frame-step its pops). Starting point only if the reference shows a pop:
  scale ~1.0 -> ~1.15 over ~4 frames @30fps.
- Whichever word the reference treats as active is its largest, brightest
  element; follow the reference.

## Emphasis words

- How many emphasis words per sentence is measured from the chosen
  reference; pick the words that carry the point. No fixed count default.
- Style: whatever the reference does for emphasis (accent colour, weight
  jump, italic or serif only if the reference shows it), held for exactly
  the spoken duration of the word, then back to base style.
- Hinglish/multilingual: emphasis works on romanised Hindi words the same
  way. Keep one base font that covers all scripts used; do not mix fonts
  mid-sentence.

## Placement

- Placement band comes from the chosen reference, measured as % of frame
  height. Keep clear of platform UI (bottom ~25% is covered by reel
  controls) unless the reference measurably differs and still reads.
- Never cover the speaker's mouth.

## Discipline

- Whether transitions sit on cuts or on captions is measured from the
  chosen reference - apply them the way the reference does.
- Glow usage (on captions or elsewhere) is measured from the chosen
  reference - apply glow only the way the reference does.

## Evidence from studies 06-22 (examples only)

These are measured examples from other reels. Apply a number or recipe
only if the chosen Instagram reference matches it; otherwise measure the
reference and ignore it.

Measured in `docs/reference-analysis/06-22` (study number in brackets;
"estimate" where the study marks it so). Words and numbers only - no
reference media in this repo.

- **Three-role colour rule.** White = connective words, one accent =
  payload words, sometimes a script/serif third style for feeling words:
  red payload on white connectives (07: `#C40000`-`#C90000`; 08: red +
  teal reaction words), neon green/yellow/red script + condensed caps (09),
  red hero words + thin handwritten accents (22), yellow keywords (15, 17).
- **Sizes (% of frame height, estimates).** Connective words 3.5-5% (07,
  08), 2-3% (09), 2.5-3.5% (13); payload words 10-40% (07 - IDEA/TIME
  fill ~35-40%); normal per-word captions ~4% with hero words 8-12% (17);
  tutorial body captions ~3-3.5% (11).
- **Cadence.** Connective words land every 3-5 frames, payload words on
  the stressed syllable (07). One word per 6-10 frames during speech, hero
  words held 0.5-1.0s (17). Stacked phrases build ~1 word per 6-8 frames;
  a CTA switches to one centred word every ~7-10 frames (16). Screen
  captions one word per ~0.25-0.5s (15). Type-on ~1 letter per frame
  (10). Caption blocks hold ~1.2-2.5s with the payload word landing
  ~0.3-0.5s after the block starts (09). Barsol pitch reels: 1-3 words per
  beat, behind-subject words hold 0.7-1.4s (13).
- **Placement.** Per-word captions centred at ~42-50% of frame height
  (chest/table line), not lower third (17); tutorial captions at ~62%
  down the frame (11).
- **Two-tier system** for long VO: small bottom-centre italic subtitle
  track (cap height ~1/45 of frame height) + designed keywords at
  ~1/8-1/6 of frame height (18).
- **Caption-free stretches are allowed.** Longest caption-free stretch
  ~6.1s in a talking-head tutorial; energy comes from ~2-3 caption pops
  per second in captioned stretches instead (21).
- **Glow is a system choice.** Glow captions appear where the whole reel
  uses glow (09, 15, 17, 21) - consistent with the selective-glow rule
  above.

## Measured animation vocabulary (frame-stepped 2026-12-01)

Entry styles actually used by the references, with frame numbers at 30fps
unless noted. Pick the entry the chosen reference uses for that word role;
do not apply one pop to every word.

- **Letter-by-letter hero build (02).** Condensed hero words accumulate
  ~1 letter per 1-2 frames, left to right (NOBODY: 7 frames to full width,
  then hold). Reads as a weighted typewriter, not a fade.
- **Type-on, 1 letter per frame (16, also 10).** Yellow serif-italic
  keyword "forever": f-f o-for-fore-forev-forever over 5 frames, glow
  arrives with the last letter.
- **Arc entry with motion blur (02).** A word can sweep in along a curved
  path with 3-4 ghost copies trailing along the arc (directional blur from
  actual velocity), settling in ~5 frames. The ghost trail is the
  signature; a clean pop does not read the same.
- **Script write-on (09).** Neon script words ("One step") draw themselves
  stroke by stroke over ~6-10 frames while plain caps words around them
  pop whole.
- **Slide-up giant word (07).** Background-scale payload words (35-46% of
  frame height, `#A40005`) rise into place over ~4 frames with a slight
  overshoot; the previous giant word slides out in the same beat.
- **Satellite script words (02).** Small connective words in a light
  handwritten/italic script (`#FCECE2`, ~3-4% frame height) sit around the
  hero word - intro phrase above-left, tail phrase below-right, overlapping
  the hero's bounds - and appear 2-4 frames AFTER the hero lands. Hero
  first, grammar second. Satellites also build LETTER-BY-LETTER at ~1
  letter/frame, not as a scale/fade pop (measured on "3 different",
  f535-548 in 02's reel).
- **Per-role styling within one composition (02, 09, 17).** A single beat
  mixes: ultra-condensed caps hero (60-86% frame width, scales to own its
  line), small bold caps connectives, script/neon accent words. One font
  size per block is the generic tell.
- **Asymmetric anchor (02, 17).** The composition's anchor moves between
  beats (center-left ~45-65% frame height for payload lines, higher for
  emphasis). A fixed centered grid is the generic tell.
- **Edge microtext (07).** Vertical white microtext (~1.5% frame height,
  rotated 90 deg) can run down both frame margins as decorative texture.
- **Step cards (11).** Tutorial step cards are 3-element compositions:
  script-font "Step" with coloured glow + white outlined numeral + glow
  sans keyword ("Tracking"), parked lower-left, static once in.
- **Hand-drawn accents (02, 16, 17).** Red scribble circles/arcs around
  speaker or word, "!!!" clusters, highlight boxes behind keywords
  (yellow `#FAFA0C` in 16, `#FAEC0B` with glow in 17). Drawn rough, not
  geometric.

Measured accent colours: barsol crimson `#B32433`/`#AF2231` (02);
johnbucog red `#A40005`/`#B10003` (07, 08); zache yellow `#FAFA0C` (16);
imzache yellow `#FAEC0B`, deep gold `#F5CE0E` (17); motionmix green
`#61EA51` (09); faisalintech lime `#A0FF58` (06); varculin green `#7AE926`
(11). Satellite cream `#FCECE2` (02).

Additional measurements (2026-12-01, second pass):

- **In-chunk swaps are hard cuts (02, 13).** A caption holds perfectly
  static, then the next caption appears on the next frame. No fade-out,
  no slide-out. Fades between in-chunk captions are a generic tell.
- **Four-style compositions (13).** One beat can mix tiny cream script
  satellites + red script on an arc + small white bold sans + red
  ultra-condensed hero + white serif italic caps, each word hunting its
  own gap around the subject (f281, study 13). Scattered placement, not
  a centered stack (also 22: "Nobody / care / about your logo" spread
  across the frame).
- **Numeral display cards (22).** Big numbers get their own solid-accent
  card ("1,000 / 10,000" on solid red, f216), separate from the
  talking-head caption system.
- **Persistent brand element (04, 19, 21, 22).** Every reel parks one
  constant element across all beats - footer CTA (21), mascot + title
  (04), end card held ~7s (19). Captions change; the brand layer doesn't.

Softness recipe (measured 2026-12-01 on reel 02 after owner feedback that
hard-rendered captions read harsh against the reference):

- **Letter entries grow, not pop.** Each letter scales ~1.26 -> 1.0 with an
  ease-out (cubic) over ~4 frames, with a ~2-frame alpha ramp and a small
  downward settle (~14px at 1080x1920). Verified on the "MEAN" build
  (f130-140): letters visibly grow while entering, and the whole
  composition keeps a slow scale drift after settling.
- **Hero red is deep, not bright.** Settled letters sample to a mean of
  ~(143,19,23) with an internal vertical gradient: top ~(141,3,5),
  bottom ~(146,52,60). Flat saturated red reads cheaper.
- **Shadows are ambient, not drop.** A wide, heavily blurred dark halo
  (blur ~10px at letter scale, low alpha ~110, offset only ~4-8px down),
  not a hard offset shadow. Letter edges themselves stay soft (~1-2px).
- **Satellites get the same treatment** - same build, same soft halo,
  just smaller and cream.

Hero weight and safe margins (owner review of the v6 test edit, 2026-12-07):

- **Hero caps stay light.** A heavy red all-caps hero reads clumsy next to
  the reference. Use a lighter condensed face (Bebas Neue, about 0.74x the
  cap height of Anton at the same size step) at ~190px on a 1080x1920
  frame, not 210px Anton. Keep the deep red and soft halo unchanged.
- **Hero width cap: 780px of 1080 (72%).** Longer hero strings ("45
  MINUTES", "10 SECONDS", "5 MINUTES") shrink to fit. The grow-in start
  scale is 1.12 (not 1.26) so the first frames also stay inside the margin.
- **Safe margin: 64px (6%) on both sides** for every caption element:
  hero, script satellites, white lead-ins and connective rows. A
  connective row wider than 1080-128px is scaled down as a whole, never
  clamped off-screen.
- **Check it by measurement, not by eye.** Render the caption layer over a
  black frame for every other frame and take the bounding box of pixels
  above ~60 luma. Whip-blur and flash frames at cuts are exempt (they
  smear the whole frame by design); everything else must stay >= 64px
  from the left and right edges.
- **A motion change smaller than ~1% of pixels will not be seen.** The v6
  motion-blur ghosts (0.28/0.13 alpha, 4 frames) and 1.2% drift measured
  0.26% mean pixel change versus v5 on 19 sampled frames: real but below
  what a reviewer notices. If a motion detail must be visible, make it
  larger or longer, and compare sampled frames before claiming it.
