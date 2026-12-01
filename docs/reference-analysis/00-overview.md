# Reference Study: Overview

> **Now 24 studies.** Studies 01-05 (below) are the original edit-reference-kit
> v1.0 set. Studies 06-22 were added from the owner's Instagram "edit
> reference" saved collection - see "Studies 06-22" further down for their
> rows, viewing status and summary, `WHEN-TO-USE.md` for which style fits
> which video, and `README.md` in this folder for the reel-links table.

Five reels from the owner's edit-reference-kit (release v1.0) were deconstructed
as the ground truth for this toolkit's skills. Every claim in the per-reel
files comes from viewing labeled frame extractions assembled into contact
sheets, plus an audio onset analysis (`tools/audio_events.py`).

**Extraction rule (fixed 2026-11-19):** frames are extracted at each reel's
NATIVE fps, so no source frame is skipped or duplicated. An earlier pass
sampled everything at 30fps, which dropped motion detail from the two 60fps
reels and duplicated frames on the 24fps reel; the affected reels were
re-extracted and re-studied on 2026-11-19 with the counts below.

| Study | Creator | Reel | Format | Duration | Frames (native) | Sheets | Audio onsets | BPM (rough est.) |
|---|---|---|---|---|---|---|---|---|
| metros | @metros.creative | https://www.instagram.com/metros.creative/reel/DfFo9D0IZM0/ | 1080x1920 @ 30fps (native) | 10.97s | 329 | 6 | 11 | ~60.0 |
| barsol | @barsolmedia | https://www.instagram.com/barsolmedia/reel/Dd1Mf7xzsbm/ | 1080x1920 @ 30fps (native) | 26.77s | 803 | 14 | 41 | ~62.1 |
| edworld | @editingworld8755 | https://www.instagram.com/editingworld8755/reel/DZgzUHxSLBG/ | 1080x1920 @ 60fps (native) | 23.00s | 1380 | 23 | 63 | ~83.7 |
| yunsan | @yunsan_studio | https://www.instagram.com/yunsan_studio/reel/DfSwqnwTlCg/ | 1080x1920 @ 60fps (native) | 17.88s | 1073 | 18 | 52 | ~150.0 |
| adito | @madebyadito | https://www.instagram.com/madebyadito/reel/DejPNbqtu4_/ | 1920x1080 @ 24fps (native) | 27.46s | 659 | 11 | 37 | ~46.5 |

Frame counts are the extracted PNG counts from `tools/extract_reference.sh`
and matched each file's `ffprobe` nb_frames exactly when measured 2026-11-19.

**Provenance (honest):** the counts, sheet views and measured observations in
this directory are Instinct-reported. The source reels, extracted frames and
contact sheets are NOT in this repo (licensing posture, see `docs/LICENSING.md`),
so these numbers cannot be independently reproduced from the public repo
alone - they record what was measured during the 2026-11-19 build session.
Onset counts and BPM come from `tools/audio_events.py` run on each reel's
audio at its native fps; BPM is a rough onset-density estimate, not a
beat-tracked value.

## Viewing status (honest, per reel; Instinct-reported)

- **metros** - all 6 sheets viewed (30fps study; unchanged, native = 30fps).
- **barsol** - all 14 sheets viewed (30fps study; unchanged, native = 30fps).
- **adito** - all 11 sheets re-viewed at native 24fps on 2026-11-19. Numbers
  in the study marked "measured" come from this pass.
- **yunsan** - re-extracted at native 60fps; all 18 sheets re-viewed at
  native cadence on 2026-11-19. Numbers in the study marked "measured"
  come from this pass.
- **edworld** - re-extracted at native 60fps; all 23 sheets re-viewed at
  native cadence on 2026-11-19. Scene inventory confirmed against the
  native-cadence sheets.

## Why these five

They cover five distinct craft families this toolkit must teach:

1. **metros** - pure kinetic typography (no footage dependence)
2. **barsol** - talking-head podcast captions + graphic overlays
3. **edworld** - before/after showcase (raw vs graded/edited comparison)
4. **yunsan** - branded showreel wrapper (frame-within-frame packaging)
5. **adito** - 3D motion-graphics product ad (landscape, UI animation)

## Cross-reel patterns (what the best reels share)

- **Word-by-word text.** Captions and titles land one word (or one phrase
  chunk) at a time, timed to speech or to music. Four of five reels do this.
- **One accent colour, repeated.** barsol: red. edworld: orange/green.
  yunsan: pink. adito: purple. metros: white + warm flame tones. Each reel
  picks one accent and spends it only on emphasis words and key graphics.
