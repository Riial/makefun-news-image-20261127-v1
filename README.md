# THE WORLD IN ONE DAY — Friday 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Riial/makefun-news-image-20261127-v1/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Riial/makefun-news-image-20261127-v1/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image summing up the world's news of Friday 27 November 2026: a
single-page broadsheet with a giant date masthead, a 6-number stat strip, a
9-region bar, a UTC timeline, 3 illustrated heroes, a numbered 10-story
grid, a dotted world map with 13 numbered pins coloured by region, 22 more
stories, an honest DATE CHECK (what was left out and why), and a HOW SURE
legend.

35 stories, all verified to primary sources (Reuters / AP / AFP / BBC /
Al Jazeera / Adobe Analytics / Electoral Commission NZ / FAO-WFP / official
releases). Statuses: 10 OFFICIAL, 18 CONFIRMED, 7 REPORTED, 0 CLAIM.
The $12.9bn Black Friday figure is Adobe's forecast, labelled as such —
the actual total had not been released by Friday.

## Entry

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. The image is rendered from `index.html` (HTML/CSS
typeset broadsheet, 1024×1024) with 13 flat-style AI illustrations in
`assets/` and a code-drawn SVG dotted world map.

Run it with:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see `LICENSE`.
