# Friday 4 December 2026: The World in One Image

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/exp761/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/exp761/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the [news-image-20261204 bounty](https://make.fun/bounty/news-image-20261204):
sum up the world's news of Friday 4 December 2026 in one image.

## What it is

A newspaper front page drawn 100% by code. `main.py` (Python 3, Pillow)
draws a 1024×1024 PNG:

- **Masthead** — "Friday 4 December 2026", with the day's dateline.
- **3 headline stories** — tankers hit by mines in the Strait of Hormuz,
  the global AI sell-off in markets, and the Russian strike on a Kyiv
  shopping centre — each with a code-drawn illustration.
- **30 briefs** — the day in brief, numbered 01–30 across world news,
  markets, tech, space, health, climate, sport and culture, each with a
  one-line summary.
- **Sources footer** — AP, Reuters, Bloomberg, Wall Street Journal, BLS,
  OECD, UN, Spaceflight Now and others.

No photographs, no imported images, no network at run time. The program is
deterministic: two runs write byte-identical PNGs.

## Run it

```sh
python3 main.py            # writes entry.png next to main.py
python3 main.py out.png    # writes to the given path
```

In the make.fun harness it writes `/output/entry.png`.

## Files

- `main.py` — the whole program: data, layout, icons, rendering.
- `entry.png` — the rendered front page (1024×1024, ~187 KB).
- `fonts/` — DejaVu Sans / DejaVu Serif (Bitstream Vera license, see
  `fonts/LICENSE`), bundled so the render is identical everywhere.

## Stories covered

Headlines: Hormuz tanker mines; global AI sell-off; Kyiv shopping-centre
strike. Briefs include the Houthi strike on a Saudi base, Germany's IRIS-T
missiles for Ukraine, the Gaza stabilisation force, Kim Jong Un's return
from China, González's return to Venezuela, the Gambia election, the US
jobs stall (-6,000), Bitcoin's 28-month low, Big Tech's post-quantum
pledge, India's jumbo rate hike, Anthropic's Nasdaq-100 fast-track,
SpaceX's Canadian radar satellites, bird flu in US dairy workers, the
record El Niño, the Big 12 final, Art Basel, The Odyssey's Critics Choice
record, Warren Buffett's burial, and YouTube's AI-music royalty change.