- **Flash transitions on cuts.** White/colour flashes and light sweeps happen
  at scene changes, never mid-shot and never on text entrances.
- **A held end card.** Every reel ends with a branded card (logo, socials,
  or "REACH US"). Measured holds are in the per-reel studies.
- **Masked subject pop-outs.** edworld and barsol both cut the subject out of
  the frame and layer it over graphics - the single most recurring
  "premium" move in talking-head work.
- **Progress/timeline graphics.** yunsan runs a fake editor-timeline progress
  bar at the bottom of the frame; it reads as craftsmanship proof.

## Studies 06-22 (Instagram "edit reference" collection)

Same rules as 01-05: words and numbers only, attribution = creator handle +
reel URL (full links table in `README.md` of this folder). Formats are the
files **as downloaded** - several are 4:3 or 16:9 re-encodes of what were
probably 1080x1920 uploads, so pixel sizes in those studies are relative.
"Shots" is the honest count from contact sheets / native-fps strips /
crop-to-panel detection, with the raw `scene detect` (threshold 0.3) figure
in brackets where it differs - the detector undercounts designed plates,
dark footage, soft wipes and flash frames, and double-fires on multi-frame
transitions (see `skills/reference-deconstruction`).

| # | Creator | Format (W x H @ fps) | Duration | Frames | Shots (sheet count) [detector] | Audio onsets | Core technique |
|---|---|---|---|---|---|---|---|
| 06 | @faisalintech | 960x720 @ 25 | 62.24s | 1556 | 18 [21 raw, 17 cuts after merging doubles] | 93 | Talking head + 3D UI inserts, single acid-lime accent, 1+1-frame blur/defocus cuts, ribbon wipes |
| 07 | @johnbucog | 960x720 @ 24 | 32.50s | 780 | ~19 [14 shots / 13 cuts at 0.3] | 39 | Spatial kinetic captions tracked onto cinematic B-roll; white connective / red payload words; 2-frame stop-motion swap |
| 08 | @johnbucog | 960x720 @ 24 | 35.08s | 842 | ~23 [10 shots / 9 cuts at 0.3; 28 hits at 0.12] | 48 | Pixel-mosaic glitch reveals, pixel-grid transition, red + teal payload captions |
| 09 | @motionmixstudio | 720x1280 @ 30 | 30.87s | 926 | 8 takes [4 hits, 2 of them strobe frames] | 23 | Neon-glow three-role captions, clone composites, 1-frame silhouette strobes, light-leak cuts |
| 10 | @ara.editorr | 720x1280 @ 30 | 23.77s | 713 | ~12 inside the card [2 full-frame; 15 crop-to-card hits] | 29 | "Source vs Signature" dual-card portfolio wrapper; silhouette flash 2f red + 1-3f white; path-typed captions |
| 11 | @varculin | 720x1280 @ 30 | 91.70s | 2751 | ~23-24 sections [16] | 191 | Hinglish AE tutorial: talking head + rounded screen cards, diamond mosaic wipe, pixelate-to-PiP, neon step titles |
| 12 | @barsolmedia | 720x1280 @ 24 | 42.08s | 1010 | ~25 sections [28 hits incl. transition frames] | 61 | Negative flashes (2f), 6-frame negative->bloom->radial, text behind roto'd host, editorial poster plates, letterbox collapse + ink matte |
| 13 | @barsolmedia | 720x1280 @ 30 | 32.33s | 970 | ~19 sections [28 hits incl. transition frames] | 58 | Every cut is a 2-10 frame transition "event" (whip, bloom, flicker, silhouette-invert), roto text, style drop for CTA |
| 14 | @thetwofaced_ | 720x1280 @ 30 | 38.77s | 1163 | ~13 sections [9] | 70 RMS peaks | "Levels" craft ladder -> "it was all AI" reveal; letterbox band with subject breaking out; match cuts; page-edge wipe |
| 15 | @zache.fs | 960x720 @ 30 | 51.73s | 1552 | ~15 [20 detected shots incl. flash frames] | 48 (ffmpeg astats pass) | Comic collage around cut-out presenter, fisheye bubble, 1-2 frame invert/flash, flame wipe, virtual camera on screen recordings |
| 16 | @zache.fs | 720x1280 @ 29.97 | 44.78s | 1342 | 26 [41 raw; 25 cuts after merging light-leak doubles] | 67 | Serif + heavy-caps captions, map canvas with cards on a red string, folder-UI explosion, light-leak kit 2-4f |
| 17 | @imzache | 720x1280 @ 30 | 37.43s | 1123 | ~26 [22] | 48 | Literal per-word B-roll (5-30f inserts), glow question-block captions, 3D text wall, spin whip + white flash |
| 18 | @imzache | 960x720 @ 24 | 77.75s | 1866 | ~50 plates [32 after merging 47 raw] | 109 | Mixed-media origin story: one look per story beat, 1-4 frame micro transitions, two-tier captions, B&W low-point act |
| 19 | @mosycreate | 960x720 @ 30 | 38.87s | 1166 | ~14 beats [5 detected shots] | 58 | One continuous virtual camera through a UI world, scroll whips, spring UI popups, light/dark argument worlds |
| 20 | @mosycreate | 1280x720 @ 30 | 29.00s | 870 | ~38 [21 hits] (19 in a 4.27s montage) | 48 | Accelerating button montage 15 -> 4 frames under near-silence, window-to-caret morph, style flicker |
| 21 | @tahrima_motion | 720x1280 @ 29.97 | 45.48s | 1363 | ~13-15 inside the After panel [full-frame cuts.txt empty] | 80 | Before/After portfolio wrapper, mixed-scale glow captions, 1-frame background colour flip, chapter cards |
| 22 | @barsolmedia | 720x1280 @ 30 | 28.97s | 869 | ~17 [9 + 6 scdet + 2 by eye] | 33 | Silhouette matte flashes (2+3f, 2+1f), text on spirals/rings, B&W grade on the punch word, letterbox squeeze |
| 23 | Nikhil | 1440x2560 @ 60 (studied at 30) | 6.8s | 204 | 6 plates [survey] | 11 transient hits | Cinematic stage ad: masked subject, gradient display heroes (white->blue), thermal 1-frame flash, SFX hits on hero landings |
| 24 | Rohit Raj | 1080x1920 @ 30 | 32.7s | 982 | ~10 sections [survey] | 33 transient hits + 7 whoosh segments | POV portfolio wrapper: Final vs Raw panels on lime, yellow highlighter keyword captions, SFX density rises into outro |

