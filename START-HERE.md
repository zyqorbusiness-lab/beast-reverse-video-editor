# START HERE

Read this first. It tells you what to read, in what order, and what each folder is for. Read only what the current task needs.

## The rule that decides the look

Every video follows its own Instagram reference: the reel chosen for that video. Never apply one reel's style to every video. If a video's reference is unclear or none is chosen, ask the owner before styling anything. Pinterest is not a look source and not a fallback.

## Read in this order

1. `README.md` - what the repo is and the owner's rules.
2. `docs/WORKFLOW.md` - the end-to-end process, step by step.
3. `SKILLS.md` - index of skills. Open only the skill the current step needs.
4. `docs/reference-analysis/WHEN-TO-USE.md` - which studied reel style fits which video type (use after the owner has chosen the reference).
5. `docs/TESTING.md` - how verification works. Run `node tests/run-tests.mjs` from the repo root after changing rules, skills or docs.

## What each folder is for

| Path | Use it for |
|---|---|
| `skills/` | Craft rules, one folder per skill, each with a `SKILL.md`. Pick from `SKILLS.md`. |
| `docs/` | Process and policy: workflow, testing, licensing, scope notes. |
| `docs/reference-analysis/` | Frame-level studies of the 22 reference reels, plus reel links. Evidence for the numbers in the skills. |
| `docs/inspiration-board.md` | Historical record only. Not a style guide. |
| `docs/templates/` | Templates, for example the timeline. |
| `tools/` | Runnable scripts: preflight, frame extraction, audio onsets, scene and palette detection, QA sheets, encoding. |
| `examples/` | Small demo projects and reference-study notes. Words and numbers only, no reference footage. |
| `rea_video/` | Python forensics engine for shot-level teardown. |
| `tests/` | Regression tests. Must pass before you report anything as done. |

## Before you say it is done

- Run `node tests/run-tests.mjs` and report the exact output.
- Do not claim an edit was rendered or checked unless you have evidence.
- Do not commit reference footage or audio files.
- Leave `.github/workflows` alone unless the owner asks.
