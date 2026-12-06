# The World in One Day — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/sandiawan-kielo-dale/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/sandiawan-kielo-dale/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A 1024×1024 newspaper front page summing up the world's news of Saturday 5 December 2026: 40 stories from one UTC day, 13 highlight cards, a world map with a numbered pin for every story, region counts, and a date check confirming the 5 December UTC day is complete (final edition, news to 10:53 UTC, 6 December 2026).

Drawn entirely by `main.py` (Python 3.13, standard library only) from a small baked Playfair Display Bold glyph blob; the PNG is written with `zlib` and `struct`. No network, no image libraries.

Region counts: Asia 7 · Americas 11 · Europe 5 · Middle East 9 · Africa 5 · Oceania 1 · Global 2 = 40 stories.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png` (or `/output/entry.png` when run in the grader container). The program is deterministic: repeated runs produce byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=y5hkb35z&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
