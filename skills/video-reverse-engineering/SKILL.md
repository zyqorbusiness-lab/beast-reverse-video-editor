---
name: video-reverse-engineering
description: Automatically reverse-engineer any reference video into shot boundaries, flash cuts, colour palettes, audio-onset sync metrics, and a structured beat sheet (reverse_spec.json + beat_sheet.md) using free CPU-friendly open-source tools.
---

# Video Reverse Engineering

Combine automated shot/cut detection (PySceneDetect + FFmpeg + frame-diff fallback), palette extraction, and audio-onset alignment to turn any reference video into a deterministic build spec before writing a single line of render code.

## One-Command Pipeline

```bash
tools/reverse_engineer.sh <reference.mp4> [workspace_dir] [fps]
```

This runs:
1. `tools/extract_reference.sh` — native-fps frame extraction, burned-in frame/time labels, contact sheets, and `ref_audio.wav`.
2. `tools/audio_events.py` — audio transient/onset detection + rough BPM estimate.
3. `tools/scene_detect.py` — shot boundary & flash-cut detection (`scenedetect` / `ffmpeg` / `frames` backends) -> `scenes.json`.
4. `tools/palette_extract.py` — per-shot & global hex palette, luma, and theme classification -> `palette_report.json`.
5. `tools/reverse_spec.py` — aligns cuts to audio onsets (`+/-2f`), classifies pacing/arc, and writes `reverse_spec.json` + `beat_sheet.md`.

## Output Artifacts

- `scenes.json`: shot list (`start_frame`, `end_frame`, `duration_frames`, `cut_type`: `hard_cut` | `flash` | `start`), plus `cuts_per_minute` and shot duration stats.
- `palette_report.json`: global dominant hex palette, `theme` (`dark` | `balanced` | `light`), and per-shot `dominant_hex` / `mean_luma`.
- `reverse_spec.json`: unified machine-readable edit spec linking shots, audio onset deltas, colour palette, and recommended `beast-video-editor` arc/skills.
- `beat_sheet.md`: human-readable storyboard table ready for `edit-planning`.

## Rules

- Automated cut detection never replaces viewing contact sheets (`contact_sheets/sheet_*.png`); use `beat_sheet.md` to guide inspection, not skip it.
- Use `tools/motion_measure.py` on specific moving elements after identifying their shot range in `beat_sheet.md`.
- Never redistribute reference frames or reference audio (`docs/LICENSING.md`).
