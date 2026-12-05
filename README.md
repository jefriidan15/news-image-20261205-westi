# The World — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/jefriidan15/news-image-20261205-westi/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/jefriidan15/news-image-20261205-westi/reward.svg)](https://make.fun/bounty/news-image-20261205)

A one-page newspaper front page summing up **Saturday 5 December 2026** in a
single image: the lead story is the deadly Russian airstrikes on Kyiv
(25 killed, German embassy damaged), with six further stories across regions
and fields — the Sarov nuclear-centre fire, India's repo-rate hold at 6%,
Kim Jong Un's China visit, the UN's $2.8B Horn of Africa appeal, Bitcoin
falling below $50,000, and four cheetah cubs born at Kuno, India.

## How it works

- `gen_image.py` draws the 1024×1024 front page with Pillow
  (masthead, lead story with a drawn night scene, six story tiles, footer
  ticker). It is fully deterministic — no randomness, no network.
- `main.py` (the entry program, Python stdlib only) copies the pre-built
  `entry.png` to the output directory (`$MAKEFUN_OUTPUT_DIR`, default
  `/output`).

## Reproduce

```sh
python3 gen_image.py        # writes entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Both runs of `main.py` write identical bytes to `/output/entry.png`.
