# Study: metros.creative - kinetic typography reel

- Reel: https://www.instagram.com/metros.creative/reel/DfFo9D0IZM0/
- 1080x1920 @ 30fps (native), 10.97s, 329 frames (all viewed, 6 contact sheets)
- Audio: 11 onsets, ~60.0 BPM estimate (sparse, percussive hits; rough
  onset-density estimate, not beat-tracked)

## What it is

A pure kinetic-typography piece. No talking head. Text is the footage.

## Techniques observed (with where they appear)

- **Mixed type pairing.** Serif display words sit next to heavy sans words in
  the same phrase; the contrast carries the hierarchy. Rule of thumb observed:
  the serif carries the emotional word, the sans carries the information word.
- **Text-behind-subject masks.** Words pass behind a masked silhouette
  (person/object cut out), so type integrates into the scene instead of
  floating on top. This is a layer-order trick: background, text, masked
  subject on top.
- **A/B cutting on a sub-second pulse.** The reel alternates two framings
  at cut intervals measured between 2 and 18 frames in the fast sections
  (full segment lengths from the native 30fps extraction: 1-61 frames).
  The earlier "every 15 frames" figure was a rough eyeball - treat the
  alternation as a fast, irregular pulse, not a fixed metronome.
- **Flame / light-flash transitions.** Scene changes ride a warm flash
  (flame frame or light sweep). The flash is 2-4 frames - long enough to
  register, short enough not to read as a dissolve.
- **End card.** "In Addition" style closing card, static, held.

## Numbers worth stealing

- A/B alternation: fast sections switch every 2-18 frames @ 30fps
  (measured on the native extraction; irregular by design)
- Flash transition length: 2-4 frames
- Word hold minimum: ~12 frames before the next word lands (estimate,
  not re-measured per word)

## What this teaches the toolkit

Kinetic type needs: (1) a two-family type system, (2) a mask layer for
text-behind-subject, (3) cut-period control measured in frames, and
(4) flash transitions restricted to scene boundaries. All four are in
`skills/kinetic-typography/SKILL.md` and demonstrated in
`examples/kinetic-demo/`.

## Frame-stepped measurements (2026-12-01, 30fps extraction, 329 frames)

Shot alternation measured on the f61-72 stretch (sequence sheet
seq_metros_entry.jpg): the reel runs a THREE-shot alternation, not two -
W (white-bg woman), R (red-bg woman, SIGUEME/NEVER display text),
O (outdoor man, script overlays). Pattern at f61-72 is literally 1 frame
per shot (W R W R ... with O interleaved every ~3rd frame). So the fast
pulse is 1-2 frames per shot in this stretch; the 2-18 frame range in the
earlier note covers the slower stretches. Treat 1-frame alternation as the
top gear.

Caption behaviour during the pulse: text is STATIC within each shot (no
per-frame animation); the motion energy comes entirely from the cut rate.
Words seen in this stretch: "SIGUEME" and "NEVER" (red ultra-condensed
display, full frame width, behind the subject), "your" (white script on
an arc, outdoor shot), "we built this space" (small white sans, lower
third, outdoor shot), "me" (serif italic, white-bg shot).

Transition into the next section: f72 = 1-2 frame white light burst
(washed frame with lens-flare streaks), then the red-silhouette section
(red bg, black subject silhouette, white script "tiempo" words).

Section map from a 24-point survey (frame = first frame of section):
f0 white-bg woman; f13 red-bg SIGUEME; f26 white; f39 "make the decision"
arc text; f52-91 SIGUEME A/B pulse; f104-169 outdoor man section ("For
Today's", "your"); f117-156 red-bg + outdoor pulse; f195-221 "una de estas
cuatro" red display; f234-260 red-silhouette "tiempo" section; f286-299
"EN SOLO" + "ICON?"; f336-403 red diagonal "EN 4 DIAS ... LIBERA ..."
stacks; f416-429 "DEAL" red display; f442 "give you" script; f455-468
"It's By Addition" serif card (end card, white on black, held ~14f+).
