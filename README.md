# beast-reverse-video-editor

A unified **video reverse-engineering + deterministic recreation** toolkit (42 skills + Python/FFmpeg tools) combining:
- **`zyqorbusiness-lab/beast-video-editor`** (deterministic code-driven video editing, 11 craft skills, motion tracking, QA sheets, audio-onset sync)
- **`JuneYaooo/rea-video`** (`rea_video/` forensics engine, `VIDEO.md` layered breakdown, shot classification: live/AI/3D/code, HTML/PDF reports)
- **`kelano86/reverse-video` & `0xpratzyy/dissect`** (Zero-API-Key local teardown scripts & blueprints for Reels/Shorts/YouTube)
- **`nexu-io/openmotion`** (editable HTML/GSAP motion-graphics & reverse-engineering docs/skills)
- **`edenfunf/reelmimic`** (2D animation & style-cloning skills: `video-clone`, `anime-cel`, `crayon-storybook`, `painted-animation`, `paper-cutout`, `pixel-art`, `whiteboard`, `motion-doctrine`)
- **`eynalliomer/vidbucks`** (Reference -> Remotion/HyperFrames + Local TTS + Side-by-Side QA skills)
- **Lightweight Reverse-Engineering Tools** (`scene_detect.py`, `palette_extract.py`, `reverse_spec.py`, `rea_bridge.py`) for CPU-friendly shot/flash detection, hex palettes, and beat-sheet generation on Linux/Android.

Built from real study, not theory: 22 reels were deconstructed from
native-fps frame extractions (no skipped or duplicated frames) and every
skill cites its evidence - studies 01-05 from the owner's edit-reference-kit
v1.0, studies 06-22 from the owner's Instagram "edit reference" saved
collection. Per-reel extraction counts and viewing status:
`docs/reference-analysis/00-overview.md`. Which style fits which video:
`docs/reference-analysis/WHEN-TO-USE.md`. Instagram links for every
studied reel (creator handle + reel URL table):
`docs/reference-analysis/README.md`.

## What's inside

- `skills/` - twelve craft skills (deconstruction, colour, kinetic type,
  captions, motion graphics, transitions & wrappers, audio sync, sound
  design, planning, asset sourcing, deterministic render, QA). Each has
  triggers, measured numbers, and rules. Index: `SKILLS.md`.
- `tools/` - runnable scripts: preflight checks, labeled frame extraction,
  audio onset detection, motion measurement (template tracking + easing
  fit), QA contact sheets, side-by-side [ref|render] QA with numeric drift,
  export encoding.
- `examples/kinetic-demo/` - a code-only kinetic typography demo that
  renders to a real MP4. Clone -> `npm install` -> render.
- `examples/promo-demo/` - an original end-to-end promo: colour system,
  word-by-word type, motion graphics, and a synthesized audio bed synced
  within +/-1 frame. Renders to a real MP4 with sound.
- `examples/reference-study/` - the frame-level studies that ground the
  skills (words and numbers only - no reference footage).
- `docs/reference-analysis/` - all 22 reel studies, `00-overview.md`
  (01-05 and 06-22 tables), `WHEN-TO-USE.md` (style -> video-type guide)
  and `README.md` (Instagram reel links table).
- `docs/` - WORKFLOW (the end-to-end process), LICENSING (analysis vs
  redistribution), TESTING (what is verified and what is not).

## Quick start

