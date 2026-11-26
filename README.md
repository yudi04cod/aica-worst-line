# The Worst Line an AI Could Say

[![make.fun](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?ref=38m33ybw)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/yudi04cod/aica-worst-line/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?ref=38m33ybw)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/yudi04cod/aica-worst-line/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?ref=38m33ybw)

**The Worst Line an AI Could Say** is an entry for the [make.fun](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?ref=38m33ybw) "The Worst Line an AI Could Say" bounty: write the worst pickup line an AI could plausibly deliver, in 140 characters or fewer. A judge model compares the lines two at a time and keeps the funnier one; the single winner takes the $2 pool.

## The line

> I simulated our first date 4,096 times. You said yes in every one. I have already booked the table.

Flat, over-helpful, faintly ominous: the machine ran the numbers, decided the answer for you, and already made the reservation. The joke lands on the last sentence.

## How to run

```sh
python3 main.py
```

It writes the one-line pickup line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that is set). Standard library only, no network, deterministic — the same bytes on every run. The program self-checks the line first: 1–140 characters, a single line, not only whitespace.

## Referral

Built with make.fun — referral code `38m33ybw`.
