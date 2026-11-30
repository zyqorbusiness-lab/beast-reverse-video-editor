---
name: qa-and-delivery
description: Verify an edit before delivery - contact-sheet QA, side-by-side reference comparison, self-healing fix loop, and honest delivery notes. Use on every render before it ships.
---

# QA and delivery

## QA loop

1. Render (deterministic-render).
2. `tools/qa_sheets.sh` on the output - view every sheet. Look for:
   text clipping, off-grid alignment, dead frames, wrong accent usage,
   missed caption words.
3. Side-by-side: `tools/side_by_side.sh <ref_frames> <render_frames>
   <out_dir>` builds paired [ref|render] 5x6 sheets plus a numeric
   mean-abs-diff per pair. The numeric diff proves determinism on
   re-renders (expect 0.000); for recreation QA it is a smoke signal only -
   technique comparison against the study's "numbers worth stealing" stays
   a human check, never a pixel-match claim.
4. Fix and re-render. Each loop changes one class of thing (timing OR
   colour OR layout), so regressions are attributable.

## Honest verification language

- Say "verified by viewing N contact sheets" only if the sheets were
  actually viewed.
- Say "technique reproduced" with the frame numbers checked, never
  "recreated the reference".
- Unverified steps are listed as unverified in delivery notes. See
  `docs/TESTING.md` for this repo's own example.

## Delivery checklist

- [ ] Preflight passed (`tools/preflight.sh`)
- [ ] QA sheets viewed, issues fixed or declared
- [ ] Asset ledger complete (asset-sourcing)
- [ ] Export settings per deterministic-render
- [ ] Delivery note: what was verified, what was not, known limitations

## Quality bar (owner's standing rule)

Nothing ships unless all of these pass. Full statement: README "Quality bar".

- [ ] **Looks fully human-made** - nobody could tell it's AI. Check on the
  QA sheets for template tells: one transition length repeated everywhere,
  metronome cuts, identical caption pops, clean digital flash frames.
- [ ] **Native 4K** - 3840x2160 (16:9) or 2160x3840 (9:16) rendered
  natively; no upscaled plates, mattes, overlays or footage (check source
  resolutions in the asset ledger / sources list).
- [ ] **4K master encoded** with `PRESET=4k-h264|4k-h265|4k-prores tools/encode.sh <workspace> <out> [fps] [audio.wav]` - 4k-h264 (libx264 High 10, CRF 14, aac 320k), 4k-h265 (libx265 Main 10, CRF 14, hvc1, aac 320k), 4k-prores (ProRes 422 HQ, 24-bit PCM, `.mov` master). The 4k-* presets refuse sub-4K frames; `ALLOW_SUB4K=1` is for drafts only.
- [ ] **Organic timing** - holds, transition lengths and caption cadence
  vary within the measured ranges (each skill's "Evidence from studies
  06-22", `skills/transitions-and-wrappers`).
- [ ] **Real motion blur** on fast moves (2x-fps + `BLEND=1`, or
  velocity-derived directional blur), never a uniform gaussian.
- [ ] **Grain/texture** present through graphics and flash frames.
- [ ] **Varied shot lengths** - fast runs and deliberate long holds.
- [ ] **Side-by-side vs the reference** viewed (`tools/side_by_side.sh`,
  `tools/qa_sheets.sh`), transition lengths checked frame by frame.
- [ ] **Sources list complete** (URL + licence per asset; copyrighted songs
  flagged before any public/client post) - see `skills/asset-sourcing`.
