---
name: asset-sourcing
description: Source music, SFX, fonts and images legally and free, licensed-only for anything that ships. Edit look/style comes only from each video's own Instagram reference, never from Pinterest. Use whenever an edit needs an external asset.
---

# Asset sourcing

## Two categories, two rulesets

**Inspiration/reference** (the Instagram reference reel chosen for the
video): study freely, never ship. The edit's look/style (captions,
colours, transitions, SFX feel) is taken ONLY from that video's own
Instagram reference - every video follows its own Instagram reference,
never one reel's style applied to every video. No Pinterest boards or
other sites as a look fallback; if a video's reference is unclear or
none is chosen, ask the owner first.
Reference frames never enter the deliverable or the repo.

**Shippable assets** (music, SFX, fonts, stock): only sources with a
licence that permits the intended use, recorded at pickup time.

## Approved free sources

- Music/SFX: YouTube Audio Library, Pixabay, Freesound (check per-asset
  licence), myinstants (meme SFX - verify clip licence before shipping).
- Fonts: Google Fonts (OFL). Record the family and licence URL.
- Images/video: Pexels, Pixabay, Unsplash, Mixkit, Wikimedia Commons
  (check their licence terms).
- Icons/UI vectors: Iconify API, Lucide, Heroicons (MIT/ISC - still record
  the row).
- Real-world assets (hands, cursors, products, textures): source real
  photos/cutouts, never fake them with CSS shapes; remove backgrounds
  offline (rembg/Pillow) when a clean cutout is needed.

## Asset ledger (required)

Every shippable asset gets a ledger row in the project's
`assets/ledger.md`:

| Asset | Source URL | Licence | Downloaded | Used at |
|---|---|---|---|---|

No ledger row, no render. `tools/preflight.sh` enforces this: it fails
when a file in `assets/` has no row naming it in `assets/ledger.md`.
Exempt by design: `ref_audio.wav` (reference audio, analysis only, never
shipped) and `mixed_audio.wav` (derived output whose sources carry the
rows). The check is covered by repo tests.

## Red flags (do not ship)

- "Free download" sites with no stated licence
- Watermarked previews (any envato/pond5 preview)
- Popular songs - a reel with chart music is a takedown, not a flex

## Owner's sourcing workflow

The owner's standing rules for every edit/motion project. They sit on top
of the licence rules above - the ledger and red flags still apply to
anything that ships.

**References**
- Look/style reference = each video's own Instagram reference only
  (`skills/edit-planning`). Do not collect Pinterest references for look
  and do not use Pinterest as a fallback. Ask the owner if a video's
  reference is unclear or none is chosen.

**Assets** (images, textures, overlays, stickers, backgrounds - not look
references)
- Any licensed source found via Chrome / web search from the approved
  list above; never take look/style from them.

**Sound effects**
- Any SFX website; the SFX websites the owner has saved on his
  Instagram; public Google Drive SFX packs found via Chrome; and the
  owner's own SFX resource doc:
  https://docs.google.com/document/d/1C329Hpm9kz2fyxa56MWfhynxvEDKt-BQIyuF00zwpIQ/edit
  (currently private - it needs "Anyone with the link can view" or a
  Google sign-in before it can be read).

**Music**
- Pick the song that best fits the video's **mood, pace and cut rhythm**,
  found via Chrome / web search. Match its BPM and drops to the cuts using
  onset detection (`tools/audio_events.py`, see `skills/audio-sync`).
- Prefer the best-sounding, highest-quality file available.

**Quality**
- Always the highest-resolution / highest-bitrate version available: 4K
  images and video, WAV or 320 kbps audio. Never re-encode a lossy file
  (no MP3 -> MP3, no re-compressed JPEG/MP4 passes); keep the original and
  let the final encode be the only lossy step. This supports the README
  "Quality bar" (native 4K, no upscaling).

**Licensing**
- Keep a **sources list per project** (URL + licence for every reference,
  asset, SFX and song) - the asset ledger above is that list for anything
  that ships.
- For public or client posts, prefer royalty-free or properly licensed
  music/SFX. **Flag copyrighted songs to the owner before posting.**
- **Never commit downloaded assets to this repo** (see `docs/LICENSING.md`).
