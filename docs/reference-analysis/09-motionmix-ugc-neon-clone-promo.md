# Study: motionmixstudio - "UGC isn't enough" studio promo, neon type + clone composites

- Reel: https://www.instagram.com/motionmixstudio/reel/DbfR5waTkN_/
- Format: 720x1280 @ 30fps (native vertical 9:16, 926 frames)
- Duration: 30.87s
- Cuts: 4 scene-cut detections at threshold 0.3 (0.03, 22.53, 22.73,
  26.93). A 0.12 re-run adds 2.63, 4.50, 6.30, 7.73, 8.43-8.77, 11.70,
  25.63. Confirmed by eye at native fps: real cuts at ~4.47 (hidden in a
  whip), 6.30, 7.73, ~8.53 (under a light leak), 22.63 (under a light
  leak), 25.53 and 26.93. 0.03 and 22.53 are silhouette-strobe frames,
  11.70/11.73 is a clone entering (composite, not a cut), and 2.63 is a
  caption swap. So 8 shots / takes, ~3.9s average.
- Audio: 23 RMS onsets, ~42.9 BPM (rough autocorrelation estimate,
  `tools/audio_events.py` at 30fps - not a usable tempo here). 22 of the 23
  onsets sit in 1.63-4.37s (the hook), one at 24.73. Mean -15.1 dB, peak
  -0.3 dB. Not listened to; see Audio.
