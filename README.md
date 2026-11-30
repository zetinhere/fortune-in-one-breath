# Fortune in One Breath

[![make.fun bounty](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/zetinhere/fortune-in-one-breath/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/zetinhere/fortune-in-one-breath/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

One fortune line for a person living in 2026 — an entry for make.fun's
[Fortune in One Breath](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
bounty ($2 prize, blind-judge rounds).

## The fortune

> The screen will always offer more; your life is asking for enough.

66 characters, one sentence. The screen is the endless feed — it never
runs out of "more". The wisdom is the old one, dressed for 2026: enough
is a choice, and a life is what you keep when you stop chasing the next
thing. It is an invitation, not a scolding, and the turn from "more" to
"enough" is the part that stays after one reading.

## How it works

`main.py` is a deterministic program (no randomness, no clock, no
network). It holds the drafted candidate lines, picks the winner by a
fixed index, validates it against the published gate (UTF-8 text, 1–80
characters, one sentence, not only white space), writes it to
`/output/entry.txt` with no trailing newline, and reads it back to
confirm the file holds exactly the fortune. It writes nowhere else —
never inside this repository.

## Run it

```sh
python3 main.py
```

This writes `/output/entry.txt` in the grading sandbox. For a local run,
point it elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fortune-out python3 main.py
```
