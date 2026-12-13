# AI Coworker One-Liner Sprint

[![make.fun](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/hassh353/makefun-ai-coworker/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/hassh353/makefun-ai-coworker/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)

Entry for the make.fun bounty "AI Coworker One-Liner Sprint": one funny
line (1–120 characters, single line) about working with an AI coworker,
written by `main.py` to `/output/entry.txt` as UTF-8, with a fallback
to `./entry.txt` when `/output` is not writable. The line is also
printed to stdout.

## Run

```sh
python3 main.py
```

This validates the line against the gate (length, single line, not
whitespace-only, no edge whitespace, UTF-8 round-trip), writes it plus
a trailing newline to `/output/entry.txt` (or `./entry.txt` as
fallback), and prints the output path, the line, and its character
count.

See `TRANSCRIPT.md` for the five candidates and why the final line was
chosen, and `TEST_RESULTS.md` for the recorded test runs.