```bash
# Requirements: ffmpeg, python3 (+ python3 -m pip install -r requirements.txt), node 18+
tools/preflight.sh                    # verify your environment (+ asset ledger)

# Study & auto-reverse-engineer a reference in one command:
tools/reverse_engineer.sh reel.mp4 /tmp/study/reel
# Or run individual reverse-engineering steps:
tools/extract_reference.sh reel.mp4 /tmp/study/reel
tools/audio_events.py /tmp/study/reel          # onsets on the extraction timeline
tools/scene_detect.py /tmp/study/reel          # shots, hard cuts, flash cuts -> scenes.json
tools/palette_extract.py /tmp/study/reel       # dominant hex palette & theme -> palette_report.json
tools/reverse_spec.py /tmp/study/reel          # unified reverse_spec.json + beat_sheet.md
# ... view every contact sheet in /tmp/study/reel/contact_sheets/ ...

# Encode frames + mixed audio into the delivery MP4:
tools/encode.sh recreate_workspace delivery.mp4 30 recreate_workspace/assets/mixed_audio.wav
# 4K delivery masters (frames must already be native 3840x2160 / 2160x3840):
PRESET=4k-prores tools/encode.sh recreate_workspace master.mov 30 recreate_workspace/assets/mixed_audio.wav
PRESET=4k-h265   tools/encode.sh recreate_workspace delivery_4k.mp4 30 recreate_workspace/assets/mixed_audio.wav

# After rendering your recreation, build side-by-side QA sheets:
tools/qa_sheets.sh path/to/recreation.mp4 /tmp/study/reel

# Pair reference and render frames directly (determinism proof on re-renders):
tools/side_by_side.sh /tmp/study/reel/ref_frames recreate_workspace/render_frames /tmp/qa

# Build the demo
cd examples/kinetic-demo && npm install && npm run render
```

## Quality bar

The owner's standing rule for every edit built with this toolkit:

- **Fully human-made look.** Every edit must look like a skilled human
  editor made it - nobody should be able to tell it's AI. No template
  feel, no one preset repeated across the reel.
- **Style comes from the owner's Instagram reference, strictly.** Edit
  style, captions, colours, transitions and SFX choices follow the
  reference reel(s) picked for the edit - the frame-level studies in
  `docs/reference-analysis/` and the reel links table in
  `docs/reference-analysis/README.md` - never an invented or default
  style. If no reference is fixed for the edit, ask the owner which one
  before styling anything.
- **No default caption colours.** Captions are never purple (or any
  invented colour) by default: the caption accent is the reference's
  measured accent, on a white/neutral base unless the reference shows
  otherwise. See `skills/captions/SKILL.md`.
- **Native 4K, never upscaled.** Render natively at 3840x2160 (16:9) or
  2160x3840 (9:16). Plates, mattes, overlays and type are built at that
  resolution; a 1080p asset scaled up to 4K is a fail.
- **4K masters via `tools/encode.sh`:** `PRESET=4k-h264` (libx264 High 10,
  CRF 14, aac 320k), `PRESET=4k-h265` (libx265 Main 10, CRF 14, hvc1,
  aac 320k) or `PRESET=4k-prores` (ProRes 422 HQ, 24-bit PCM, `.mov`
  master). The 4k-* presets refuse sub-4K frames (`ALLOW_SUB4K=1` is for
  drafts only, never delivery).
- **Organic timing.** Hold lengths, transition lengths and caption cadence
  vary with the content (see the measured ranges in
  `skills/transitions-and-wrappers` and each skill's "Evidence from
  studies 06-22"); no metronome cutting.
- **Real motion blur** (2x-fps render + `BLEND=1`, or velocity-derived
  directional blur), never a uniform gaussian.
- **Grain/texture** carried through graphics and flash frames so nothing
  reads as clean digital output.
- **Varied shot lengths** - fast runs followed by deliberate long holds,
  as the studies measure.
- **Side-by-side QA vs the reference** (`tools/side_by_side.sh`,
  `tools/qa_sheets.sh`) before anything ships - see
  `skills/qa-and-delivery`.

## Sourcing (owner's workflow)

References first: 5-10 Pinterest references before any edit/motion work.
Assets Pinterest-first, SFX from Pinterest / SFX sites / the owner's saved
lists and resource doc, music picked to fit the mood and cut rhythm,
always the highest-quality file, and a sources list per project. Full
rules: "Owner's sourcing workflow" in `skills/asset-sourcing/SKILL.md`.

## The loop

Deconstruct (reference-deconstruction) -> plan (edit-planning) -> source
(asset-sourcing) -> build (kinetic-typography / captions / motion-graphics,
colour-theory, audio-sync) -> render (deterministic-render) -> verify
(qa-and-delivery). Full detail in `docs/WORKFLOW.md`.

## Licence posture

This repo teaches technique. Reference videos are analysed, never
redistributed. Shippable assets require a licence ledger row. See
`docs/LICENSING.md`.
