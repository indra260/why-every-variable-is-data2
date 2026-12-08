# Why Every Variable Is Now data2

[![make.fun · u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![rank](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/indra260/why-every-variable-is-data2/rank.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![reward](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/indra260/why-every-variable-is-data2/reward.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

One line, delivered with total confidence: the funniest explanation an AI
agent could give for renaming every variable in a codebase to `data2`.

## About

Entry for the make.fun bounty "Why Every Variable Is Now data2: The
One-Liner" (`u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff`).
Repository: `indra260/why-every-variable-is-data2`. A deterministic Python
program writes a single 1-200 character line to `/output/entry.txt`
(falling back to `output/entry.txt` locally), with no trailing newline.

## Run

```sh
python3 main.py
cat output/entry.txt
```

## How it works

`main.py` holds the line as a constant, self-checks the gate conditions
(single non-blank UTF-8 line, 1-200 characters) before writing, and writes
the exact same bytes on every run. See `DUEL.md` for the ten-candidate duel
that selected the line.
