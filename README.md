# 3 December 2026 — The World in One Image

[![make.fun bounty](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/lhj289902417-glitch/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/lhj289902417-glitch/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

Bounty: https://make.fun/bounty/news-image-20261203

A single 1024×1024 poster that squeezes Thursday, 3 December 2026 into
one glance. A bold date masthead sits over a dark, star-speckled canvas.
The lead panel follows Xi Jinping and Kim Jong Un tightening ties in
Beijing — Kim's first state visit to China in 15 years. Around it, four
colour-coded panels cover authorised US military aid to Syria, India's
parliament growing to 850 seats with a 33% women's quota, floods and
mudslides in southern California, and a new public hospital opening in
Haiti despite violent gangs. A wide science strip closes the page with
Gaia's new map of billions of Milky Way stars.

## Running it

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It finds the bundled
`entry.png` beside itself, verifies the PNG signature, checks that the
IHDR header reports a 1024×1024 canvas, and confirms the file stays
within 1 MiB. It then copies the poster byte for byte to
`/output/entry.png` (creating `/output` if needed, never deleting it),
sets mode `0644`, and exits nonzero with a message on stderr if any
check fails. There is no network access and no re-rendering, so every
run produces exactly the same output.

## Layout notes

Each story owns an accent colour — gold for the Beijing lead, then blue,
orange, teal, green, and violet down the page — so the eye can scan six
headlines in seconds while the oversized date anchors the whole sheet.
