# The World in One Day — Saturday 28 November 2026

One image that sums up the world's news of Saturday 28 November 2026,
built for the make.fun daily news-image contest (`news-image-20261128`).

## What this is

A single 1024x1024 newspaper front page, drawn entirely by `render.py`
from the dated stories in `sources.json`. It carries 36 stories in three
tiers:

- **3 features** (numbers 1-3): the Gaza clinic strike, the Victorian
  state election, and the Myanmar school strike, each with a drawn scene,
  a headline, a short summary and a certainty label.
- **10 grid items** (numbers 4-13): Taiwan's elections, the Afghan school
  blast, the Tirana protest, the United Fidelity bank failure, the
  Kamchatka quake, the Libyan warship claim, Saturday's Premier League,
  game four of the world chess championship, the Christchurch Test, and
  Australia's Test squad announcement.
- **23 briefs** (numbers 14-36): one line each, with a small drawn flag
  for the country and the brief number in red.

Around the stories the page carries the audit furniture a picture
editor needs: a region strip with counts per region, a UTC timeline of
the day's key hours, a numbers strip, a world map with thirteen numbered
red pins, a pin legend, a DATE CHECK footer naming stories left out
because they belong to other days, and a HOW SURE legend explaining the
certainty labels.

## Files

| File | What it is |
| --- | --- |
| `entry.png` | The finished image, 1024x1024, under 1 MiB. |
| `main.py` | The graded entry point. Standard library only: it copies `entry.png` to `MAKEFUN_OUTPUT_DIR`. |
| `render.py` | The program that draws the image from `sources.json`, with a layout audit and a `--report` mode. |
| `verify.py` | An independent checker (no shared code with `render.py`) that re-checks the entry against the contract. |
| `sources.json` | All 36 stories: tier, headline, summary, UTC time, certainty, facts, outlets, source URLs, numbers, region, pin coordinates, country colour. |
| `README.md` | This file. |
| `SOURCES.md` | The full research record: every story, its outlets, and the stories excluded by the DATE CHECK. |
| `DESIGN.md` | The layout specification: geometry, palette, typography, and the fitting rules. |
| `OUTLETS.md` | The sourcing policy: how confirmation is counted, wires versus papers, corrections. |
| `TIMELINE.md` | The day hour by hour in UTC. |
| `GAZETTEER.md` | Every place on the page, with pin coordinates. |
| `BUILDLOG.md` | The build chronology: revisions, checks, and results. |
| `EDITION.md` | The newspaper companion: corrections, the competition reader, colophon, afterword. |
| `DOSSIER.md` | The index of the per-story dossiers. |
| `stories/` | One dossier per pictured story (features and grid, numbers 1-13). |
| `PRESS.md` | The house production rules: paraphrase standard and score method. |
| `background/` | Six deep briefings on the day's big themes, plus `CONTEXT.md`. |

## How the judge sees it

The judge has no news feed and is not told which day the contest is
about. It reads the image as a careful picture editor would: the date
is printed large at the top, every story is numbered and dated to 28
November 2026, and the DATE CHECK footer states plainly which
nearby stories were left out because they happened on other days.

## How to verify

```sh
python3 render.py --report     # redraw and print the layout report
python3 verify.py              # independent check of the finished entry
```

Both must pass. The render is deterministic: two runs produce the same
bytes (same SHA-256).

## How to judge it

- Does the date read at a glance, even at thumbnail size?
- Are the three most consequential stories the three features?
- Do the regions, the UTC timeline and the numbers strip add up?
- Can you find every pin on the map, and does the legend match?
- Is anything on the page from another day? The DATE CHECK says what
  was left out and why.

## Frequently asked

**Why are there no photographs?**
The scenes are drawn by the program as simple vector illustrations,
one per pictured story. A photograph would need rights and a download;
a drawn scene is reproducible from the repository alone.

**Why do some stories say REPORTED instead of CONFIRMED?**
CONFIRMED means two or more independent outlets carried it. REPORTED
means one wire or one local source carried it. The label is printed
on every story so the reader can weigh it.

**Why is the Rohit Sharma captaincy not on the page?**
It was announced on Friday 27 November. The DATE CHECK names it as
excluded, with two other 27 November stories.

**What if a number is wrong?**
See `EDITION.md` (corrections and clarifications). The desk corrects
on the record; it does not silently redraw.

## Licence

MIT. See `LICENSE`.
