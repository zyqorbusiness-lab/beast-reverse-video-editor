# Study: varculin - Hinglish After Effects tutorial (talking head + split-screen screen recording)

- Reel: https://www.instagram.com/varculin/reel/DYZNERDSwnG/
- Format: 720x1280 @ 30fps (as downloaded), 91.70s, 2751 frames
- Cuts: 16 detected at native fps (threshold 0.3): 1.90, 4.60, 5.13, 9.80, 14.60, 18.60, 26.40,
  29.40, 32.07, 36.13, 43.47, 54.10, 60.40, 64.60, 78.37, 80.30s. The detector misses the soft
  transitions (pixel-mosaic wipes and pixelate-to-PiP moves); from the contact sheets there are
  also scene changes at ~12.1, ~28.1, ~40.5, ~56.3, ~57.2, ~67.8 and ~81.9s. Real section count
  is about 23-24.
- Audio: 191 onsets, ~78.3 BPM estimate (rough onset autocorrelation; almost all onsets are
  speech syllables - this is a voice-led reel with a low bed).
- Speech: Hinglish (Hindi + English terms). analyze_video returned a Hindi-script transcript
  (lang "hi", 195 words) that is accurate in gist but garbled in places; the burned-in romanised
  captions are the more reliable text. Gist: "If you're a video editor you should know the
  highest-paying editing niche is real estate, and if you can do that real-estate editing style
  you can close high-paying clients easily. So let me show you how to make it in After Effects.
  First make a new comp and import your raw video. Step 1 Tracking: track the person - in the
  Tracker panel choose Stabilize Motion, put the square on the person... Step 2 Rotoscoping:
  press spacebar so AE selects the person through the whole video, then click Freeze to lock the
  selection (for roto in detail watch my other video)... Step 3 Captions: animate captions
  between the two layers - pick the text tool, write the captions, animate a little, put the text
  layer between the 2 layers... Now it's on your creativity what captions and graphics you put
  behind the person. I don't think I need to say follow me. Bye bye."
- Sampling: contact sheets at 4fps (16 sheets, all viewed); cuts from native-fps scene detection;
  specific moments checked at native fps (1.6-2.2, 2.2-2.8, 7.1-8.0, 11.8-12.4, 14.5-15.1,
  27.85-28.45s).

## What it is

A creator-tutorial reel: a talking-head host (grey wall, vignette, mic with RGB light) explains a
"text-behind-person" real-estate caption effect, and the how-to steps are shown as **screen
recordings framed as rounded cards on a branded white/lilac background**. Numbered step title
cards in neon glow type break the tutorial into Tracking / Rotoscoping / Captions.

Hook (0-9.8s): money + niche promise. "Highest paying editing niche" is spoken in the first 2s,
then a white motion-graphic title card "Real Estate / Editing Style" (1.9-4.6s), then a
collage of example real-estate reels with a spinning Bitcoin-style coin and "high paying
clients" text (5.1-9.8s). The payoff (the finished effect) is teased early through the example
collage and only shown fully at 80.3s.

## Timeline breakdown

