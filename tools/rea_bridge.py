#!/usr/bin/env python3
"""rea_bridge.py - Bridge JuneYaooo/rea-video breakdown.json into beast-video-editor.

Reads <rea_out_dir>/breakdown.json (produced by `rea-video decompose`) and writes
<out_dir>/reverse_spec.json and <out_dir>/beat_sheet.md compatible with
beast-video-editor's edit-planning and deterministic-render skills.

Usage:
  rea_bridge.py <rea_out_dir_or_breakdown_json> [out_dir]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from reverse_spec import _classify_arc, render_beat_sheet_md

METHOD_TO_SKILL = {
    "code_render": "kinetic-typography, motion-graphics, deterministic-render",
    "code": "kinetic-typography, motion-graphics, deterministic-render",
    "ai_video": "asset-sourcing, motion-graphics",
    "live_action": "colour-theory, captions, audio-sync",
    "3d": "motion-graphics, deterministic-render",
    "2d_animation": "motion-graphics, deterministic-render",
    "screen_recording": "motion-graphics, captions",
}


def convert_breakdown(data: dict[str, Any]) -> dict[str, Any]:
    meta = data.get("video") or data.get("meta") or {}
    fps = float(meta.get("fps") or 30.0)
    duration = float(meta.get("duration") or 0.0)
    total_frames = int(meta.get("total_frames") or round(duration * fps))

    audio_meta = data.get("audio") or {}
    bpm = audio_meta.get("bpm") or audio_meta.get("music_bpm")
    onsets_sec = audio_meta.get("onsets") or audio_meta.get("beats") or []
    onset_frames = [max(1, int(round(float(t) * fps)) + 1) for t in onsets_sec]

    raw_shots = data.get("shots") or []
    beats: list[dict[str, Any]] = []
    aligned = 0

    for idx, shot in enumerate(raw_shots, start=1):
        start_s = float(shot.get("start", 0.0))
        end_s = float(shot.get("end", start_s))
        sf = max(1, int(round(start_s * fps)) + 1)
        ef = max(sf, int(round(end_s * fps)))
        dur_f = ef - sf + 1
        method = str(shot.get("label") or shot.get("category") or "unknown")
        cut_type = str(shot.get("transition") or ("start" if idx == 1 else "hard_cut"))

        nearest_onset = None
        delta = None
        if onset_frames:
            nearest_onset = min(onset_frames, key=lambda pf: abs(pf - sf))
            delta = sf - nearest_onset
            if idx > 1 and abs(delta) <= 2:
                aligned += 1

        beats.append(
            {
                "beat": idx,
                "start_frame": sf,
                "end_frame": ef,
                "duration_frames": dur_f,
                "start_sec": round(start_s, 3),
                "cut_type": cut_type,
                "production_method": method,
                "suggested_skills": METHOD_TO_SKILL.get(method, "edit-planning"),
                "overlay_text": shot.get("overlay_text") or "",
                "nearest_audio_onset_frame": nearest_onset,
                "audio_delta_frames": delta,
                "dominant_hex": shot.get("dominant_hex"),
                "mean_luma": shot.get("mean_luma"),
            }
        )

    durations = [b["duration_frames"] for b in beats] or [total_frames or 60]
    avg_shot = round(sum(durations) / len(durations), 1)
    total_cuts = max(0, len(beats) - 1)
    cuts_per_min = round((total_cuts / duration) * 60.0, 2) if duration > 0 else 0.0
    sync_pct = round((aligned / total_cuts) * 100.0, 1) if total_cuts > 0 and onset_frames else 0.0

    return {
        "source": "rea-video",
        "source_meta": {
            "width": meta.get("width"),
            "height": meta.get("height"),
            "fps": fps,
            "total_frames": total_frames,
            "duration_sec": round(duration, 3),
        },
        "pacing": {
            "avg_shot_frames": avg_shot,
            "min_shot_frames": min(durations),
            "max_shot_frames": max(durations),
            "cuts_per_minute": cuts_per_min,
        },
        "audio": {
            "bpm_estimate_rough": bpm,
            "onset_count": len(onset_frames),
            "cuts_synced_within_2f_pct": sync_pct,
        },
        "colour": {
            "theme": data.get("theme"),
            "avg_luma": data.get("avg_luma"),
            "global_palette": data.get("global_palette", []),
        },
        "edit_strategy": _classify_arc(avg_shot, fps, total_cuts),
        "beats": beats,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert rea-video breakdown.json into beast-video-editor reverse_spec.json + beat_sheet.md."
    )
    parser.add_argument("input", help="rea-video output directory or breakdown.json path")
    parser.add_argument("out_dir", nargs="?", help="Output directory (default: input dir)")
    args = parser.parse_args()

    src = Path(args.input)
    breakdown_path = src / "breakdown.json" if src.is_dir() else src
    if not breakdown_path.is_file():
        raise SystemExit(f"breakdown.json not found: {breakdown_path}")

    out_dir = Path(args.out_dir) if args.out_dir else breakdown_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    spec = convert_breakdown(json.loads(breakdown_path.read_text()))
    (out_dir / "reverse_spec.json").write_text(json.dumps(spec, indent=2) + "\n")
    (out_dir / "beat_sheet.md").write_text(render_beat_sheet_md(spec))
    print(f"rea_bridge: converted {len(spec['beats'])} shots -> {out_dir / 'reverse_spec.json'}")


if __name__ == "__main__":
    main()