- Speech: transcribed, but only partly. The transcript (72 words, English)
  starts at "UGC works..." (~5s on screen). The Hinglish opening ("Agar
  aapka bhi brand sirf UGC video bnata hai, so you are one step behind") is
  NOT in the transcript; it is read from the on-screen captions.
- Sampling / viewing note (rewritten 2026-11-29): an earlier version of
  this study was written without the frames actually being viewed, and
  several descriptions were wrong (e.g. the "BUT" card scale-down, the
  clone-entry strobe order, the logo build, the text layering). This
  version is from viewing all 6 contact sheets (4fps, 0-30.87s) plus
  native-fps 18-frame strips at 0.00-0.60, 1.20-1.80, 4.10-4.70,
  5.60-6.20, 6.15-6.75, 7.60-8.20, 8.30-8.90, 11.60-12.20, 18.10-18.70,
  22.40-23.00, 25.30-25.90, 26.80-27.40. Everything outside those strips
  is at 0.25s resolution; frame counts outside them are estimates.
  Colours were sampled from full-res frames at 1.7, 4.0, 6.2, 6.4, 19.5,
  26.5s (8-level quantised).

## What it is

A studio self-promo (agency ad) for Motion Mix Studio: one presenter (black
crop tee, black headband, wide jeans) in an underground car park, giving a
Hinglish/English pitch - "UGC alone keeps you one step behind; we make ad
films, photoshoots and cinematic video" - with a phone-number CTA. The look:
green-cast fluorescent car park, neon-glow word captions (green script +
yellow condensed caps + white sans), text that sits behind the presenter on
some words, a pink and a violet light-leak transition, and a locked-off
clone section where 2, then 3 takes of her share the frame.

Hook (0-1.8s): frame 0 is a tighter framing of her with her matte filled
solid white, frame 1 normal, frame 2 white again; the image then scales
down fast to a full-body wide (~0.10-0.20s) while "AGAR", "AAPKA", "BHI"
rise from below with vertical motion blur. A green neon script "Brand"
writes on behind her head with a 4-point sparkle, then a giant neon-green
condensed "UGC" rises up behind her (her head and body occlude its lower
half). The question targets brands that only do UGC; the glow type is the
visual hook.

Spoken (transcript, English part): "UGC works but it shouldn't be your
entire marketing strategy. At Motion Mix Studio, we don't just create UGCs.
We produce high quality ad films, creative photo shoots and cinematic
videos that can actually speak for your brand. Cheap qualities give views
and premium content builds brands. So if you also want to create premium
content, contact Motion Mix Studio and we will make sure that your content
speaks louder than anything."

## Timeline breakdown

| Time (s) | On screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-0.07 | Presenter, tighter framing (knees up); frames 0 and 2 have her matte filled pure white, frame 1 normal | Silhouette strobe (white, normal, white) | - | - |
| 0.10-0.20 | Image scales down from the tight framing to a full-body wide in ~3 frames | Fast scale-down / zoom-out (digital, estimate) | "AGAR" rising from below with heavy vertical smear | - |
| 0.20-0.57 | Wide, car park, she stands centre | Word rise-ins | White heavy grotesk caps "AGAR", "AAPKA", "BHI" arrive staggered at different positions, then settle into one small line at chest height | - |
| 0.57-1.20 | Same | Script write-on + glow, text behind subject | Green neon script "Brand" at head height, partly hidden behind her head; 4-point lens sparkle on the "d" | - |
| 1.20-2.60 | Same, slight push (estimate) | Text behind subject + rise | White serif italic "Sirf" on her chest (in front) blurs out; huge neon-green condensed "UGC" rises from below behind her, ~20% frame height, her head covers its base; white heavy caps "VIDEO BNATA HAI" blur in word by word in front of her | Onsets 1.63-2.60 |
| 2.60-4.37 | Same | Blur-swap of caption block | White heavy caps "SO YOU ARE" + green neon script "One step" top; yellow-orange glowing italic condensed "BEHIND" rises from the bottom with smear (~3.5s) and sits over her torso (in front) | Onsets 2.77-4.37 |
| 4.37-4.50 | Camera swings/tilts with heavy motion blur, captions smear and fade with it; by 4.47 she is mid-jump close to lens | Whip pan hiding a cut at ~4.47 (~3 frames of blur) | Captions ride the blur out | Last hook onset 4.37 |
| 4.50-6.30 | Ultra-low wide-angle (floor level), she leans forward, hands on knees, ceiling lights behind; slight roll | New angle | Yellow condensed letters "U", "G", "C" drop in one per ~0.25s stacked down the left edge; a red-orange vertical bar grows down behind them (~5.75-6.0); white serif italic "works" blurs in beside them | - |
| 6.30-7.73 | Flat dark grey card; "BUT" in giant heavy caps is a window showing the low-angle footage moving inside the letters | Hard cut to text-matte card; window stays roughly the same size (no clear scale change seen) | White heavy caps "IT SHOUDN'T BE" (on-screen typo) then "YOUR ENTIRE" slide in sideways with motion blur, ~3-4 frames per word (estimate), soft glow | - |
| 7.73-8.40 | Low-angle again, she leans toward lens, hands on thighs | Hard cut | Green neon script "Marketing"; yellow condensed "STRATEGY" rises with smear under it, in front of her | - |
| 8.40-8.73 | Pink-magenta light leak sweeps in from the lower left (8.40), floods the frame; new wide shot appears under it at ~8.53; full white 8.57-8.60; leak clears to the left by 8.73 | Light-leak transition, ~10 frames, cut hidden under the white | White heavy caps "MO / TION" (two lines) already visible inside the leak at 8.53-8.67 | - |
| 8.73-10.25 | New spot: full-body wide, white car and green pillar "56" behind; big black circle badge behind her head (her head overlaps its lower edge) | Logo build behind subject: a 3D camera lens flies in from the upper right (8.70-8.87) and lands as the "O", the two lines merge into one "M(lens)TION"; green neon "MIX" and a green headphones icon pop in (~9.0-9.5) | Yellow glow "STUDIO" rises from below (~9.25) | - |
| 10.00-10.50 | Badge scales/spins out with defocus | Blur-out | First words of next block fade in | - |
| 10.50-11.70 | Same wide | Word blur-in | White heavy caps "WE DON'T JUST"; green neon script "Create"; yellow condensed "UGC" | - |
| 11.70-11.80 | 11.70: one clean frame, text gone; 11.73: a second, much closer take of her appears in the left foreground while the wide take keeps standing behind; 11.77: the new clone's matte is filled white for 1 frame; 11.80 normal | Clone composite (locked camera); entry = normal, 1 white-silhouette frame, normal | - | - |
| 11.80-17.70 | Two of her: close foreground (talking, gesturing) + full-body background copy (hands clasped, crosses arms ~15.5) | Split-matte composite of two takes | White heavy caps "WE" / "PRODUCE" slide in from the right with blur; green script "High quality"; yellow condensed italic "AD FILMS"; blur-swap (~14.0-14.25) to script "Creative" + yellow "PHOTOSHOOTS"; blur-swap (~15.5) to script "Cinematic" + yellow "VIDEO" rising; then small white rounded-sans lowercase "that can actually speak for your brand" pops in word by word (~16.75-17.75) | - |
| 17.70-18.40 | A third take walks in from the right edge and stops at mid-right | Third clone comped in; no white strobe seen on its entry (checked 18.10-18.67) | Previous block blurs out | - |
| 18.40-22.40 | Three of her; foreground clone turns her head to look at the others (~18.75) | Three-take composite | Red neon script "Cheap", yellow condensed "QUALITY", white heavy caps "GIVE VIEWS"; blur-swap to red script "Premium", yellow "CONTENT", white "BUILDS BRANDS" | - |
| 22.40-22.77 | Blue-violet tint ramps over the frame (22.43-22.53); a fourth clone (MCU, hands steepled, centre) appears: white silhouette 22.53, real 22.57, white 22.60; violet leak washes to near-white 22.63-22.73 and the frame becomes that fourth take alone | Colour ramp + silhouette strobe + light leak; the incoming shot is introduced as a clone first, then takes over the frame (~11 frames) | Caption block stays on top until the wash | - |
| 22.77-25.53 | Single presenter, MCU from slightly above, low-key, hands steepled | New take | White serif italic "If you also want to" blurs in word by word; yellow condensed "CREATE"; blur-swap (~24.25) to larger yellow condensed "PREMIUM" + white script "Content" | Onset 24.73 |
| 25.53-26.93 | Hard cut to a closer take, white car behind; she raises both index fingers, then steeples hands, leaning in | Cut; previous caption defocuses across the cut | White script "Contact" + green heavy grotesk "MOTIONMIX" blur in (25.53-25.70); green "STUDIO" larger (~25.87); yellow heavy sans phone number "9958034032" | - |
| 26.93-30.87 | Cut back to the slightly wider MCU from above; ends on this shot, no end card | Hard cut | Small white heavy sans "And we will make / sure that" word by word (two lines, top third); blur-out ~28.25; white script "Your", green heavy grotesk "CONTENT", small white "speaks louder than / anything" word by word | - |

## Techniques observed

1. **Neon-glow word captions in three roles.** Script (green / red / white)
   = adjective or emotion; condensed caps (yellow) or heavy grotesk (green)
   = the payload noun; white heavy sans = connective words. Each phrase is a
   2-3 line stacked block placed in the empty space around her.
   - AE: text + Glow twice (tight ~10px at 100%, wide ~60px at 40%) or Deep
     Glow. CapCut: text "Glow" + neon preset. Premiere: duplicate text,
     Gaussian Blur, Screen blend.
   - Repo: render each word to a plate, add two blurred copies (small/large
     sigma) with additive blend; one colour token per role.
2. **Text behind the subject** on selected words: "Brand" (0.6-1.2), "UGC"
   (1.3-2.6), the logo badge (8.7-10.2). Other words (Sirf, BEHIND,
   STRATEGY, captions in the clone section) sit in front.
   - AE: Roto Brush on the presenter, stack plate -> text -> roto. CapCut:
     duplicate clip with "Remove background" above the text.
   - Repo: person-segmentation matte cached per shot, composite
     `bg -> text -> fg`.
3. **Rise-in with vertical motion blur** (AGAR/AAPKA/BHI, UGC, BEHIND,
   STRATEGY, STUDIO, VIDEO, CREATE). Payload words come up from below with a
   heavy vertical smear in ~4-6 frames (estimate; the AGAR rise is ~3
   frames at native fps).
   - AE: Position Y keyframe, strong ease-out, Pixel Motion Blur or CC Force
     Motion Blur. CapCut: "Rise"/"Slide up" in-animation with motion blur.
   - Repo: y(t) spring; vertical blur sigma proportional to velocity.
4. **Blur-swap between caption blocks.** The old block defocuses out while
   the next defocuses in over ~3-5 frames; no wipe. Seen at ~2.6, ~10.2,
   ~14.0, ~15.5, ~24.25, ~25.5, ~28.25.
5. **Silhouette strobe** (0.00-0.07, 11.77, 22.53-22.60). Single frames
   where the presenter's matte is filled solid white. Patterns seen:
   white-normal-white (0.00, 22.53) and normal-white-normal (11.77).
   - AE: matte (Roto Brush / Keylight) -> Fill white, enabled on the strobe
     frames only. CapCut: background-removed copy with a white "Fill", 1-frame
     clips.
   - Repo: segmentation mask; on strobe frames composite `mask * #FFFFFF`.
6. **Clone composites** (11.73-22.60). Locked camera; the wide take that
   starts at 8.53 becomes the background clone, a close take is added at
   11.73 (with a 1-frame strobe), a third take walks in from the right at
   ~17.7 (no strobe), and a fourth is introduced at 22.53 as the hand-off
   to the next shot. The foreground clone turns to look at the others.
   - Shoot: tripod, locked exposure, clean plate, each take re-positioned.
     AE: stack takes with feathered masks where they don't overlap, Roto
     Brush where they do. CapCut: overlay + mask/background removal.
   - Repo: per-take mask, composite back to front by feet y-position,
     shared grade.
7. **Text-as-window card** (6.30-7.73). Hard cut to a flat `#1C1C1C` card
   where "BUT" is a matte revealing the moving low-angle footage; white
   words slide in around it. No obvious scale change on the window across
   the hold.
   - AE: footage with "BUT" as Alpha Matte over a grey solid. CapCut: text
     mask on the clip. Repo: render "BUT" alpha, multiply with footage, over
     a grey plate.
8. **Light-leak transitions** (8.40-8.73 pink-magenta, 22.43-22.73
   blue-violet). Leak sweeps in over ~4 frames, 1-2 near-white frames, clears
   over ~3-4 frames; the cut sits under the white. The incoming element
   (the "MO/TION" logo, the fourth clone) is already visible inside the
   leak.
   - Any NLE: light-leak stock on Screen/Add over the cut. Repo: animated
     radial gradient blobs, additive blend, white frames at the cut.
9. **Logo build inside the edit** (8.73-10.25). Black circle badge behind
   her head; a 3D camera lens flies in from the upper right and becomes the
   "O" of MOTION while the two-line word merges to one line; neon "MIX",
   headphones icon and "STUDIO" pop in. Branding mid-ad, not at the end.
10. **Whip pan into a new angle** (4.37-4.50). Gimbal swing with ~3 frames
    of motion blur; the captions are carried by the blur; cut at ~4.47.
11. **Vertical letter stack + growing colour bar** (~5.25-6.30). "U", "G",
    "C" drop in one per beat down the left edge, a red-orange bar grows down
    behind them.
12. **Contact CTA as a caption, not an end card** (25.53-26.93): name +
    phone number on the closest shot. The reel ends on the slogan caption
    over the talking shot - there is no logo end card.

## Typography & colour

- Script: high-contrast formal script with big swashes (look-alike: "Great
  Vibes" / "Pinyon Script" / "Allura") in neon green, red or white.
- Condensed caps: tall, squarish, slightly italic, flat terminals
  (look-alike: "Teko SemiBold Italic" / "Saira Extra Condensed Bold
  Italic"); used for UGC, BEHIND, STRATEGY, AD FILMS, CREATE, PREMIUM.
  Estimate - no exact match identified.
- Heavy grotesk caps for connectives and the green payloads MOTIONMIX /
  STUDIO / CONTENT (look-alike: "Montserrat ExtraBold" / "Archivo Black").
- Rounded lowercase sans for "that can actually speak for your brand"
  (look-alike: "Nunito Black" / "Comfortaa Bold") - estimate.
- Serif italic: "Sirf", "works", "If you also want to" (look-alike:
  "Playfair Display Italic").
- Sizes (relative to 1280px height, estimates from sheets): connective
  2-3%; script 4-6%; payload caps 7-10%; hook "UGC" ~20%; "BUT" window
  ~12-15%.
- Colours (sampled, 8-level quantised):
  - Neon green core `#18F800`, glow halo `#70F858`; CTA green `#60D860`.
  - Yellow `#F8D858` / `#F8D048`, deeper `#F8C020`; CTA number `#F8E850`.
  - Red-orange bar `#D83810`; red script (sparse sample) `#F82828` /
    `#F85050`.
  - Card grey `#1C1C1C` (corner pixel; frame mean `#1F1E1E` incl. window).
  - Light leaks: pink-magenta and blue-violet (eyeballed, ~`#E070C0`,
    ~`#7050FF`; not sampled).
- Grade: low-key green-cast fluorescent car park (frame means `#2B4B24` at
  1.7s, `#383623` at 19.5s), crushed blacks, warm skin; captions are the
  brightest things in frame.

## Pacing numbers worth stealing

- 8 shots / takes in 30.87s (~3.9s average) but a visible "event" (caption
  swap, clone, flash, logo) roughly every 1-1.5s (estimate from sheets).
- Caption blocks hold ~1.2-2.5s; the payload word lands ~0.3-0.5s after the
  block's first word.
- Silhouette strobe: 1 frame white, 1 normal, 1 white (or a single white
  frame between normals).
- Opening scale-down: ~3 frames. Whip: ~3 frames of blur.
- Light leak: ~10-11 frames total, 1-2 near-white frames.
- "BUT" card: 1.43s. Logo badge hold: ~1.5s.

## Audio / sound design

- Voice-led over a bed; 22 of 23 onsets fall in the hook (1.63-4.37s),
  consistent with percussive hits or SFX under the first captions, after
  which the bed sits under the VO. The BPM figure (42.9) is meaningless.
- No onset was detected at the light leaks or clone entries; any whooshes
  there are quiet relative to the VO. Not confirmed by ear.

## Step-by-step recreation plan

1. Location: one dark, characterful space with practical light (car park,
   stairwell). Gimbal for the hook/low-angle, tripod for the clone section.
2. Script in the audience's language mix (Hinglish hook, English body):
   question hook -> "but" turn -> what we do (3 items) -> cheap vs premium
   -> CTA with number -> slogan.
3. Shoot: hook wide (plus a tighter take for the opening frame); a jump +
   gimbal whip into a floor-level wide; 3-4 locked-off clone takes
   (one full-body, one close, one walking in, one MCU that becomes the
   next shot); an MCU from above; a closer lean-in.
4. Grade green-cast low-key; keep skin warm.
5. Caption system: script / condensed caps / heavy white sans, two-pass
   glow, one colour per role; roto the presenter for the words that go
   behind her.
6. Hook: white-silhouette frames 0 and 2, fast scale-down to wide, word
   rise-ins, "Brand" script behind head with sparkle, giant "UGC" rising
   behind her.
7. Whip cut into the low angle; U/G/C letter stack with growing bar.
8. "BUT" text-window card on `#1C1C1C`.
9. Pink light leak into the new spot, logo badge build behind her (lens as
   the "O").
10. Clone section: add a clone per beat (1-frame white strobe on entry),
    blur-swap captions per item.
11. Violet ramp + fourth clone strobe + violet leak into the MCU take.
12. CTA: name + number on the closest shot; end on the slogan caption (no
    end card).
13. QA: proof every caption (the reference ships "SHOUDN'T"); check glow
    doesn't clip faces; check roto edges where text sits behind her.

## Which skills in this repo apply

- `captions` - three-role caption system, word timing.
- `kinetic-typography` - rise-ins with motion blur, text behind subject,
  text-as-window card, letter stack.
- `motion-graphics` - logo badge build, light leaks, silhouette strobe.
- `colour-theory` - neon green / yellow / red on a green-cast grade.
- `edit-planning` - clone-take shot list on a locked camera.
- `deterministic-render` - matte-driven strobes and clone compositing.
- `audio-sync` - hook caption hits on the dense intro onsets.
- `reference-deconstruction`, `video-reverse-engineering` - scene
  detection both over-reads (strobe frames) and under-reads (composites,
  leak-hidden cuts) this kind of edit; count events by eye.
