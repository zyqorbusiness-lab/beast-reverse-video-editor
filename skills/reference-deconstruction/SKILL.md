---
name: reference-deconstruction
description: Break any reference video into frame-accurate, measurable facts (cuts, holds, type timing, transitions, audio sync) before recreating its techniques. Use at the start of every edit that has a reference.
---

# Reference deconstruction

Never recreate from vibes. Measure first, then build.

## Pipeline

1. **Probe**: `ffprobe` the reference for resolution, fps, duration, codec.
2. **Extract labeled frames**: `tools/extract_reference.sh <video> <outdir>`
   extracts EVERY frame at the native fps by default (never skip a frame;
   pass an explicit fps only for a deliberate, labelled sample) and burns
   `F00001 | 00:00:00.033` onto every frame so every observation is
   citable by frame number.
3. **Contact sheets**: the same script tiles the labeled frames into 10x6
   sheets in `<outdir>/contact_sheets/`. View every sheet. Skipping sheets
   is how mid-reel techniques get missed (barsol's colour-block punch is
   in one 2-second window). After a recreation render exists,
   `tools/qa_sheets.sh <rendered.mp4> <outdir>` builds the side-by-side
   [reference | recreation] QA sheets.
4. **Audio events**: `tools/audio_events.py <audio.wav>` produces onset
   times and a rough BPM estimate. Mark the estimate as rough.
5. **Measure motion**: `tools/motion_measure.py <frames> --template
   X,Y,W,H --template-frame N` tracks an element across frames and reports
   move segments (start/peak/settle frames, travel px) with a best-fit
   easing among standard families + RMSE. Cite it as "closest fit", never
   an exact bezier recovery. Known limit: if the element changes appearance
   mid-move (state flip, morph), tracking breaks - re-anchor the template
   after the change.
6. **Write the study**: techniques with frame numbers, numbers worth
   stealing, and which skill should encode each lesson. See
   `docs/reference-analysis/` for five worked examples.

## What to measure

- Cut points (frame numbers) and cut periods (frames between cuts)
- Text: words per phrase, frames per word, pop/settle durations
- Transitions: type, length in frames, position (cut vs mid-shot)
- Holds: end card length, logo holds, pause beats
- Colour: brand accent, system accent, where each is spent
- Audio sync: which visual events land on onsets

## Rules

- Analysis output is words and numbers only. Never commit reference frames
  or audio. Attribution = creator handle + reel URL.
- "Recreated the reference exactly" is a false claim. Say which techniques
  were reproduced and how they were verified.

## Evidence from studies 06-22

Measured in `docs/reference-analysis/06-22` (study number in brackets;
"estimate" where the study marks it so). Words and numbers only - no
reference media in this repo.

- **Scene detect at threshold 0.3 undercounts designed-plate edits and
  1-2 frame flashes.** Measured gaps between the 0.3 detector and the
  sheet count: 07 ~19 shots vs 14 detected; 08 ~23 vs 10 (28 hits at
  0.12); 18 ~50 plates vs 32 after merging; 19 ~14 beats vs 5 shots; 20
  ~38 vs 21 hits; 11 ~23-24 sections vs 16 (soft wipes evade 0.3); 14
  ~13 vs 9 (band-to-band and match cuts missed); 22 missed the 17.93 cut
  and the end-card dissolve.
- **It also over-counts.** Strobe frames register as shots (09: 4 hits, 2
  of them strobe frames); multi-frame transitions double-fire (06: 21 raw
  -> 17 cuts after merging; 16: 41 raw -> 25 cuts after merging light-leak
  doubles; 12/13: 28 hits include transition frames).
- **Wrappers hide inner cuts entirely.** Full-frame detection saw 2 cuts
  in 10 (15 crop-to-card hits, ~12 inner shots) and an empty cuts.txt in
  21 (~13-15 shots inside the After panel).
- **Rule: count shots from contact sheets or crop-to-panel detection.**
  Treat the 0.3 figure as a lower bound, re-run at ~0.12 on dark footage
  (07, 08), crop to the card/panel before detection when a wrapper is
  present (10, 21), merge doubles from multi-frame transitions, then
  confirm every cut and every 1-3 frame flash on native-fps strips. Report
  the sheet count with the detector figure in brackets, as
  `00-overview.md` does.
- **Downloaded formats lie.** Several 06-22 files are 4:3 or 16:9
  re-encodes of vertical uploads (00-overview), so pixel sizes are
  relative - measure sizes as % of frame height.
