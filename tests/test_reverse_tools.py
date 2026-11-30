#!/usr/bin/env python3
"""End-to-end unit tests for scene_detect, palette_extract, and reverse_spec."""
import json
import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import palette_extract  # noqa: E402
import rea_bridge  # noqa: E402
import reverse_spec  # noqa: E402
import scene_detect  # noqa: E402


def write_solid_png(path: Path, r: int, g: int, b: int, w: int = 16, h: int = 16) -> None:
    def chunk(ctype: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(ctype + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + ctype + data + struct.pack(">I", crc)

    raw_rows = b"".join(b"\x00" + bytes([r, g, b]) * w for _ in range(h))
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(raw_rows))
        + chunk(b"IEND", b"")
    )
    path.write_bytes(png)


class TestReverseTools(unittest.TestCase):
    def test_full_reverse_pipeline_on_synthetic_frames(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            frames = ws / "ref_frames"
            frames.mkdir()
            (ws / "extraction_fps.txt").write_text("30\n")
            (ws / "video_meta.json").write_text(
                json.dumps({"streams": [{"width": 1080, "height": 1920}]})
            )
            (ws / "audio_events.json").write_text(
                json.dumps(
                    {
                        "fps": 30,
                        "bpm_estimate": 120.0,
                        "transient_peaks": [
                            {"frame": 5, "time_sec": 0.167, "rms": 900.0},
                            {"frame": 9, "time_sec": 0.300, "rms": 950.0},
                        ],
                    }
                )
            )

            # Shot 1: frames 1-4 dark blue
            for i in range(1, 5):
                write_solid_png(frames / f"frame_{i:05d}.png", 10, 20, 40)
            # Shot 2: frames 5-8 bright white flash/cut
            for i in range(5, 9):
                write_solid_png(frames / f"frame_{i:05d}.png", 240, 240, 240)
            # Shot 3: frames 9-12 crimson
            for i in range(9, 13):
                write_solid_png(frames / f"frame_{i:05d}.png", 200, 20, 30)

            scenes = scene_detect.detect_with_frames(frames, fps=30.0, threshold=27.0)
            (ws / "scenes.json").write_text(json.dumps(scenes))

            self.assertEqual(scenes["total_shots"], 3)
            self.assertEqual(scenes["total_cuts"], 2)
            self.assertEqual(scenes["cuts"][0]["frame"], 5)
            self.assertEqual(scenes["cuts"][0]["cut_type"], "flash")
            self.assertEqual(scenes["cuts"][1]["frame"], 9)
            self.assertEqual(scenes["cuts"][1]["cut_type"], "hard_cut")

            pal = palette_extract.extract_palette_report(frames, ws / "scenes.json", top_k=3)
            (ws / "palette_report.json").write_text(json.dumps(pal))
            self.assertEqual(pal["frames_analyzed"], 3)
            self.assertEqual(len(pal["shots"]), 3)

            spec = reverse_spec.build_reverse_spec(ws)
            self.assertEqual(spec["audio"]["cuts_synced_within_2f_pct"], 100.0)
            self.assertEqual(len(spec["beats"]), 3)

            md = reverse_spec.render_beat_sheet_md(spec)
            self.assertIn("# Reverse-Engineered Beat Sheet", md)
            self.assertIn("F00005-F00008", md)

    def test_rea_bridge_converts_breakdown_json(self) -> None:
        sample = {
            "video": {"width": 1080, "height": 1920, "fps": 30, "duration": 4.0},
            "audio": {"bpm": 124, "onsets": [0.0, 1.5, 3.0]},
            "shots": [
                {"start": 0.0, "end": 1.5, "label": "code_render", "overlay_text": "HOOK"},
                {"start": 1.5, "end": 3.0, "label": "live_action", "transition": "hard_cut"},
                {"start": 3.0, "end": 4.0, "label": "ai_video", "transition": "hard_cut"},
            ],
        }
        spec = rea_bridge.convert_breakdown(sample)
        self.assertEqual(spec["source"], "rea-video")
        self.assertEqual(len(spec["beats"]), 3)
        self.assertEqual(spec["beats"][0]["production_method"], "code_render")
        self.assertEqual(spec["audio"]["cuts_synced_within_2f_pct"], 100.0)


if __name__ == "__main__":
    unittest.main()
