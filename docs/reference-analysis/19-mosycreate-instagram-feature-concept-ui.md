# Study: mosycreate - "Instagram Save Reminders" UI feature concept

- Reel: https://www.instagram.com/mosycreate/reel/DfAcnNpsKy0/
- Format: 960x720 @ 30fps (as downloaded; 4:3 file, 1166 frames). Treat
  pixel sizes as relative to this 4:3 frame; the original upload may be a
  different crop.
- Duration: 38.87s (designed content ends ~27.3s; ~11s of end card)
- Cuts: 4 scene-cut detections (0.10, 4.50, 6.57, 8.00) -> 5 detected shots.
  This is almost entirely one continuous virtual camera moving through a UI
  world, so the detector sees very little; the real "beats" are camera
  moves, whips and scene swaps inside the comp (~14 beats counted on the
  sheets, estimate).
- Audio: 58 RMS onsets, ~138.5 BPM (rough autocorrelation estimate from
  `tools/audio_events.py` at 30fps). All 58 onsets fall in 0.07-18.33s;
  per-second RMS drops from about -15 dB to -25/-39 dB from 19s on (see
  Audio). `audio_events.json` was not present in the workspace; the script
  was re-run on `assets/ref_audio.wav` into scratch.
- Speech: transcribed (English, 52 words, voice-over only, 0.07-27.2s).
- Sampling: contact sheets at 4fps (7 sheets, all viewed); cuts from
  native-fps scene detection; specific moments checked at native fps
  (0.0-0.6, 1.7-2.7, 4.3-5.1, 5.6-6.6, 11.1-11.8, 13.5-14.4).

## What it is

A hand-made product-concept reel: "what if Instagram had Save Reminders?"
Pure motion design of a fake-but-plausible Instagram UI (post cards,
bookmark icon with a clock badge, reminder popup, push notifications, feed
metadata "Reminder time: Next week"). No face, no footage except the
images inside the posts. A virtual camera glides, zooms and whips through
a light-grey UI space, with VO and kinetic words carrying the pitch, ending
on a joke ("that photo of her?" / "Forever?") and a "MADE BY A HUMAN" card.

Hook (0-2s): the VO starts at 0.07 with "See it, like it, save it, scroll"
- four verbs, each acted out on a real-looking post: red handwritten
annotations draw on ("like it" -> heart, "Save it" -> bookmark), then a
heavy motion-blur scroll. Every viewer recognises the gesture loop in
under 2 seconds.

Speech (transcript, verbatim): "See it, like it, save it, scroll. And just
like that, you lose it in your huge collection. But what if Instagram had
saved reminders? Save a post, set a reminder and done! Instagram's gonna
notify you when you need that post, that reference, that tutorial or that
photo of her. Forever?"

## Timeline breakdown

