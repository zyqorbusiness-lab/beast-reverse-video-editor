# beast-reverse-video-editor

A unified **video reverse-engineering + deterministic recreation** toolkit (40 skills + Python/FFmpeg tools) combining:
- **`zyqorbusiness-lab/beast-video-editor`** (deterministic code-driven video editing, 10 craft skills, motion tracking, QA sheets, audio-onset sync)
- **`JuneYaooo/rea-video`** (`rea_video/` forensics engine, `VIDEO.md` layered breakdown, shot classification: live/AI/3D/code, HTML/PDF reports)
- **`kelano86/reverse-video` & `0xpratzyy/dissect`** (Zero-API-Key local teardown scripts & blueprints for Reels/Shorts/YouTube)
- **`nexu-io/openmotion`** (editable HTML/GSAP motion-graphics & reverse-engineering docs/skills)
- **`edenfunf/reelmimic`** (2D animation & style-cloning skills: `video-clone`, `anime-cel`, `crayon-storybook`, `painted-animation`, `paper-cutout`, `pixel-art`, `whiteboard`, `motion-doctrine`)
- **`eynalliomer/vidbucks`** (Reference -> Remotion/HyperFrames + Local TTS + Side-by-Side QA skills)
- **Lightweight Reverse-Engineering Tools** (`scene_detect.py`, `palette_extract.py`, `reverse_spec.py`, `rea_bridge.py`) for CPU-friendly shot/flash detection, hex palettes, and beat-sheet generation on Linux/Android.

Built from real study, not theory: five top reels were deconstructed from
native-fps frame extractions (no skipped or duplicated frames) and every
skill cites its evidence. Per-reel extraction counts and viewing status:
`docs/reference-analysis/00-overview.md`.

## What's inside

- `skills/` - ten craft skills (deconstruction, colour, kinetic type,
  captions, motion graphics, audio sync, planning, asset sourcing,
  deterministic render, QA). Each has triggers, measured numbers, and
  rules. Index: `SKILLS.md`.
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

# After rendering your recreation, build side-by-side QA sheets:
tools/qa_sheets.sh path/to/recreation.mp4 /tmp/study/reel

# Pair reference and render frames directly (determinism proof on re-renders):
tools/side_by_side.sh /tmp/study/reel/ref_frames recreate_workspace/render_frames /tmp/qa

# Build the demo
cd examples/kinetic-demo && npm install && npm run render
```

## The loop

Deconstruct (reference-deconstruction) -> plan (edit-planning) -> source
(asset-sourcing) -> build (kinetic-typography / captions / motion-graphics,
colour-theory, audio-sync) -> render (deterministic-render) -> verify
(qa-and-delivery). Full detail in `docs/WORKFLOW.md`.

## Licence posture

This repo teaches technique. Reference videos are analysed, never
redistributed. Shippable assets require a licence ledger row. See
`docs/LICENSING.md`.
