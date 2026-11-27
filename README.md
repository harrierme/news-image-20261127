# The World in One Page — Friday 27 November 2026

[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261127-blue)](https://make.fun/bounty/news-image-20261127)
[![stories](https://img.shields.io/badge/stories-40-red)](https://make.fun/bounty/news-image-20261127)
[![prize](https://img.shields.io/badge/prize-%24100-green)](https://make.fun/bounty/news-image-20261127)

One image summing up the world's news of **Friday 27 November 2026**:
**40 stories · 7 regions · 12 fields**, every one first reported that Friday.

## What's on the page

- Masthead: "FRIDAY 27 NOVEMBER 2026" + story/region/field counts
- 4 big illustrated leads: EU summit fails on the €45bn Ukraine loan;
  two Italians killed in Kuwait drone debris; hackers breach US Air Force
  Cloud One; New Zealand's coalition one seat short
- 10 illustrated cards (nos. 5–14) with trust label + named source each
- World map "WHERE IT HAPPENED" with numbered pins 1–40
- "THE DAY IN UTC" — 7 timed slots; "THE DAY IN NUMBERS" — 6 big figures
- Briefs 15–40, one line each, nothing truncated
- "DATE CHECK" — stories deliberately left out (wrong date) + "Not yet"
- Footer with sources and the trust-label legend; all art is original drawings

## How it was built

`stories.py` holds the 40 hand-shortened stories, UTC slots, numbers,
date-check items and map pins. `render.py` draws the whole 1024×1024 front
page with Pillow (original scenes, no photos) and writes `entry.png`.
`main.py` copies `entry.png` to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR`).

```sh
python3 render.py        # rebuild entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Entry

Competition: [news-image-20261127](https://make.fun/bounty/news-image-20261127)
on [make.fun](https://make.fun) — "Sum up 27 November's world news in one image".