| Time (s) | On screen | Edit technique | Text / caption style | Audio / SFX |
|---|---|---|---|---|
| 0.00-0.10 | 3 frames of a soft-focus full-frame crop of the post photo (motocross rider, blue sky) | Open on a defocused close-up | - | VO "See it" from 0.07; onset 0.07 |
| 0.10-0.57 | Left half of the post (white poster, blue "SEE IT!!") wipes in from the left; rider cut-out overlaps both halves | Wipe + focus pull to sharp in ~3 frames; slight scale-down settle | Poster type is part of the image | Onsets 0.17, 0.27 |
| 0.57-1.75 | Zoom-out to the whole post card on light grey; red handwritten "like it" with arrow to the heart, heart fills red; "Save it" with arrow to bookmark, bookmark fills; camera drifts down to the caption and Follow button | Continuous zoom-out + drift; write-on handwriting annotations | Red marker script annotations (hand-drawn) | Onsets 0.67-1.60 (verbs) |
| 1.75-2.67 | Feed scrolls up with heavy vertical motion blur (~17 frames, 1.97-2.53), new posts flash past; whole column slides off to the left (~5 frames) revealing dark | Scroll-whip + lateral exit (native-checked) | - | Onsets 1.83-2.63 ("scroll") |
| 2.67-3.75 | Dark background, warm orange glow bottom-left, magenta glow bottom-right | Gradient-light background, slow fade-up | "And just like that . . ." small grey/white sans, words fade in; a white cursor enters and drag-selects "And" | Onset 3.33 |
| 3.75-4.50 | "You lose" larger white bold; small thumbnail of the post pops in with a dashed selection outline; cursor flicks across | Word build + thumbnail used as a word; 2 frames horizontal blur out (4.47-4.50) | White bold sans, grey-to-white word states | Onsets 3.97-4.40 |
| 4.50-5.60 | Hard cut to light grey: huge "IN YOUR" pink-to-orange gradient type, out of focus, camera pans left; extruded 3D white cursor tumbles in with drop shadow; wall of saved-post thumbnails enters from the right | Hard cut on motion + continuous lateral camera move (native-checked) | Huge heavy sans, vertical gradient pink->orange, defocused | Onset 5.20 |
| 5.60-6.53 | Thumbnail wall exits left; "COLLECTION" slides in from the right, eases to a stop by ~6.13 (~12 frames), then drifts down in scale ~6% (estimate) | Slide-in ease-out + slow scale drift; 1 blur frame out | Black extended heavy sans (wide) | Onset 5.93 |
| 6.57-8.00 | Black with dim dot-matrix (LED dot) grid; "But," enters blurred, then "But, what if"; IG glyph; magenta/orange glows sweep up from the bottom corners | Hard cut to dark "question" world; blur-in text | "But," white bold; "what if" lighter grey weight | Onsets 6.67, 7.47, 7.77 |
| 8.00-9.25 | Light grey: extreme close-up of post caption "...Instagram had Save Reminders?" and a new bookmark-with-clock icon; camera pans right | Macro UI pan | Black sans; "Reminders" with a pink-orange gradient sweep | Onsets 8.37-8.83 |
| 9.25-11.33 | Cursor clicks the bookmark (grey press ripple); reminder popup springs out of the icon: "Reminder" toggle, Month/Day/Time dropdowns (Apr, 15, 09:00), "Everyday" toggle, blue "Apply Reminder" button; toggle turns green; cursor presses Apply (blue ripple) | UI interaction animation: press ripple, spring-scale popup from icon origin, toggle state change | iOS-style UI type (SF-like sans) | Onsets 9.40-10.97 (clicks/VO) |
| 11.33-12.25 | Popup sucks back into the bookmark (~4 frames, motion blur); big 3D extruded black bookmark with clock badge lands tilted with a ground shadow and wobbles | Shrink-into-icon transition + 3D icon spring (native-checked) | "And done..!" black bold, blur-fades in word by word, sharp ~6 frames after the icon lands | Onsets 11.50, 12.20 |
| 12.25-13.67 | Bookmark scene blurs out right; "Instagram's gonna [notification chip] you" - a mini push notification is used inline as the verb | Inline UI-as-word sentence | Small black sans | Onsets 12.37-13.43 |
| 13.67-15.00 | 2-frame vertical whip; 1-2 empty grey frames; IG push notifications rise from the bottom in 3D perspective as a stacked deck; front card lands flat in ~8 frames; zoom to "Instagram / when you need that post (alarm emoji)!!" | Whip + 3D card cascade (native-checked) | Notification card UI | Onsets 14.10-14.57 |
| 15.00-18.25 | Vertical phone feed column with black sides; post 1 (photo with hand cursor) caption "[ That reference ]", post 2 (After Effects graph editor screenshot) "[ That tutorial ]"; feed metadata line "Reminder time: Next week" under the username; quick zoom into "button" and back | Scrolling feed, punch-zoom on a detail | Bracketed captions in a dark translucent box, small white text, under each post; "[ Ommm... ]" | Onsets 15.03-18.33 (busiest stretch) |
| 18.25-25.75 | Post 3: warm golden backlit photo of a woman; camera pushes into the photo until it fills the frame; rounded corners with a warm bloom; pull back to header "imher_" and "Reminder time: Every day ( forever )" | Long slow push (~5s) for the joke beat | "[ that photo of her? ]" bracket caption | Level drops ~15 dB at ~19s (bed cut, VO only?) |
| 25.75-27.25 | Tilt up onto the metadata line while a heavy oval vignette closes in (spotlight) | Iris-vignette spotlight | Yellow handwritten "Forever" scribble writes on stroke by stroke with a zigzag underline | VO "Forever?" ~26s (RMS bump to -23 dB) |
| 27.25-30.75 | Hold on the spotlight + scribble | Hold | - | Quiet |
| 30.75-38.00 | Dissolve to black; "MADE BY A HUMAN" small white bold caps, "@mosycreate" grey below; at 32.25 "An unofficial concept for Instagram" tiny white at the bottom | End card, ~7s hold | White bold caps ~1/40 frame height (estimate) | Quiet tail |
| 38.00-38.87 | Fade out | Fade to black (~0.6s) | - | Fade |

