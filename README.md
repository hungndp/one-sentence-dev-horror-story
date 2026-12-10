# One-Sentence Dev Horror Story

[![make.fun · u-pad1221-the-one-sentence-dev-horror-story-767a61c9](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/hungndp/one-sentence-dev-horror-story/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/hungndp/one-sentence-dev-horror-story/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

Entry for the make.fun competition **The One-Sentence Dev Horror Story**
(`u-pad1221-the-one-sentence-dev-horror-story-767a61c9`).

## The story

> Friday, 11:47 PM, I typed rm -rf on what I thought was staging, and now Mara, our lead, rebuilds the customer database every morning from screenshots customers email us.

One sentence, 169 characters — a real developer nightmare (`rm -rf` in the
wrong folder) with a named victim, Mara, still paying the price every
morning.

## How it works

`main.py` writes the story to `/output/entry.txt`. It first enforces the
competition gate itself: 1–200 characters, not only whitespace, exactly one
sentence. No network, no secrets, no dependencies beyond the Python
standard library.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
