#!/usr/bin/env python3
"""reverse_spec.py - Combine deconstruction outputs into reverse_spec.json + beat_sheet.md.

Reads <workspace>/video_meta.json, scenes.json, audio_events.json, and
palette_report.json (whichever exist), aligns shot cuts to nearest audio onsets,
classifies pacing/arc, and writes:
  <out_dir>/reverse_spec.json
  <out_dir>/beat_sheet.md

Usage:
  reverse_spec.py <workspace_dir> [out_dir]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _load_json(path: Path) -> dict[str, Any]:
    if path.is_file():
        return json.loads(path.read_text())
    return {}


def _classify_arc(avg_shot_frames: float, fps: float, total_cuts: int) -> dict[str, str]:
    avg_sec = avg_shot_frames / fps if fps > 0 else 1.0
    if avg_sec <= 1.2 or total_cuts >= 12:
        return {
            "pacing_profile": "fast_kinetic",
            "recommended_arc": "kinetic",
            "recommended_skills": "kinetic-typography, audio-sync, motion-graphics",
        }
    if avg_sec <= 2.8:
        return {
            "pacing_profile": "punchy_ad",
            "recommended_arc": "ad",
            "recommended_skills": "edit-planning, captions, colour-theory, audio-sync",
        }
    return {
        "pacing_profile": "measured_showcase",
        "recommended_arc": "showcase",
        "recommended_skills": "edit-planning, motion-graphics, colour-theory",
    }


def build_reverse_spec(workspace: Path) -> dict[str, Any]:
    meta = _load_json(workspace / "video_meta.json")
    scenes = _load_json(workspace / "scenes.json")
    audio = _load_json(workspace / "audio_events.json")
    palette = _load_json(workspace / "palette_report.json")

    fps = float(scenes.get("fps") or audio.get("fps") or 30.0)
    peaks = audio.get("transient_peaks", [])
    peak_frames = [int(p["frame"]) for p in peaks]

    shots = scenes.get("shots", [])
    shot_palette_map = {s["shot_id"]: s for s in palette.get("shots", [])}

    aligned_cuts = 0
    beats: list[dict[str, Any]] = []
    for shot in shots:
        sf = int(shot["start_frame"])
        nearest_onset = None
        onset_delta = None
        if peak_frames:
            nearest = min(peak_frames, key=lambda pf: abs(pf - sf))
            delta = sf - nearest
            if abs(delta) <= 2:
                aligned_cuts += 1
            nearest_onset = nearest
            onset_delta = delta

        sp = shot_palette_map.get(shot["shot_id"], {})
        beats.append(
            {
                "beat": shot["shot_id"],
                "start_frame": sf,
                "end_frame": shot["end_frame"],
                "duration_frames": shot["duration_frames"],
                "start_sec": shot["start_sec"],
                "cut_type": shot["cut_type"],
                "nearest_audio_onset_frame": nearest_onset,
                "audio_delta_frames": onset_delta,
                "dominant_hex": sp.get("dominant_hex"),
                "mean_luma": sp.get("mean_luma"),
            }
        )

    total_cuts = max(0, len(shots) - 1)
    sync_rate = round((aligned_cuts / total_cuts) * 100.0, 1) if total_cuts > 0 and peak_frames else 0.0
    avg_shot = float(scenes.get("pacing", {}).get("avg_shot_frames", 60.0))
    arc_info = _classify_arc(avg_shot, fps, total_cuts)

    stream = (meta.get("streams") or [{}])[0]
    spec = {
        "source_meta": {
            "width": stream.get("width"),
            "height": stream.get("height"),
            "fps": fps,
            "total_frames": scenes.get("total_frames"),
            "duration_sec": scenes.get("duration_sec"),
        },
        "pacing": scenes.get("pacing", {}),
        "audio": {
            "bpm_estimate_rough": audio.get("bpm_estimate"),
            "onset_count": len(peaks),
            "cuts_synced_within_2f_pct": sync_rate,
        },
        "colour": {
            "theme": palette.get("theme"),
            "avg_luma": palette.get("avg_luma"),
            "global_palette": palette.get("global_palette", []),
        },
        "edit_strategy": arc_info,
        "beats": beats,
    }
    return spec


def render_beat_sheet_md(spec: dict[str, Any]) -> str:
    m = spec["source_meta"]
    p = spec["pacing"]
    a = spec["audio"]
    c = spec["colour"]
    s = spec["edit_strategy"]

    lines = [
        "# Reverse-Engineered Beat Sheet",
        "",
        "## Summary",
        f"- **Resolution / FPS**: {m.get('width') or '?'}x{m.get('height') or '?'} @ {m.get('fps')} fps",
        f"- **Duration**: {m.get('duration_sec') or '?'}s ({m.get('total_frames') or '?'} frames)",
        f"- **Pacing**: {s['pacing_profile']} (avg {p.get('avg_shot_frames', '?')}f/shot, {p.get('cuts_per_minute', '?')} cuts/min)",
        f"- **Audio Sync**: rough BPM ~{a.get('bpm_estimate_rough') or '?'}, {a.get('cuts_synced_within_2f_pct', 0)}% cuts within +/-2f of onset",
        f"- **Colour Theme**: {c.get('theme') or '?'} (avg luma {c.get('avg_luma') or '?'})",
        f"- **Recommended Arc**: `{s['recommended_arc']}` (`{s['recommended_skills']}`)",
        "",
        "## Global Palette",
    ]
    for entry in c.get("global_palette", []):
        lines.append(f"- `{entry['hex']}` (weight {entry['weight']})")

    lines.extend(
        [
            "",
            "## Shot-by-Shot Beat Table",
            "| Beat | Frames | Dur (f) | Time (s) | Cut Type | Audio Delta | Dominant Hex |",
            "|---:|---|---:|---:|---|---:|---|",
        ]
    )
    for b in spec["beats"]:
        delta = f"{b['audio_delta_frames']:+d}f" if b["audio_delta_frames"] is not None else "-"
        hx = b["dominant_hex"] or "-"
        lines.append(
            f"| {b['beat']} | F{b['start_frame']:05d}-F{b['end_frame']:05d} | "
            f"{b['duration_frames']} | {b['start_sec']} | {b['cut_type']} | {delta} | `{hx}` |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Combine deconstruction JSONs into reverse_spec.json and beat_sheet.md."
    )
    parser.add_argument("workspace", help="Deconstruction workspace directory")
    parser.add_argument("out_dir", nargs="?", help="Output directory (default: workspace)")
    args = parser.parse_args()

    ws = Path(args.workspace)
    if not ws.is_dir():
        raise SystemExit(f"Workspace directory not found: {ws}")
    out_dir = Path(args.out_dir) if args.out_dir else ws
    out_dir.mkdir(parents=True, exist_ok=True)

    spec = build_reverse_spec(ws)
    spec_path = out_dir / "reverse_spec.json"
    sheet_path = out_dir / "beat_sheet.md"
    spec_path.write_text(json.dumps(spec, indent=2) + "\n")
    sheet_path.write_text(render_beat_sheet_md(spec))
    print(f"reverse_spec: {len(spec['beats'])} beats -> {spec_path} + {sheet_path}")


if __name__ == "__main__":
    main()