Note: 10 and 22 share the same Barsol "proof, not logo" voice-over - 22 is
Barsol's own ad, 10 is ara.editorr's re-edit of it shown inside a portfolio
wrapper. Read them together to see how one script is packaged two ways.

### Viewing status, 06-22 (honest, per reel)

All 17 were studied from contact sheets at 4fps plus native-fps strips at
the moments listed in each study's "Sampling" line; timings outside those
strips are at 0.25s resolution and marked estimate in the studies.

- **06** - 11/11 sheets viewed; 8 native strips.
- **07** - 6/6 sheets viewed; cuts cross-checked at threshold 0.12; 6 native strips.
- **08** - 6/6 sheets viewed; cuts cross-checked at 0.12; 6 native strips.
- **09** - 6/6 sheets viewed; 12 native strips. This study was **rewritten
  2026-11-29** because an earlier version was written without the frames
  being viewed; the current text is from the actual viewing.
- **10** - 4/4 sheets viewed; inner-card cuts via `scdet` cropped to the card; 8 native strips.
- **11** - 16/16 sheets viewed; 6 native strips.
- **12** - 7/7 sheets viewed; 8 native strips.
- **13** - 6/6 sheets viewed; 14 native strips + one 10fps strip.
- **14** - 7/7 sheets viewed; 17 native strips; prior notes from another pass corrected against frames.
- **15** - 9/9 sheets viewed; 8 native strips; onsets from an ffmpeg astats pass (numpy missing at the time).
- **16** - 8/8 sheets viewed; 8 native strips.
- **17** - 7/7 sheets viewed; 8 native strips.
- **18** - 13/13 sheets viewed; 8 native strips.
- **19** - 7/7 sheets viewed; 6 native strips.
- **20** - 5 sheets: sheets 1 and 4 re-viewed for the write-up, earlier
  notes cover all five; 11+ native strips with burned-in timestamps.
- **21** - 8/8 sheets viewed; native strips cropped to the panel.
- **22** - 5/5 sheets viewed; 15 native strips.

None of the 06-22 audio was listened to; SFX placement in those studies is
inferred from onset timing and labelled as such. BPM figures on voice-led
reels are onset-density artefacts, not tempos.

### What 06-22 add to the cross-reel patterns

- **Flash family, measured.** Negative / silhouette / white / invert flashes
  are 1-3 frames per element and chain into 2-10 frame sequences
  (12, 13, 15, 18, 22, 09, 10). At 24fps the barsol negative flash is 2
  frames (83ms). Nothing in the "micro transition" style exceeds 4 frames at
  24fps (18). Encoded in `skills/transitions-and-wrappers`.
- **Change the device every sentence (pitch reels) vs keep one layout
  (tutorials).** Barsol pitch reels average ~1.5s per section with a new
  visual device each line (12, 13, 22); tutorials hold one layout and change
  content (11, 15, 21).
