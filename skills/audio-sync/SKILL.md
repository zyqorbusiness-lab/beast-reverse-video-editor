---
name: audio-sync
description: Align cuts, text entrances and transitions to audio events using onset detection and a rough BPM estimate. Use after the rough cut, before final polish.
---

# Audio sync

Tool: `tools/audio_events.py <audio.wav>` -> onset times + rough BPM.

## Method

1. Extract audio: `ffmpeg -i input.mp4 -vn -ac 1 -ar 22050 audio.wav`.
2. Run onset detection. Output: onset times (seconds) and a BPM estimate.
   The BPM figure is onset-density based - treat it as a vibe check, not a
   beat grid, and label it "estimate" in any doc.
3. Snap visual events to onsets:
   - Cut points: nearest onset within +/-3 frames; if none within 3, the
     cut was probably wrong - recheck.
   - Text entrances: snap word pops to onsets when the word is spoken on
     one; otherwise keep transcript timing.
   - Transitions: the flash/wipe peak lands exactly on the onset.
4. SFX: one per transition maximum. Whoosh on wipes, impact on flashes.
   Licensed sources only (see `skills/asset-sourcing/SKILL.md`).

## Density sanity check

Compare your event density to the reference class: ~46 BPM (slow, adito)
to ~150 BPM (dense, yunsan) both work - but a mid-energy track with sparse
cuts feels asleep, and a dense track with slow cuts feels dragged. Match
density to the track. (All BPM figures are rough onset-density estimates.)

## Evidence from studies 06-22

Measured in `docs/reference-analysis/06-22` (study number in brackets;
"estimate" where the study marks it so). Words and numbers only - no
reference media in this repo.

- **Onsets mostly follow the VO, not SFX.** On voice-led reels the onset
  detector cannot separate whooshes from consonants (06, 07, 10, 11); none
  of the 06-22 audio was listened to, so SFX placement in those studies is
  inferred from timing. Label it that way.
- **Cut on phrase boundaries for VO-led edits.** Cuts follow sentence ends
  (11); transitions sit on VO phrase boundaries rather than music onsets
  (18); payload words land on the stressed syllable (07).
- **Onsets on edit events, measured.** 1.93 onset vs 1.94 punch-in cut,
  17.80 vs 17.82 red flip (21); 4.57 vs cut at 4.60, 11.53 vs chapter card
  at 11.57 (15); RMS peaks within a frame or two of cuts (17). That is the
  +/-3-frame window above holding in practice.
- **Silence is structure.** Bed and VO drop out under the accelerating
  montage (RMS -33/-36 dB, no onsets 2.10-7.73s) and return on "But" (20);
  music drops out for the joke beat (-31 to -39 dB through 20-25s) (19);
  near-silent black cards as breathing room (18). Plan silences in the beat
  sheet.
- **Tight speech cuts** (no breaths between sentences) are what make a
  ~1.5s section average work (12).
- **Loudness.** References measured mean -16.4 dB / peak 0.0 dB (16) and
  mean -16.1 dB / peak -1.2 dB (17); normalise builds to about -14 LUFS
  with a true-peak ceiling rather than clipping at 0 dB.
- **BPM on voice-led reels is an artefact** (09: 42.9 "BPM" is meaningless);
  only regular onset spacing is evidence of a beat (18: ~0.54s spacing,
  ~111 BPM if real, estimate).
- **Music choice drives the grid.** When the owner picks a song for mood,
  pace and cut rhythm (see `skills/asset-sourcing` "Owner's sourcing
  workflow"), run `tools/audio_events.py` on it and match drops/onsets to
  the planned cuts.
