# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/agusher21/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/agusher21/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A single 1024×1024 broadsheet summing up Sunday 29 November 2026: 36 stories across 10 regions, a drawn world map with numbered pins, a UTC timeline and numbers strip, three big illustrated lead cards over three medium ones, the day in ten as a 2×5 icon grid, also-on-Sunday one-liners in two columns, a date-check box and a still-to-come box. Built with Python PIL and drawn deterministically so two runs write byte-identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## What is in the picture

- Masthead `Sunday 29 November 2026` and a red subhead naming the day's three biggest threads.
- Ten region chips (Europe 7, Middle East 6, East Asia 3, South Asia 4, Southeast Asia 3, Africa 3, North America 3, Latin America 4, Oceania 1, Global 2) summing to 36.
- Three big lead cards (Hormuz, Madrid, Taipei) over three medium ones (Kyiv, Myanmar, Kunar), each with a flat drawn illustration and a HOW SURE badge.
- THE DAY IN TEN (7-16) as a 2×5 grid with a small icon each; ALSO ON SUNDAY (17-36) in two columns; a world map with pins 1-16; DATE CHECK (left-out list, correction and HOW SURE legend inside); STILL TO COME TODAY; a sources line.

## Verify

```sh
python3 -c "from PIL import Image; im=Image.open('out/entry.png'); print(im.size, im.mode)"
sha256sum out/entry.png
```

The image is 1024×1024 PNG, well under 1 MiB, and the program's built-in determinism check prints the same sha256 on both runs.

---

<sub>Entered on [make.fun](https://make.fun/?ref=w513bxaz&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>