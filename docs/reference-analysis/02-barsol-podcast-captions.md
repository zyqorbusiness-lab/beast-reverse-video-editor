# Study: barsolmedia - podcast talking-head with caption system

- Reel: https://www.instagram.com/barsolmedia/reel/Dd1Mf7xzsbm/
- 1080x1920 @ 30fps (native), 26.77s, 803 frames (all frames extracted 1:1;
  contact-sheet survey + frame-stepped sequences at f19-33, f78-87, f410-425,
  f440-451, f760-773; pixel colours sampled on settled frames)
- Audio: 41 onsets, ~62.1 BPM estimate (rough onset-density estimate)

## What it is

Podcast/talking-head clip elevated with a disciplined caption and overlay
system. The footage is ordinary; the edit is the product.

## Caption system (frame-measured 2026-12-01)

The captions are NOT a centred word-pop stack. Each beat is an asymmetric
composition built from three roles:

1. **Hero word.** Ultra-condensed extra-bold caps (Anton/Bebas family),
   solid crimson, measured `#B32433` / `#AF2231` on settled frames
   (`NOBODY` f28, `MISTAKE` f60). Width 63-86% of frame, cap height roughly
   10-29% of frame height depending on word length - the word scales to own
   its line, it does not keep one fixed point size. Slight rotation
   (about -3..+3 deg) is common; never perfectly mechanical.
2. **Satellite script words.** Small connective words ("Here's what",
   "tells you", "about working") in a light handwritten/italic script,
   cream-white (measured `#FCECE2`), placed AROUND the hero word:
   intro phrase sits above-left of the hero, tail phrase sits below-right,
   often overlapping the hero's bounding box. They are ~3-4% of frame
   height. They carry the grammar; the hero carries the payload.
3. **Accent marks.** Hand-drawn red scribbles, circles and arcs around the
   speaker or a word; "!!!" clusters; location pin labels ("canada").

### How words enter (frame-stepped)

- **Hero words build letter by letter, left to right** (f19-f26: "NOBODY"
  accumulates ~1 letter per 1-2 frames, width grows 131->453 px over 7
  frames, then holds). The build reads as a fast typewriter with weight,
  not a fade.
- **Arc entries with real motion blur.** "exposed" (f446-f451) sweeps in
  along a curved path: 3-4 red ghost copies trail along the arc
  (directional blur from actual velocity), then the word snaps settled
  within ~5 frames. The ghosts are what make it feel hand-animated; a
  clean scale-pop does not read the same.
- **Satellites fade/pop in after the hero lands** (2-4 frames), never
  before it. Order is always: hero first, grammar second.

### Grouping and placement

- 1 hero word + 1-3 satellite words per beat; beats change roughly every
  0.5-1.2s on speech rhythm.
- Compositions sit center to center-left at ~45-65% frame height, but the
  anchor moves beat to beat (up for emphasis lines, lower for throwaway
  lines) - the layout follows the speaker's eyeline and gesture, not a
  fixed grid. Never a vertically centred uniform stack.
- The hero word can overlap the speaker's chest/legs freely; it never
  covers the mouth.

## Transition at the section break (f78-f87, frame-stepped)

White-flash chain, ~9-10 frames @30fps:

1. f78: last settled frame of scene A (caption stack still on).
2. f79-f80: white bloom erupts from the speaker position; the outgoing
   frame smears VERTICALLY (directional blur) under the white.
3. f81-f83: full-white frames; the incoming scene resolves behind a white
   SILHOUETTE of the speaker; a teal dotted/halftone pattern rides the
   flash and dissolves.
4. f84-f87: scene B settled; the next hero word ("Eve...") starts its
   letter-by-letter build immediately.

So the flash is not a dip-to-white: it is bloom -> vertical smear ->
silhouette hold -> pattern resolve, and the first caption of the new
section lands on the settle frame.

## Other overlay vocabulary

- **Dotted world-map overlay with pins** drops in under the subject.
- **B&W photo inserts with red stat numerals** ("400", "160" price tags).
- **Full-frame colour-block typography**: "STANDARD" fills the frame on a
  solid red block (f720) - palette break used as a punchline beat.
- **Grade:** teal-orange base, deep red backdrop, vignette; whites slightly
  warm. Grain present through flash frames.
- **Logo outro:** black card, red/white BARSOL MEDIA mark, two contact
  lines in small grey caps; static hold >= 2.5s (f760-f803+).

## What this teaches the toolkit

The barsol look = three-role caption compositions (condensed hero + script
satellites + hand-drawn accents), letter-by-letter hero builds, arc entries
with velocity blur, and a 9-10f white-flash chain at section breaks. A
centred two-colour word-pop stack with one fixed font size is the generic
approximation this study replaces. `skills/captions/SKILL.md` animation
vocabulary encodes the measured numbers.