| Time | What's on screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-1.90 | Host MCU, grey wall, heavy vignette, black hoodie, mic glowing purple | Locked-off talking head; 3-frame defocus blur (1.80-1.87) before the cut | 2-4 word romanised captions, white bold sans, centred at chest height; upcoming words dimmed, spoken word bright; key phrase "video editor" in magenta | VO from 0.2s |
| 1.90-4.60 | White card: house cut-out PNG with a long purple (#3010a0-ish) extruded shadow/beam to the left | Motion-graphic title card; hard cut in | "Real" magenta heavy italic fades in pale -> full over 3 frames (1.90-1.97) with a short slide; "Estate" purple gradient heavy italic fades in 2.03-2.17 (5 frames); magenta pill grows (2.20-2.37), then "Editing Style" types on in white inside it at ~1 char per 2-3 frames | onsets 2.47, 3.43 |
| 4.60-5.13 | Host | Short TH bridge | "aur agar tumko" | - |
| 5.13-9.80 | White background, 4 portrait cards of example real-estate reels (agents walking, "Buying or Selling in 2026", "let you tell") drifting and re-shuffling | Floating card collage; at 7.13 a black dot appears, grows and flips like a coin (edge-on spin 7.4-7.9), gains a yellow glow from 7.77, resolves into a silver Bitcoin-style coin; one card exits with a white flash 7.37-7.47 | ~8.25: "high" green heavy, "paying" small green, "clients" magenta-purple gradient, stacked under the coin | onsets 7.87-8.33 cluster |
| 9.80-12.10 | Host | TH | "to aao tumko batata hu isse after effects me kaise banate hai" | - |
| ~11.95-12.40 | Teal (#3de0b0-ish) and dark green diamond tiles fly diagonally from bottom-left, fully cover at 12.10-12.17, clear by ~12.40 | Pixel/diamond mosaic wipe, ~14 frames total, cut hidden under full cover | - | - |
| 12.17-14.60 | White bg with animated lilac diagonal bands; top card = raw footage (man walking in park) with magenta/purple border, bottom card = AE timeline screen recording | Split-screen "source + UI" layout, both rounded cards with drop shadow | none on the screen sections in this stretch | VO continues |
| 14.60-18.60 | Host | Step title over TH | "Step" purple gradient italic with strong purple glow fades in over ~4 frames (14.63-14.73); "1" white handwritten; "Tracking" lime-green neon glow fades in 14.77-14.87 (~5-frame stagger); glow pulses around 18.0 | - |
| 18.60-26.40 | AE Tracker panel card top, timeline/preview bottom, cursor visible | Screen-record cards; layout swaps between 2-card and 1-big-card | - | - |
| 26.40-28.17 | Host | TH | captions; "seekhni hai" gets a dark translucent box highlight | - |
| 27.93-28.17 | Host frame pixelates (mosaic ramp over ~4 frames), then a rounded white-outlined card containing the host pops in centred over the pixelated still | Pixelate-out + picture-in-picture "zoom back" | captions continue inside the card at small size | - |
| ~28.75-29.40 | Card content switches to a collage of car/roto example edits on pink torn-paper | PiP content swap (reference to the creator's other work) | - | - |
| 29.40-32.07 | 2-card screen recording | Hard cut | - | - |
| 32.07-36.13 | One large AE window card centred (menus, Pre-compose dialog) | Hard cut to single-card layout | - | - |
| 36.13-~40.5 | Host | Step title | "Step 2 Rotoscoping" - same purple/green glow system, word fades dim -> bright over ~6 frames | - |
| ~40.5 | Diamond mosaic wipe | Transition | - | - |
| 40.6-54.10 | Screen recordings; at 43.47 a zoomed crop of the AE toolbar (callout zoom), then roto view with person selected | Zoom-in callout cards (scale up a region of the UI) | - | - |
| 54.10-56.30 | Host | TH | "aur agar tumko rotoscoping bhi aur detail me seekhni hai..." | - |
| 56.30-57.20 | Pixelated host bg + PiP card of another of his videos (him holding a phone with an AE logo) | Pixelate + PiP cross-promo | - | - |
| 57.20-60.40 | Host | TH, share CTA | "aur video yaha tak dekh li to ise share bhi kar do..." | - |
| 60.40-64.60 | Screen recordings | Hard cut | - | - |
| 64.60-~67.8 | Host | Step title | "Step 3 Captions" | - |
| ~67.8 | Diamond mosaic wipe | Transition | - | - |
| 67.8-78.37 | AE preview: typing "Hello there", then a styled caption stack "Hello there / this is Your / Dealer / from us" playing on the tracked footage | Screen recording showing the result building | Captions inside the recording: white sans + one big word partly occluded by the walking man (text-behind-subject) | - |
| 78.37-80.30 | Host | TH | "kuch bhi matlab wahi jo tumhara client bolna hai" | - |
| 80.30-81.90 | Finished effect card: man walking with "Dealer from USA"-style caption behind him | Result reveal | Big caption behind subject | - |
| ~81.9 | Diamond mosaic wipe | Transition | - | - |
| 81.9-91.70 | Host, outro talk; ~88s a profile badge (round avatar + "varculin" + verified tick + name) pops in under the caption | Lower-third profile badge; no end card, ends on TH | "to mere ko nahi lagta hai mujhe follow kar do kehne ki zarurat padegi, bye bye" | VO to 91.1 |

## Techniques observed

### 1. Talking head + "screen card" tutorial layout
- Where: every screen-recording section (12.2-14.6, 18.6-26.4, 29.4-36.1, 40.6-54.1, 60.4-64.6,
  67.8-78.4).
- What: screen recordings never fill the frame. They sit as rounded-corner cards (magenta/purple
  ~3px border, soft drop shadow) on a white background with slow-moving lilac diagonal bands.
  Two layouts: (a) top card = footage being edited, bottom card = AE UI; (b) one big centred UI
  card for menus/dialogs.
- AE: background precomp (white solid + 3-4 rotated lilac rectangles with a looping position
  expression), screen recording precomps with rounded rectangle masks, Stroke effect, Drop
  Shadow. CapCut/Premiere: overlay track + Mask with round corners + Border effect + Shadow.
- Repo: a fixed `motion-graphics` template - background plate rendered once as a loop, screen
  recordings placed by a layout table (`two_up` / `one_up`), rendered via `deterministic-render`.
  Keep the 2-layout vocabulary; switching layouts is itself a "cut".

### 2. Neon-glow numbered step titles over the talking head
- Where: 14.6 (Step 1 Tracking), 36.1 (Step 2 Rotoscoping), 64.6 (Step 3 Captions).
- What: "Step" in purple gradient heavy italic with a wide purple glow; the number in white
  handwriting; the step name in lime-green neon with its own glow; staggered fade-on (~4 frames
  for "Step", name starts ~5 frames later), glow intensity pulses once later.
- AE: Text + Gradient Ramp, Glow (or Deep Glow) x2 with different radii, opacity keyframes
  staggered 5 frames; CapCut: text "Neon" effect + fade-in. Repo: `kinetic-typography` title
  style with a blur-composite glow (duplicate text layer, gaussian blur r≈20-40px at 1080w, add
  blend), staggered entry from a frame table.

### 3. Diamond pixel-mosaic wipe
- Where: ~12.0, ~40.5, ~67.8, ~81.9 (every TH -> screen handoff after a step title).
- What: rotated squares (diamonds) in teal and dark green sweep diagonally from bottom-left,
  cover the frame for ~2-3 frames, and clear the same way. ~14 frames end to end; the actual cut
  sits under the full cover.
- AE: transition preset (e.g. a "pixel/shape wipe" pack) or Card Wipe with rotation; CapCut has
  "Mosaic"/"Pixel" transitions. Repo: generate a diamond-grid alpha matte animated by
  `threshold(distance_along_diagonal - t)` and composite outgoing/incoming through it.

### 4. Pixelate-out to picture-in-picture
- Where: 27.93-29.40 and 56.30-57.20.
- What: the host frame pixelates over ~4 frames to big mosaic blocks (~20 blocks across), then a
  rounded, white-outlined card containing a live clip pops in centred over the pixelated still.
  Used for "watch my other video" references.
- AE: Mosaic effect keyframed, freeze frame underneath, card precomp; Repo: ffmpeg
  `scale=36:-1,scale=720:-1:flags=neighbor` ramp + overlay of the PiP card with a rounded mask.

### 5. Motion-graphic title card with long-shadow object
- Where: 1.90-4.60.
- What: product-style cut-out (house) with a solid purple extruded long shadow; two-word title
  with each word fading in from pale (desaturated) to full colour over 3-5 frames; a pill that
  grows horizontally then types the subtitle inside.
- AE: shape layer for the long shadow, Fill opacity/tint keyframes, Trim/scale-X on the pill,
  Typewriter preset. Repo: `motion-graphics` card + `kinetic-typography` type-on.

### 6. Coin-flip reveal over an example collage
- Where: 7.13-8.6.
- What: a black dot grows, spins edge-on like a flipping coin, catches a yellow glow, resolves
  into a silver coin; "high paying clients" stacks beneath. Meanwhile example cards drift and one
  exits on a white flash.
- AE: 3D layer Y-rotation on a coin PNG with a growing scale, Glow; Repo: pre-rendered coin
  sprite sequence or a scale-X cosine squash (|cos(theta)|) to fake the flip.

### 7. Karaoke-dim captions with a single accent
- Where: all TH sections.
- What: 2-4 word lines; words not yet spoken are dimmer, the active word is full white; some key
  words magenta; an occasional dark translucent highlight box behind a phrase.
- Repo: `captions` skill word timing from the transcript (re-time by ear, the auto transcript is
  garbled for Hinglish), opacity 60% -> 100% per word.

### 8. Defocus-out before a hard cut
- Where: 1.80-1.87 (3 frames) into the title card.
- AE: Camera Lens Blur ramp; Repo: gaussian blur ramp on the last 3 frames of the outgoing shot.

### 9. Profile badge lower third
- Where: ~88s. Avatar circle + handle + verified tick, a soft "follow" without saying it.
- Repo: reusable `motion-graphics` lower third.

## Typography & colour

- Caption font (TH): bold neo-grotesk sans (look-alike: Helvetica Neue Bold / Inter Bold),
  ~3-3.5% of frame height, white, centred at chest height (~62% down the frame).
- Title fonts: heavy extended italic with squared terminals for "Estate" (look-alike: Good Times
  / Eurostile Extended Black Italic); "Real" heavy italic sans; "Step" heavy italic; numbers in
  handwritten marker (look-alike: Permanent Marker). Step titles ~5-6% of frame height.
- Colours (sampled from frames, 16-level quantised, estimates): purple #3010a0 (title shadow /
  "Estate" dark end), mid purple #6040c0, magenta #f000c0 (pill, "Real", accent words), lilac
  background bands #e0b0f0, background white #f0f0f0-#f5f5f5, AE UI greys #101010-#202020. Neon
  green ~#7cff2a and mosaic teal ~#3de0b0 are eyeballed, not sampled.
- Grade: TH is near-monochrome (grey wall, black hoodie) with a strong dark vignette; the only
  colour in TH shots is the mic's RGB light, which happens to match the purple/green palette.
  The bright white graphic sections contrast hard against the dark TH sections.

## Pacing numbers worth stealing

- ~23-24 sections in 91.7s -> average ~3.9s per section; TH sections 0.5-4.7s, screen sections
  2.4-10.6s (longest 67.8-78.4 while the result builds).
- Hook density: 4 visual changes in the first 9.8s (TH, title card, TH, collage).
- Title word fade: 3 frames ("Real"), 5 frames ("Estate"); pill grow ~5 frames; type-on ~1 char
  per 2-3 frames.
- Step title stagger: ~5 frames between "Step" and the step name.
- Mosaic wipe: ~14 frames total, full cover 2-3 frames.
- Pixelate ramp: ~4 frames; PiP card appears within 1 frame (no visible scale-in).
- Defocus-out: 3 frames.

## Audio / sound design

- VO dominates; a quiet music bed underneath (not identified). Onset list is speech-driven and
  not useful for beat-cutting here; cuts follow sentence ends instead.
- Not confirmed by listening: whether the mosaic wipes and title card carry whoosh/pop SFX.
  The onset clusters at 2.47 and 7.87-8.33 coincide with the pill and coin reveals, which hints
  at SFX there (unverified).

## Step-by-step recreation plan

1. Record the host locked-off against a plain wall; grade to near-monochrome with a heavy
   vignette so graphics pop.
2. Write the script as: niche/money hook (<2s) -> title card -> proof collage -> "let me show
   you" -> Step 1..N -> result reveal -> soft CTA.
3. Build the background plate (white + slow lilac diagonal bands, 1080x1920 loop).
4. Capture screen recordings at high res; crop to the useful panel; place as rounded cards with
   a magenta border in the two_up / one_up layouts.
5. Make the title card: cut-out object + long shadow, two-word title with pale->colour fades,
   pill + typewriter subtitle.
6. Make one step-title template (purple glow "Step", handwritten number, green neon name) and
   reuse it for each step, staggered 5 frames.
7. Use the diamond mosaic wipe on every TH -> screen handoff after a step title; use plain hard
   cuts elsewhere.
8. Use pixelate -> PiP for references to other videos.
9. Burn karaoke-dim captions on TH sections only; fix the Hinglish wording by hand.
10. Show the finished effect near the end and close on the host with a profile badge.
11. QA: check UI text in the screen cards is readable on a phone (zoom callouts where not).

## Which skills in this repo apply

- `reference-deconstruction`, `video-reverse-engineering` (note: soft wipes evade the 0.3
  threshold - verify with contact sheets)
- `motion-graphics` (screen-card layouts, title card, PiP, lower third, mosaic wipe)
- `kinetic-typography` (glow step titles, type-on pill)
- `captions` (karaoke-dim word captions)
- `colour-theory` (monochrome TH vs purple/magenta/green graphics)
- `edit-planning` (step structure), `deterministic-render`, `qa-and-delivery`

## Frame-stepped measurements (2026-12-01, 30fps extraction)

Talking-head caption style (f355-363 stretch): white bold sans, lowercase,
lower-center (~78% frame height), 1-3 words per card ("banate hai"),
static hold, hard swaps.

Section transition into the step cards (measured f360-366, sequence sheet
seq_varculin_step.jpg): a diagonal wipe of dark translucent glass blocks
sliding down-left with glowing mint-green edges; full cover in ~6-7
frames @30fps. This is the reel's signature cut - every step card and the
screen-recordings enter through this wipe, not a plain cut.

Step card composition (from the earlier frame-stepped deep dive): script
keyword + large outlined numeral + glow sans label, neon green accent
(sampled #7AE926) on a branded white/lilac background.
