---
name: sound-design
description: Sound design for edits - the five SFX categories, choosing background music by mood + genre, volume levels, waveform-peak sync, and restraint. Use on every edit; a video without sound design feels flat. Distilled from the owner's reference video on sound design.
---

# Sound design

Source: the owner's reference video "How to Sound Design YouTube Videos:
Beginner's Guide" - DecodingYT (https://youtu.be/94o1KR4_kZ4), added as a
skill on the owner's instruction (2026-12-01).

Sound design is 50% of the video: cuts and motion graphics without
background music and SFX feel flat - viewers see the edit but don't feel
it. Like salt in food: invisible when present, the first thing missed when
absent. The goal is SFX and music integrated so seamlessly that viewers
feel them while their focus stays on the dialogue and content.

## The five SFX categories

1. **Movement** (whoosh, swish, whip) - makes viewers feel visual motion.
   Add to icons/elements moving across the screen, zooms, quick arrows.
2. **UI & digital** (click, notification, typing, pop-up, data processing,
   error) - emphasizes digital interactions; makes motion-graphics-heavy
   faceless videos premium.
3. **Foley** - recreates real-world sounds (footsteps, coins, glass
   breaking, marker writing) so actions feel realistic.
4. **Ambient** - builds the scene's atmosphere (ocean waves, traffic),
   not tied to one action.
5. **Emotional** (risers, hits, swells) - controls emotion and pacing: a
   riser before a reveal builds anticipation, a hit emphasizes a key
   word/moment.

You will not always find the exact SFX you imagined. Read the animation's
structure and think about what fits (e.g. "data processing / loading" for
layers appearing one by one). Cutting one piece out of an SFX and reusing
it per event (e.g. the click inside a longer SFX, repeated for each word
appearing) works well.

## Choosing background music

- Decide the **mood** first (relaxing, hopeful, euphoric, laid-back,
  dark...), then the **genre** (hip-hop, electronic, cinematic, jazz,
  ambient...). Combine both filters - right mood + wrong genre still
  fails.
- Expect to audition ~10 tracks before one fits. Test candidates by
  playing the edit while the track plays quietly in the background - the
  track must suit the video, not only your taste.
- If the track is longer than the section, cut and keyframe it or make a
  shorter version so it fits the section exactly.

## Levels

- BGM starting range: **-20 to -25 dB**; SFX starting range: **-10 to
  -15 dB**. These are starting points, not fixed rules - every track
  differs. Judge on headphones (or a quiet room) and adjust until it
  sounds right.
- The voiceover is never overpowered: BGM should be felt, with the
  viewer's focus fully on the dialogue. (Source video advice for BGM.)
- **Duck BGM with keyframes** (source video advice): raise BGM gradually
  in dialogue-free visual stretches, drop it the moment dialogue returns.
- *Not from the source video (our own extension, check against the
  Instagram reference):* keep SFX under the voiceover too; the video
  gave ducking advice for BGM only.
- **Mute BGM momentarily** at an emphasis moment (key line, reveal).
  Proven combo: a riser peaking exactly where the key line starts + the
  music cutting out at the same point.

## Sync

- Align the SFX **waveform peak** to the event: the cut frame, the click
  point, or the motion's most prominent (fastest) point.
- If the SFX length doesn't match the animation, change the SFX
  speed/duration or loop it so lengths match.

## Restraint

- Never carpet-bomb SFX: a whoosh on every small movement, a pop on every
  element and a click on every cut kills their power and tires the viewer
  (stimulation every 3-4 seconds). Place, listen, adjust; keep only what
  feels good.
- Track layout habit from the reference: VO tracks locked on top, 2-3 SFX
  tracks, music track(s) at the bottom.

## Owner's sourcing rules

Source SFX and music per `skills/asset-sourcing/SKILL.md` - the owner's
saved SFX sites/resource doc, myinstants for meme SFX with licence check,
licensed music only, and flag copyrighted songs before posting. The
video's suggested platform (Epidemic Sound) is paid - use only if the
owner approves it.

## Measured SFX density across the owner's 9 reference reels (2026-12-01)

Spectral-flux + band analysis on each reel's audio (10ms hops). These are
detector counts, not hand labels - treat individual hits as approximate.

- Every reference runs a designed SFX layer on top of voice+bed: roughly
  1-3 sharp transient hits per second (impacts/pops), landing on caption
  pops, hero word landings and cuts. barsol02: ~2 hits/sec sustained.
- Whooshes sit on section transitions, not on captions. barsol02 whoosh
  segments: 7.58, 14.32, 15.23, 17.69, 19.01, 20.93, 22.53s - every one
  on a visual transition. nikhil23 clusters hits exactly on hero landings
  (0.51-0.86s, 4.13-4.29s). rohit24 raises SFX density into the outro
  (clusters 28.2-31.7s + whooshes) - the sell moment gets the most sound.
- Loudness dynamics are wide: p90/p10 RMS ~6x on every reel measured.
  A flat, constant-level mix is a tell that no sound design happened.

Working recipe used for the 2026-12-01 test edit (synthesized, no sample
packs): soft ~150Hz pop (fast pitch drop, 0.14s) on each hero word build;
noise whoosh sweeping 400 -> 2600Hz over 0.35s centred on each flash
transition, preceded by a 0.55s riser peaking at the flash; soft limiter
at 0.95 on the final mix; voice untouched on top.
