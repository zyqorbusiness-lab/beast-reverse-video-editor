# Contributing

Thanks for helping improve this toolkit. Read `START-HERE.md` first; this
file is the short version of how to contribute so your change passes the
repo's own gates.

## Ground rules

- **Evidence before "done".** Run `node tests/run-tests.mjs` from the repo
  root after changing rules, skills or docs, and paste the exact output in
  your pull request. Do not claim an edit was rendered or checked unless you
  have evidence.
- **No fake claims.** Docs and skills describe what the code actually does.
  If something is untested, say so.
- **No reference footage or audio in commits.** Examples stay words and
  numbers only.
- **Third-party work keeps its licence.** Update `NOTICE.rea-video` /
  licence docs if you add any, and respect the per-video Instagram reference
  rule in `START-HERE.md`.
- Leave `.github/workflows` alone unless the owner asks.

## Ways to contribute

- **Fix a bug** in a skill, tool or doc. Small, focused pull requests are
  easiest to review.
- **Add or improve a skill.** Follow the existing shape: one folder per skill
  with a `SKILL.md` of rules, numbers and reasons, indexed from `SKILLS.md`.
- **Improve the forensics tools** in `rea_video/` and `tools/`. Python changes
  should keep `tests/test_reverse_tools.py` passing:
  `python -m pytest tests/test_reverse_tools.py` (or run the file directly).
- **Improve docs.** Unclear steps and stale numbers are real bugs here.

## Before you open a pull request

```bash
node tests/run-tests.mjs   # report the exact output
```

## Pull requests

- Describe what changed, why, and paste the real test output.
- One concern per pull request.
- By contributing you agree your contribution is licensed under the MIT
  licence (see LICENSE), and that you have the right to contribute it.

## Questions

Open a Discussion for questions and ideas, an Issue for bugs and concrete
feature requests.