## Techniques observed

### 1. Continuous virtual camera through a UI world
Where: 0.57-6.53 (zoom-out, scroll, pan through "IN YOUR" to the thumbnail
wall to "COLLECTION"), 8.0-9.25, 15.0-27.25. Only 4 hard cuts in 38s.
How (AE): build all UI elements as 2D/3D layers in one big comp, drive a
3D camera (or a null parented to everything) with eased position/zoom
keys; enable motion blur (shutter 180-360) so fast moves smear. CapCut:
one long canvas image + keyframed scale/position + "Motion blur" effect.
How (repo pipeline): a `camera` track in the scene spec (x, y, zoom per
keyframe with easing); render each element in world coordinates and
apply the camera transform; generate motion blur by sub-frame sampling
(average 4-8 sub-frames) on fast segments.

### 2. Fake-native UI interactions (press ripple, spring popup, toggles)
Where: 9.25-11.33 (bookmark click, reminder popup, toggle, Apply press),
11.33 (popup sucked back into icon).
How (AE): popup scale from the icon's anchor point with overshoot
(spring expression or ease with 105% overshoot), press = expanding circle
with fading opacity, toggle = knob position + colour swap over ~6 frames.
CapCut: PNG layers + "Bounce" keyframe curves.
How (repo pipeline): `motion-graphics` UI component library: `Ripple`,
`SpringPop(origin)`, `Toggle(state)`, `CursorPath`. Rebuild real app UI in
HTML/SVG at 1:1 for crisp scaling, rendered via `deterministic-render`.

### 3. UI objects used as words inside a sentence
Where: 3.75 (post thumbnail inside "You lose [thumb]"), 12.25-13.67
("Instagram's gonna [notification] you").
How (AE/CapCut): set the sentence with a gap the width of the object;
the object is a separate layer placed in the gap and animated in on the
spoken word.
How (repo pipeline): `kinetic-typography` inline tokens: allow a token of
type `image` in a text line with its own width/baseline; reveal at the
word's timestamp.

### 4. Hand-drawn annotations over clean UI
Where: 0.57-1.75 red "like it"/"Save it" with arrows; 26.5-27.25 yellow
"Forever" scribble with zigzag underline.
How (AE): draw strokes with the Pen, animate Trim Paths End 0->100% over
~8-12 frames per word (estimate), or Stroke effect "Write On". CapCut:
handwriting sticker/PNG sequence or mask-reveal.
How (repo pipeline): store annotations as SVG paths; animate
`stroke-dashoffset` along the path length.

