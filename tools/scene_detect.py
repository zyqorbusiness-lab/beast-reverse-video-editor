#!/usr/bin/env python3
"""scene_detect.py - Shot boundary, cut, and flash detection for reference videos.

Combines PySceneDetect (Breakthrough/PySceneDetect) and FFmpeg scene-cut
extraction (slhck/scenecut-extractor style) with a pure-Python frame-diff
fallback for extracted ref_frames/.

Usage:
  scene_detect.py <video_or_workspace> [out_json] [--backend auto|scenedetect|ffmpeg|frames] [--threshold 27.0] [--fps 30]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import struct
import subprocess
import zlib
from pathlib import Path
from typing import Any


def _read_png_rgb_samples(path: Path, step: int = 8) -> list[tuple[int, int, int]]:
    """Read sampled (R, G, B) pixels from a PNG using Pillow if available, else pure stdlib."""
    try:
        from PIL import Image  # type: ignore

        with Image.open(path) as img:
            rgb = img.convert("RGB")
            w, h = rgb.size
            thumb = rgb.resize((max(1, min(64, w)), max(1, min(64, h))))
            return list(thumb.getdata())
    except ImportError:
        pass

    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a PNG file: {path}")

    pos = 8
    width = height = bit_depth = color_type = 0
    idat_chunks: list[bytes] = []
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos : pos + 4])[0]
        ctype = data[pos + 4 : pos + 8]
        chunk = data[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type = struct.unpack(">IIBB", chunk[:10])
        elif ctype == b"IDAT":
            idat_chunks.append(chunk)
        elif ctype == b"IEND":
            break

    if bit_depth != 8 or color_type not in (2, 6):
        # Fallback for indexed/grayscale: hash-based byte sample
        raw = zlib.decompress(b"".join(idat_chunks)) if idat_chunks else b"\x00" * 30
        return [(b, b, b) for b in raw[:: max(1, len(raw) // 64)][:64]]

    bpp = 3 if color_type == 2 else 4
    stride = width * bpp
    raw = zlib.decompress(b"".join(idat_chunks))
    samples: list[tuple[int, int, int]] = []
    prev_row = bytearray(stride)
    row_step = max(1, height // 16)
    col_step = max(1, width // 16)

    for y in range(height):
        offset = y * (stride + 1)
        if offset + 1 + stride > len(raw):
            break
        ftype = raw[offset]
        row = bytearray(raw[offset + 1 : offset + 1 + stride])
        if ftype == 1:  # Sub
            for i in range(bpp, stride):
                row[i] = (row[i] + row[i - bpp]) & 0xFF
        elif ftype == 2:  # Up
            for i in range(stride):
                row[i] = (row[i] + prev_row[i]) & 0xFF
        elif ftype == 3:  # Average
            for i in range(stride):
                left = row[i - bpp] if i >= bpp else 0
                row[i] = (row[i] + ((left + prev_row[i]) >> 1)) & 0xFF
        elif ftype == 4:  # Paeth
            for i in range(stride):
                a = row[i - bpp] if i >= bpp else 0
                b = prev_row[i]
                c = prev_row[i - bpp] if i >= bpp else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                row[i] = (row[i] + pr) & 0xFF
        prev_row = row

        if y % row_step == 0:
            for x in range(0, width, col_step):
                idx = x * bpp
                samples.append((row[idx], row[idx + 1], row[idx + 2]))
    return samples or [(0, 0, 0)]


def _frame_stats(samples: list[tuple[int, int, int]]) -> tuple[float, list[float]]:
    lumas = [(0.299 * r + 0.587 * g + 0.114 * b) for r, g, b in samples]
    mean_luma = sum(lumas) / len(lumas)
    return mean_luma, lumas


def _build_scene_report(
    cuts: list[dict[str, Any]], total_frames: int, fps: float, backend: str
) -> dict[str, Any]:
    cuts_sorted = sorted(cuts, key=lambda c: c["frame"])
    # Deduplicate cuts within 2 frames
    deduped: list[dict[str, Any]] = []
    for c in cuts_sorted:
        if 1 < c["frame"] <= total_frames:
            if not deduped or (c["frame"] - deduped[-1]["frame"]) > 2:
                deduped.append(c)

    boundaries = [1] + [c["frame"] for c in deduped] + [total_frames + 1]
    shots: list[dict[str, Any]] = []
    for i in range(len(boundaries) - 1):
        sf = boundaries[i]
        ef = boundaries[i + 1] - 1
        if ef < sf:
            continue
        dur = ef - sf + 1
        cut_type = deduped[i - 1]["cut_type"] if i > 0 else "start"
        shots.append(
            {
                "shot_id": len(shots) + 1,
                "start_frame": sf,
                "end_frame": ef,
                "duration_frames": dur,
                "start_sec": round((sf - 1) / fps, 3),
                "end_sec": round(ef / fps, 3),
                "cut_type": cut_type,
            }
        )

    durations = [s["duration_frames"] for s in shots] or [total_frames]
    duration_sec = total_frames / fps if fps > 0 else 0.0
    cuts_per_min = round((len(deduped) / duration_sec) * 60.0, 2) if duration_sec > 0 else 0.0

    return {
        "backend": backend,
        "fps": fps,
        "total_frames": total_frames,
        "duration_sec": round(duration_sec, 3),
        "total_cuts": len(deduped),
        "total_shots": len(shots),
        "pacing": {
            "avg_shot_frames": round(sum(durations) / len(durations), 1),
            "min_shot_frames": min(durations),
            "max_shot_frames": max(durations),
            "cuts_per_minute": cuts_per_min,
        },
        "cuts": deduped,
        "shots": shots,
    }


def detect_with_scenedetect(video_path: Path, threshold: float) -> dict[str, Any]:
    from scenedetect import ContentDetector, SceneManager, open_video  # type: ignore

    video = open_video(str(video_path))
    fps = float(video.frame_rate)
    total_frames = int(video.duration.get_frames())
    manager = SceneManager()
    manager.add_detector(ContentDetector(threshold=threshold))
    manager.detect_scenes(video, show_progress=False)
    scene_list = manager.get_scene_list()

    cuts = []
    for idx, (start, _end) in enumerate(scene_list):
        if idx == 0:
            continue
        frame_num = start.get_frames() + 1
        cuts.append(
            {
                "frame": frame_num,
                "time_sec": round((frame_num - 1) / fps, 3),
                "cut_type": "hard_cut",
                "score": threshold,
            }
        )
    return _build_scene_report(cuts, total_frames, fps, "scenedetect")


def detect_with_ffmpeg(video_path: Path, scene_thresh: float = 0.30) -> dict[str, Any]:
    probe = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=r_frame_rate,nb_frames,duration",
            "-of",
            "json",
            str(video_path),
        ],
        text=True,
    )
    meta = json.loads(probe)["streams"][0]
    num, den = meta["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    total_frames = int(meta.get("nb_frames") or round(float(meta["duration"]) * fps))

    proc = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            str(video_path),
            "-vf",
            f"select='gt(scene,{scene_thresh})',showinfo",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    cuts = []
    for line in proc.stderr.splitlines():
        if "showinfo" in line and "pts_time:" in line:
            m_t = re.search(r"pts_time:([0-9.]+)", line)
            if m_t:
                t = float(m_t.group(1))
                frame_num = max(2, int(round(t * fps)) + 1)
                cuts.append(
                    {
                        "frame": frame_num,
                        "time_sec": round(t, 3),
                        "cut_type": "hard_cut",
                        "score": scene_thresh,
                    }
                )
    return _build_scene_report(cuts, total_frames, fps, "ffmpeg")


def detect_with_frames(frames_dir: Path, fps: float, threshold: float = 27.0) -> dict[str, Any]:
    frame_files = sorted(frames_dir.glob("frame_*.png"))
    if not frame_files:
        raise SystemExit(f"No frame_*.png files found in {frames_dir}")

    prev_samples: list[tuple[int, int, int]] | None = None
    prev_luma = 0.0
    cuts: list[dict[str, Any]] = []
    lumas: list[float] = []

    for idx, fpath in enumerate(frame_files, start=1):
        samples = _read_png_rgb_samples(fpath)
        mean_luma, _ = _frame_stats(samples)
        lumas.append(mean_luma)

        if prev_samples is not None:
            n = min(len(samples), len(prev_samples))
            mad = sum(
                abs(samples[i][0] - prev_samples[i][0])
                + abs(samples[i][1] - prev_samples[i][1])
                + abs(samples[i][2] - prev_samples[i][2])
                for i in range(n)
            ) / (3.0 * max(1, n))

            if mad >= threshold:
                luma_jump = mean_luma - prev_luma
                cut_type = "flash" if luma_jump > 65.0 else "hard_cut"
                cuts.append(
                    {
                        "frame": idx,
                        "time_sec": round((idx - 1) / fps, 3),
                        "cut_type": cut_type,
                        "score": round(mad, 2),
                    }
                )
        prev_samples = samples
        prev_luma = mean_luma

    return _build_scene_report(cuts, len(frame_files), fps, "frames")


def _resolve_fps(target: Path, cli_fps: float | None) -> float:
    if cli_fps is not None:
        return cli_fps
    fps_file = target / "extraction_fps.txt"
    if fps_file.is_file():
        return float(fps_file.read_text().strip())
    return 30.0


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Detect shot boundaries, cuts, and flashes from a video or workspace."
    )
    parser.add_argument("input", help="Path to video file or extracted workspace directory")
    parser.add_argument("out_json", nargs="?", help="Optional output JSON path")
    parser.add_argument(
        "--backend",
        choices=["auto", "scenedetect", "ffmpeg", "frames"],
        default="auto",
        help="Detection backend (default: auto)",
    )
    parser.add_argument("--threshold", type=float, default=27.0, help="Cut threshold (default: 27.0)")
    parser.add_argument("--fps", type=float, default=None, help="Timeline FPS (default: auto/30)")
    args = parser.parse_args()

    target = Path(args.input)
    if not target.exists():
        raise SystemExit(f"Input not found: {target}")

    if target.is_dir():
        frames_dir = target / "ref_frames" if (target / "ref_frames").is_dir() else target
        fps = _resolve_fps(target, args.fps)
        out_path = Path(args.out_json) if args.out_json else (target / "scenes.json")
        report = detect_with_frames(frames_dir, fps=fps, threshold=args.threshold)
    else:
        out_path = Path(args.out_json) if args.out_json else target.with_suffix(".scenes.json")
        backend = args.backend
        if backend == "auto":
            try:
                import scenedetect  # noqa: F401

                backend = "scenedetect"
            except ImportError:
                backend = "ffmpeg" if shutil.which("ffmpeg") else "scenedetect"

        if backend == "scenedetect":
            report = detect_with_scenedetect(target, threshold=args.threshold)
        elif backend == "ffmpeg":
            scene_thresh = min(0.95, max(0.05, args.threshold / 100.0))
            report = detect_with_ffmpeg(target, scene_thresh=scene_thresh)
        else:
            raise SystemExit("Backend 'frames' requires a workspace directory with ref_frames/")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n")
    print(
        f"scenes: {report['total_shots']} shots ({report['total_cuts']} cuts, "
        f"avg {report['pacing']['avg_shot_frames']}f/shot) via {report['backend']} -> {out_path}"
    )


if __name__ == "__main__":
    main()
