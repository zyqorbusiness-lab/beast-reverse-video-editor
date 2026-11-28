#!/usr/bin/env python3
"""palette_extract.py - Reverse-engineer colour palette, luma, and accent spikes.

Samples representative frames from <workspace>/ref_frames (or a frames dir),
quantises dominant hex colours, computes mean luma/saturation, and optionally
groups stats per shot from scenes.json.

Usage:
  palette_extract.py <workspace_or_frames_dir> [out_json] [--scenes scenes.json] [--top 5]
"""
from __future__ import annotations

import argparse
import colorsys
import json
from collections import Counter
from pathlib import Path
from typing import Any

from scene_detect import _read_png_rgb_samples


def _quantize_hex(r: int, g: int, b: int, bucket: int = 24) -> str:
    qr = min(255, ((r + bucket // 2) // bucket) * bucket)
    qg = min(255, ((g + bucket // 2) // bucket) * bucket)
    qb = min(255, ((b + bucket // 2) // bucket) * bucket)
    return f"#{qr:02x}{qg:02x}{qb:02x}"


def _analyze_frame(path: Path, top_k: int = 5) -> dict[str, Any]:
    samples = _read_png_rgb_samples(path)
    counts = Counter(_quantize_hex(r, g, b) for r, g, b in samples)
    total = max(1, len(samples))

    lumas = []
    sats = []
    for r, g, b in samples:
        lumas.append(0.299 * r + 0.587 * g + 0.114 * b)
        _, _, s = colorsys.rgb_to_hls(r / 255.0, g / 255.0, b / 255.0)
        sats.append(s)

    palette = [
        {"hex": hx, "ratio": round(cnt / total, 3)}
        for hx, cnt in counts.most_common(top_k)
    ]
    return {
        "mean_luma": round(sum(lumas) / len(lumas), 1),
        "mean_saturation": round(sum(sats) / len(sats), 3),
        "palette": palette,
    }


def extract_palette_report(
    frames_dir: Path, scenes_path: Path | None = None, top_k: int = 5
) -> dict[str, Any]:
    frame_files = sorted(frames_dir.glob("frame_*.png"))
    if not frame_files:
        raise SystemExit(f"No frame_*.png files found in {frames_dir}")

    shots_meta: list[dict[str, Any]] = []
    if scenes_path and scenes_path.is_file():
        shots_meta = json.loads(scenes_path.read_text()).get("shots", [])

    if not shots_meta:
        step = max(1, len(frame_files) // 12)
        shots_meta = [
            {
                "shot_id": idx + 1,
                "start_frame": i + 1,
                "end_frame": min(len(frame_files), i + step),
            }
            for idx, i in enumerate(range(0, len(frame_files), step))
        ]

    global_counts: Counter[str] = Counter()
    shot_palettes: list[dict[str, Any]] = []
    all_lumas: list[float] = []
    all_sats: list[float] = []

    for shot in shots_meta:
        sf = max(1, int(shot["start_frame"]))
        ef = min(len(frame_files), int(shot["end_frame"]))
        mid_idx = (sf + ef) // 2 - 1
        mid_idx = max(0, min(len(frame_files) - 1, mid_idx))
        stats = _analyze_frame(frame_files[mid_idx], top_k=top_k)
        all_lumas.append(stats["mean_luma"])
        all_sats.append(stats["mean_saturation"])
        for entry in stats["palette"]:
            global_counts[entry["hex"]] += int(entry["ratio"] * 100)

        shot_palettes.append(
            {
                "shot_id": shot["shot_id"],
                "sample_frame": mid_idx + 1,
                "mean_luma": stats["mean_luma"],
                "mean_saturation": stats["mean_saturation"],
                "dominant_hex": stats["palette"][0]["hex"] if stats["palette"] else "#000000",
                "palette": stats["palette"],
            }
        )

    total_weight = max(1, sum(global_counts.values()))
    global_palette = [
        {"hex": hx, "weight": round(w / total_weight, 3)}
        for hx, w in global_counts.most_common(top_k)
    ]
    avg_luma = round(sum(all_lumas) / max(1, len(all_lumas)), 1)
    theme = "dark" if avg_luma < 110 else ("light" if avg_luma > 165 else "balanced")

    return {
        "frames_analyzed": len(shot_palettes),
        "theme": theme,
        "avg_luma": avg_luma,
        "avg_saturation": round(sum(all_sats) / max(1, len(all_sats)), 3),
        "global_palette": global_palette,
        "shots": shot_palettes,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract colour palette and luma/saturation profile from extracted frames."
    )
    parser.add_argument("input", help="Workspace directory or ref_frames directory")
    parser.add_argument("out_json", nargs="?", help="Optional output JSON path")
    parser.add_argument("--scenes", default=None, help="Optional scenes.json path")
    parser.add_argument("--top", type=int, default=5, help="Top N colours per sample (default: 5)")
    args = parser.parse_args()

    target = Path(args.input)
    if not target.exists():
        raise SystemExit(f"Input not found: {target}")

    frames_dir = target / "ref_frames" if (target / "ref_frames").is_dir() else target
    scenes_path = Path(args.scenes) if args.scenes else (target / "scenes.json")
    out_path = Path(args.out_json) if args.out_json else (target / "palette_report.json")

    report = extract_palette_report(frames_dir, scenes_path=scenes_path, top_k=args.top)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n")
    top_hex = ", ".join(p["hex"] for p in report["global_palette"][:3])
    print(f"palette: theme={report['theme']} (luma {report['avg_luma']}) top=[{top_hex}] -> {out_path}")


if __name__ == "__main__":
    main()