### 5. Feed scroll whip as transition
Where: 1.97-2.67 (scroll ~17 frames + slide-out ~5 frames), 13.67
(2-frame vertical whip).
How: keyframe the feed column Y with a steep ease, heavy vertical motion
blur, then a lateral slide-out. In the pipeline: a `scroll(distance,
frames)` transition that renders the real feed content passing, not a
generic blur.

### 6. 3D notification cascade
Where: 13.73-15.0.
How (AE): duplicate the notification card 3-4 times, 3D layers with
rotation X ~25-35 deg and small Z rotation (estimate), staggered by ~2-3
frames rising from below frame, front card eases to 0 rotation. CapCut:
3D rotate keyframes per layer.
How (repo pipeline): `motion-graphics` card cascade (already a listed
pattern); CSS 3D transforms in the HTML renderer.

### 7. Light/dark world switching for argument structure
Where: problem in dark gradient worlds (2.67-4.5, 6.57-8.0), solution in
light-grey UI worlds (8.0 onward). "But, what if" lives on black.
How: two background presets (dark with orange/magenta corner glows; flat
#ECECEC) chosen per beat in the beat sheet.

### 8. Joke beat via long push + iris vignette
Where: 18.25-27.25: the longest, slowest move in the reel lands the punchline.
How: 5s push to fill frame, then an oval vignette mask closing ~30% and a
handwritten write-on. Pipeline: vignette as a feathered elliptical mask
with animated radius.

## Typography & colour

- UI text: iOS-like sans (look-alike: SF Pro / Inter), black and grey.
- Kinetic words: bold geometric sans (look-alike: Inter Bold / SF Pro
  Display Bold) in white on dark; "COLLECTION" in an extended heavy sans
  (look-alike: Archivo Black Expanded / Druk Wide); "IN YOUR" heavy sans
  with a pink-to-orange vertical gradient, so large it overflows the frame
  (cap height ~1/3 of frame height, estimate).
- Annotations: red marker script ("like it", "Save it"), yellow marker
  script ("Forever").
- Colours (sampled with PIL; estimates): UI background #ECECEC; text
  black #181818; IG gradient words pink #F16192 / magenta #EF50AC /
  orange #F58561; notification gradient #E44F6E / #C641A5 / #F36C4E;
  "But" world glow purple #9018A2; reminder button blue #1C6BC4; post sky
  blue #179FFB; red annotation ~#CA414B; "Forever" yellow ~#C3B628; joke
  photo warm amber #C38532.
- Grade: clean, neutral UI; the only "graded" images are the posts
  themselves (golden-hour warm photo for the joke). Dark scenes are
  near-black #000000-#252022 with coloured corner glows.

## Pacing numbers worth stealing

- 5 detected shots in 38.87s (7.8s average) - but ~14 designed beats in the
  first 27.3s, i.e. ~2s per beat (estimate).
- Hook gesture loop: 4 verbs in ~2.6s (0.07-2.67).
- Whips: vertical scroll whip ~17 frames of blur + 5-frame slide-out
  (0.73s total); short vertical whip 2 frames; text blur-out 1-2 frames.
- Slide-in ease-out for a hero word: ~12 frames to rest, then a slow ~6%
  scale drift for ~12 frames before cutting.
- 3D notification front card settles in ~8 frames.
- Text after an icon lands: ~6 frames to full sharpness, ~2 frames
  stagger between words.
- Joke push: ~5s, the longest move in the piece.
- End card: ~7.25s hold + ~0.6s fade (long; it doubles as a loop gap).

## Audio / sound design

- VO-led; the VO runs 0.07-27.2s.
- 58 onsets packed into 0.07-18.33s (~3.2 onsets/s), consistent with a
  rhythmic bed plus UI click/whoosh hits. The ~138.5 BPM estimate is rough;
  onsets at 0.07/0.17/0.27 and 1.27/1.33/1.47 look like click or tick
  sounds on the annotation draws (estimate - not verified by listening).
- Per-second RMS: about -12 to -17 dB from 0-18s, then -25 dB at 19s and
  -31 to -39 dB through 20-25s, a bump to -23 dB at 26s ("Forever?"), then
  -32 to -40 dB tail and -49 dB at 37s. Reads as the music dropping out
  for the "that photo of her?" joke, leaving VO and room tone (estimate;
  confirm by ear).
- No detectable onsets on the end card: silent or near-silent outro.

## Step-by-step recreation plan

1. Write a 50-60 word "what if [app] had [feature]" script: gesture loop
   hook, pain line, "But what if", 3-step demo, "notify you when...", a
   3-item list ending on a joke item, one-word punchline.
2. Rebuild the app UI at 1:1 (post card, icons, popup, notification) in
   Figma/HTML; invent one new icon (bookmark + clock badge) and one new
   metadata line.
3. Lay everything out in a single large world: light-grey UI zone, dark
   gradient "problem" zones.
4. Record VO; cut words to timestamps (`captions` word timings).
5. Animate the hook: post card zoom-out, red annotation write-ons per
   verb, scroll whip (~17f blur) and slide-out (~5f).
6. Problem beat on dark: small word builds, thumbnail as a word, cursor
   drag-select; hard cut on motion into giant gradient "IN YOUR", lateral
   pan through a thumbnail wall to "COLLECTION" (ease-out 12f).
7. "But, what if" on black dot grid with corner glows.
8. Demo: click ripple -> spring popup -> toggle -> Apply ripple -> popup
   sucks into icon -> 3D icon lands -> "And done..!".
9. Inline notification-as-word sentence, vertical whip, 3D notification
   cascade.
10. Feed scroll with bracket captions for each list item; slow 5s push on
    the joke post; iris vignette + handwritten punchline write-on.
11. Drop the music under the joke; end card "MADE BY A HUMAN" + handle +
    disclaimer for ~7s, fade out.
12. QA: motion blur on every fast move, all UI text legible at phone size.

## Which skills in this repo apply

- `motion-graphics` - UI rebuild, ripple/spring/toggle components, 3D
  notification card cascade.
- `kinetic-typography` - inline image tokens in sentences, gradient hero
  words, slide-in ease-out timing.
- `captions` - word timestamps; bracket-style caption boxes.
- `edit-planning` - beat sheet with light/dark world per beat.
- `audio-sync` - UI clicks on onsets; music drop for the joke beat.
- `deterministic-render` - HTML/Remotion UI scene with a camera track
  and sub-frame motion blur.
- `colour-theory` - Instagram gradient as the only accent on neutral grey.
- `qa-and-delivery` - legibility of small UI text at phone size.

## Frame-stepped measurements (2026-12-01, 30fps extraction, 1167 frames)

UI-concept reel: the "footage" is Figma-style mockups. Text moments from
the 24-point survey (frame = first seen; survey step 48f):
- f48 IG post mockup with circled "Save" annotation (red hand-drawn
  circle + arrow)
- f96 "And just like that ..." small white sans, centered, dark card
- f144 giant blurred "YOU" gradient display type bleeding off frame
- f192 "COLLECTION" black ultra-bold sans on white
- f240-336 "Instagram had Save Reminders?" + Reminder settings card mockup
- f384 "Instagram's gonna" + pink pill sticker
- f432-528 double IG logo mockups, "his Button" green headline
- f576 AE screen recording (curves panel) - real tooling shown
- f624-720 film-still section with small white caption "what photo of
  her?" bottom-center, static
- f864-912 "imher_" profile mockup with yellow "Forever" script
- f960-1104 end card: "MADE BY A HUMAN" white small-caps on black +
  "An unofficial concept for Instagram" microcopy, held ~7s (long hold
  = the point of the joke)
Type never animates letter-by-letter; entries are simple fades or hard
cuts inside the UI mockups. The polish is in the mockup motion
(3D tilts, parallax), not the type.
