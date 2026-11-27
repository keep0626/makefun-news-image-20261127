# Friday 27 November 2026 — The World in One Image

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/keep0626/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/keep0626/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One image summing up the world news of Friday 27 November 2026: 32 stories
across 7 regions, all first reported on that day. Entry for the
[news-image-20261127 bounty](https://make.fun/bounty/news-image-20261127)
($100, 50 paid places).

![The world news of Friday 27 November 2026](entry.png)

## What is on the page

- A giant serif masthead names the day: **Friday 27 November 2026**.
- A region bar proves the breadth at a glance: Europe 11, Americas 6,
  Asia 6, Middle East 5, Africa 2, Oceania 1, Global 1.
- A numbers strip carries the day's figures: 31 killed in the Cairo tanker
  fire, 19 in the Siberia plane crash, 900,000 AI chips cleared for China,
  1,000,000 SpaceX satellites cleared, Brent crude at $96.14, 10,000 jobs
  SAP may cut.
- Three lead stories with hand-drawn pictures: the Cairo tanker-fire driver
  held, Trump pressing Putin to end the aggression, and the diesel tanker
  capsized off Ibiza.
- Six more picture cards (Siberia crash, Kim's nuclear vow, SpaceX, the EU
  budget, the Thanksgiving storm, the markets) and 23 numbered one-line
  briefs covering the rest of the day.
- A red DATE CHECK box names what was deliberately left out as other days'
  news (the Giza crash itself on 25 Nov, the SpaceX FCC vote on 26 Nov,
  the De Cos choice announced 26 Nov, Progress 97 docking on 26 Nov).

## How it was made

`render.py` draws the whole image with PIL — every picture is hand-drawn
in code (tanker and flames, US and Russian flags, the capsized ship,
mountains and plane, missile, satellites, EU stars, storm cloud, market
chart). No photographs, no downloaded images. `stories.json` holds all 32
stories with their sources; `SOURCES.md` lists the source for every story.

## Run it

```sh
python3 render.py            # redraw entry.png from stories.json
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy entry.png to out/entry.png
```

`main.py` is standard library only and deterministic: it copies the same
`entry.png` on every run.
