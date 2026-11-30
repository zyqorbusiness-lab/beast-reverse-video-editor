#!/usr/bin/env bash
# encode.sh - deterministic frames + mixed audio -> delivery MP4.
# Default preset: libx264, yuv420p, crf 16, aac 192k, +faststart.
# 4K delivery masters: PRESET=4k-h264 | 4k-h265 | 4k-prores (native 4K frames
# only, never upscaled - see the Env block below and README "Quality bar").
# With BLEND=1 it expects a 2x-fps render and blends frame pairs into motion
# blur (tmix) while keeping the output at the base fps. Never blend across a
# hard cut - render those segments separately if the timeline needs both.
#
# Usage: tools/encode.sh <workspace_dir> <out.mp4> [fps] [audio.wav]
# Env:   BLEND=1  blend a 2x-fps render down to fps
#        PRESET=default    (unchanged legacy path: libx264 crf 16 yuv420p 8-bit, any size)
#        PRESET=4k-h264    libx264 crf 14, High 10 (yuv420p10le), preset slow, aac 320k
#        PRESET=4k-h265    libx265 crf 14, Main 10 (yuv420p10le), hvc1 tag, aac 320k
#        PRESET=4k-prores  ProRes 422 HQ (prores_ks profile 3, yuv422p10le), pcm_s24le audio;
#                          use a .mov output name for the master
#        The 4k-* presets are the owner's delivery bar (README "Quality bar"): frames must
#        already be rendered natively at 3840x2160 (16:9) or 2160x3840 (9:16) or larger.
#        They NEVER upscale - a smaller render is refused. ALLOW_SUB4K=1 overrides the check
#        for drafts only (the output is then labelled a draft on stderr, never a delivery).
set -euo pipefail

W="${1:?usage: encode.sh <workspace_dir> <out.mp4> [fps] [audio.wav]}"
OUT="${2:?usage: encode.sh <workspace_dir> <out.mp4> [fps] [audio.wav]}"
FPS="${3:-30}"
AUDIO="${4:-$W/assets/mixed_audio.wav}"

FRAMES="$W/render_frames/frame_%05d.png"
[ -f "$(printf "$W/render_frames/frame_%05d.png" 1)" ] || { echo "no rendered frames in $W/render_frames" >&2; exit 1; }

PRESET="${PRESET:-default}"
case "$PRESET" in
  default)   VCODEC=(-c:v libx264 -pix_fmt yuv420p -crf 16 -preset slow); ACODEC=(-c:a aac -b:a 192k); MOVFLAGS=(-movflags +faststart) ;;
  4k-h264)   VCODEC=(-c:v libx264 -pix_fmt yuv420p10le -profile:v high10 -crf 14 -preset slow); ACODEC=(-c:a aac -b:a 320k); MOVFLAGS=(-movflags +faststart) ;;
  4k-h265)   VCODEC=(-c:v libx265 -pix_fmt yuv420p10le -crf 14 -preset slow -tag:v hvc1 -x265-params log-level=error); ACODEC=(-c:a aac -b:a 320k); MOVFLAGS=(-movflags +faststart) ;;
  4k-prores) VCODEC=(-c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le -vendor apl0); ACODEC=(-c:a pcm_s24le); MOVFLAGS=() ;;
  *) echo "encode.sh: unknown PRESET '$PRESET' (default|4k-h264|4k-h265|4k-prores)" >&2; exit 2 ;;
esac

if [ "$PRESET" != "default" ]; then
  # Native-4K gate: read the first rendered frame's size; refuse anything below 4K UHD.
  DIMS="$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0:s=x "$(printf "$W/render_frames/frame_%05d.png" 1)")"
  FW="${DIMS%x*}"; FH="${DIMS#*x}"
  LONG=$(( FW > FH ? FW : FH )); SHORT=$(( FW > FH ? FH : FW ))
  if [ "$LONG" -lt 3840 ] || [ "$SHORT" -lt 2160 ]; then
    if [ "${ALLOW_SUB4K:-0}" = "1" ]; then
      echo "encode.sh: DRAFT ONLY - frames are ${FW}x${FH}, below 4K UHD; not a delivery master" >&2
    else
      echo "encode.sh: frames are ${FW}x${FH}; PRESET=$PRESET needs a native 3840x2160 / 2160x3840 render (no upscaling). Re-render at 4K or set ALLOW_SUB4K=1 for a draft." >&2
      exit 3
    fi
  fi
fi

if [ "${BLEND:-0}" = "1" ]; then
  SRC_FPS=$((FPS * 2))
  FILTER="tmix=frames=2,select='not(mod(n\,2))',setpts=N/${FPS}/TB"
else
  SRC_FPS=$FPS
  FILTER="null"
fi

if [ -f "$AUDIO" ]; then
  ffmpeg -hide_banner -loglevel error -y -framerate "$SRC_FPS" -i "$FRAMES" -i "$AUDIO" \
    -vf "$FILTER" -r "$FPS" \
    "${VCODEC[@]}" \
    "${ACODEC[@]}" -shortest ${MOVFLAGS[@]+"${MOVFLAGS[@]}"} "$OUT"
else
  echo "note: $AUDIO not found, encoding video-only" >&2
  ffmpeg -hide_banner -loglevel error -y -framerate "$SRC_FPS" -i "$FRAMES" \
    -vf "$FILTER" -r "$FPS" \
    "${VCODEC[@]}" ${MOVFLAGS[@]+"${MOVFLAGS[@]}"} "$OUT"
fi

ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames,duration -of json "$OUT"
echo "encoded: $OUT"
