#!/usr/bin/env bash
# reverse_engineer.sh - Full automated video reverse-engineering pipeline.
# Runs frame extraction, audio onset detection, shot/flash boundary detection,
# colour palette extraction, and beat-sheet generation in one command.
#
# Usage: reverse_engineer.sh <reference.mp4> [workspace_dir] [fps]
set -euo pipefail

REF="${1:?usage: reverse_engineer.sh <reference.mp4> [workspace_dir] [fps]}"
W="${2:-./recreate_workspace}"
FPS="${3:-}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ -n "$FPS" ]; then
  "$SCRIPT_DIR/extract_reference.sh" "$REF" "$W" "$FPS"
else
  "$SCRIPT_DIR/extract_reference.sh" "$REF" "$W"
fi

if [ -f "$W/assets/ref_audio.wav" ]; then
  python3 "$SCRIPT_DIR/audio_events.py" "$W"
else
  echo "note: skipping audio_events.py (no ref_audio.wav)" >&2
fi

python3 "$SCRIPT_DIR/scene_detect.py" "$W"
python3 "$SCRIPT_DIR/palette_extract.py" "$W"
python3 "$SCRIPT_DIR/reverse_spec.py" "$W"

echo "done: inspect $W/beat_sheet.md, $W/reverse_spec.json, and $W/contact_sheets/"
