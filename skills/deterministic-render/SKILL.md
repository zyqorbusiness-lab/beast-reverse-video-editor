---
name: deterministic-render
description: Render edits from code (Playwright seekToFrame or Remotion) so every output frame is reproducible from the plan. Use for the build and rebuild loop.
---

# Deterministic render

The owner's brief: hybrid code + assets build, deterministic render, then
QA against the reference. Two supported routes:

## Route A: Playwright seekToFrame (CPU-only, proven in this repo)

HTML/CSS/JS composition -> Playwright loads the page, seeks a JS clock to
each frame number, screenshots -> ffmpeg assembles. This is the route
`examples/kinetic-demo/` uses. Frame N is pure function of the timeline
state: no `Date.now()`, no rAF drift - animations read a `window.__frame`
clock the harness sets.

## Route B: Remotion

React components -> `npx remotion render`. Heavier install; use when the
composition is component-complex. Same rule: all motion derives from
`useCurrentFrame()`.

## Rules

- Everything time-varying reads the frame clock. Wall-clock reads are a
  determinism bug.
- Assets are pinned in the ledger (asset-sourcing). A re-render with the
  same plan and ledger produces identical bytes.
- 2.5D fakes over real 3D on CPU-only boxes (see motion-graphics).
- Export via `tools/encode.sh`: libx264, crf 16, yuv420p, native fps,
  faststart (same settings as the brief's encode step). Vertical sources
  stay 1080x1920; do not letterbox.

## Quality bar (owner's standing rule)

- Render **natively** at 3840x2160 (16:9) or 2160x3840 (9:16) for
  delivery: set the composition/viewport to the 4K size (Route A:
  Playwright viewport + `deviceScaleFactor` so CSS pixels map to real 4K
  pixels; Route B: Remotion composition width/height). Never render
  1080p and scale up. The legacy 1080x1920 export above remains the
  default/draft path.
- Encode masters with `PRESET=4k-h264|4k-h265|4k-prores tools/encode.sh <workspace> <out> [fps] [audio.wav]` - 4k-h264 (libx264 High 10, CRF 14, aac 320k), 4k-h265 (libx265 Main 10, CRF 14, hvc1, aac 320k), 4k-prores (ProRes 422 HQ, 24-bit PCM, `.mov` master). The 4k-* presets refuse sub-4K frames; `ALLOW_SUB4K=1` is for drafts only.
- Everything must look fully human-made: organic (varied) timing, real
  motion blur from a 2x-fps render + `BLEND=1` (never blend across a hard
  cut), grain/texture generated deterministically from the frame clock
  (seeded per frame, so re-renders stay byte-identical), varied shot
  lengths.
- Side-by-side QA vs the reference before delivery (`skills/qa-and-delivery`).
