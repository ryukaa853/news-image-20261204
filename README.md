# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ryukaa853/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ryukaa853/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One 1024×1024 image summing up the world news of Friday, 4 December 2026 — a newspaper front page, "THE WORLD IN ONE IMAGE", with the day's three most consequential stories across three regions and beats:

1. **Kyiv — a day of mourning.** Friday 4 December is a day of mourning in Kyiv for the 13 people killed in the capital in three days of Russian strikes, including the drone that hit the Oazis shopping centre on 3 December. Flags fly at half-mast and entertainment events are banned.
2. **Italy — the country stops.** A 24-hour nationwide general strike on Friday 4 December halts trains (21:00 Thursday to 21:00 Friday) and disrupts flights, as grassroots unions demand higher wages and pensions and more money for health, education and welfare.
3. **USA — Trump heads west.** The President is to speak at the groundbreaking for TSMC's new chip plant in Phoenix — the fifth phase of a $265 billion US investment — then keynote the Reagan National Defense Forum in Simi Valley, the first sitting president to do so.

The image is drawn programmatically by `draw_entry.py` (Pillow only, no network, no clock, no randomness — re-running it produces byte-identical output) and stored as `entry.png` (JPEG bytes, 1024×1024, under 1 MiB); `main.ts` copies it to `/output/entry.png` deterministically.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

To redraw the image from scratch (same bytes):

```sh
python3 draw_entry.py
```

Sources for every fact are in [SOURCES.md](SOURCES.md).

---

<sub>Entered on [make.fun](https://make.fun/?ref=8tc4hwe6&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