- **Role-coloured spatial captions.** White = connective, accent = payload,
  sometimes a script/serif third style - placed in the scene, on arcs and
  rings, often behind a roto'd subject (07, 08, 09, 10, 16, 17, 22).
- **One accent, still.** Lime (06), red (07, 12, 13, 22), yellow (15, 16,
  17, 18), one saturated accent per scene (20). The rule from 01-05 holds.
- **Portfolio wrappers.** Source vs Signature (10) and Before/After (21)
  extend the yunsan wrapper (04): the wrapper is static, the edit plays
  inside, the name + DM line live on the wrapper.
- **Audio as structure.** Near-silence under the accelerating montage (20)
  and the music dropping out for the joke (19) are deliberate, measured in
  RMS.

## Licensing note

Reference footage and audio were analysed only. No reference frame, frame
crop, or audio is committed to this repository. Analysis files contain words
and numbers only; attribution is creator handle + reel URL, as above.
See `docs/LICENSING.md`.

## Cross-reel caption vocabulary (measured 2026-12-01, all at 30fps extraction)

Consolidated from the per-study frame measurements. Per-video rule still
applies: these are measured examples from each reel, not defaults.

| Reel family | Hero type | Entry animation | Satellites | Exit / swap | Accent |
|---|---|---|---|---|---|
| barsol 02 (podcast) | red ultra-condensed (Anton-class), 63-86% frame width | letter-by-letter build, ~1-2f/letter | cream script above-left / below-right, ALSO letter-by-letter ~1f/letter | hard swap; white-flash chain (9-10f) only at scene breaks | #AF2231 / #B32433 |
| barsol 13 (recap) | same + white serif italic words mixed in | same build; 4 type styles in one composition | tiny cream scripts at 3-4 positions | flash chain: 1f black, 2-4f white rounded-rect bloom, 2-4f white-silhouette hold, cut | red + cream |
| barsol 22 (proof) | same; giant numeral displays on solid red cards | scattered multi-position words per beat | white/red scripts hunt gaps around subject | same family chain | red + cream |
| metros 01 | red display, full width, behind subject | static per shot; motion from cut rate | white script arcs, serif italics per shot | 1-frame 3-shot alternation in fast stretches (f61-72) | red on white/red |
| varculin 11 | white bold sans lowercase, lower-center (~78% h) | static holds, hard swaps | step cards: script + outlined numeral + glow sans | diagonal glass-block wipe, mint-green glow edges, 6-7f (f360-366) | #7AE926 |
| edworld 03 | bold white sans keyword cards, one word per shot | static hold 12+f; completes by hard word swap | hand-drawn underlines on script lines | Raw/Edit wrapper constant | yellow wrapper |
| mosycreate 19 | black ultra-bold on white ("COLLECTION") | fades / hard cuts inside UI mockups | pill stickers, microcopy | long static end card (~7s "MADE BY A HUMAN") | black/white + pink |
| tahrima 21 | white bold sans 1-2 words, lower third | static holds, hard swaps | neon pill stickers, outlined "?" motif | red single-frame wash flash (f560) | purple wrapper |
| johnbucog 07/08 | giant words slide up | slide-up entries | pixel-glitch moments (08) | cut on beat | #A40005 / #B10003 |
| zache.fs 15/16 | type-on 1 letter/frame | type-on | map/canvas graphics (16) | cut | #FAFA0C |
| imzache 17/18 | glow captions | glow pulse entries | three-hooks structure (17) | cut | #FAEC0B / #F5CE0E |
| motionmix 09 | script write-on | write-on stroke | neon clone graphics | cut | #61EA51 |
| faisalintech 06 | lime accents on 3D UI | 3D UI motion | - | cut | #A0FF58 |
| nikhil 23 | gradient display (white->blue), left-aligned | word-by-word, hero lands last with SFX hit | graphic pills/X/halftone, ghosted mega-text | 1f thermal flash; plate change ~1s | blue/cyan |
| rohit-raj 24 | dark sans + yellow highlighter boxes | static wrapper; highlights pop in Final panel | chat bubbles, censor gags | cut; SFX density peaks at outro | lime + yellow |

Shared grammar across families: (1) one hero style per reel, never mixed
with a second hero; (2) entries are either letter-level builds
(1-2f/letter) or fully static holds - nothing in between; (3) flash
chains belong to scene breaks only, in-chunk swaps are hard cuts;
(4) satellites are smaller type that orbits the hero at 2-4 positions;
(5) every reel keeps ONE persistent wrapper/brand element (footer, card,
mascot) across all beats.
