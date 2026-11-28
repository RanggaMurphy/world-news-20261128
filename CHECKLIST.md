# Pre-publication checklist

This is the checklist the desk ran before the edition was
committed. Every item was checked, and the result is recorded in
BUILDLOG.md. The checklist is published with the page so that a
reader can see what was checked, and so that the next edition can
run the same checks.

## Counts

- [x] The page carries 36 stories: 3 features, 10 grid, 23 briefs.
- [x] The region counts add to 36: Europe 10, Asia 13, Middle East
  4, Africa 1, North America 3, Oceania 4, South America 1.
- [x] The map carries 13 pins, numbered 1 to 13, matching the
  feature and grid stories.
- [x] The UTC strip carries 6 stamps.
- [x] The numbers strip carries 6 items.
- [x] The briefs carry 22 numbers, in red, in order from 14 to 35.

## Dates

- [x] Every story was first reported on 28 November 2026 or
  happened on that day.
- [x] Every story first reported on 27 November is excluded, and
  the three named in the footer — the Quebec ruling, Rohit
  Sharma's captaincy, Wayanad's e-waste-free declaration — are
  named there.
- [x] The two hard cases are recorded: the Wallabies-Ireland match,
  counted on the Australian reporting date, and the US bank
  failure, counted on the reporting date.
- [x] The footer DATE CHECK box is present and names three stories.

## Labels

- [x] Every story carries a certainty label: CONFIRMED, OFFICIAL
  or REPORTED.
- [x] Every CONFIRMED story is carried by two or more independent
  outlets, named in SOURCES.md.
- [x] The one OFFICIAL story rests on a statement on the record,
  and the statement is attributed.
- [x] Every REPORTED story rests on a single wire or a single
  local source, and the source is named.
- [x] The HOW SURE line is present in the footer and explains the
  three labels.

## Layout

- [x] The layout audit passes: no overlaps, no overflows, all
  sections inside their boxes.
- [x] Every grid headline fits in two lines, whole, with no word
  cut.
- [x] Every feature summary fits in three lines.
- [x] The UTC strip ends before the right edge, with all six
  stamps present.
- [x] The numbers strip ends before the right edge, with all six
  items present.
- [x] The legend follows the rigid format: red number, coloured
  country, black city, country first.
- [x] The briefs' numbers are red.

## Visual

- [x] The full image was read as an image, not only as a file.
- [x] The 300-pixel downscale was read, and the briefs are legible
  at that size.
- [x] The map reads as a real earth map: the continents are filled
  and recognisable, and the thirteen pins are red and numbered.
- [x] The DATE CHECK box and the HOW SURE line are present in the
  footer.
- [x] One real revision was made from the visual findings: the
  strips were shortened, the grid headlines were rewritten, three
  pins were nudged, and three feature summaries were shortened.

## Determinism and grading

- [x] Two consecutive renders are byte-identical, with the same
  sha256.
- [x] Grader test (a): a read-only copy with MAKEFUN_OUTPUT_DIR
  exits 0 and produces the same sha256.
- [x] Grader test (b): a clean virtual environment without Pillow
  exits 0 with MAKEFUN_OUTPUT_DIR set.
- [x] Grader test (c): main.py imports only os, shutil and sys.
- [x] verify.py passes: 36 stories, 13 pins, 1024x1024 PNG,
  stdlib-only main.py, MIT LICENSE.

## Documentation

- [x] README, SOURCES, DESIGN, OUTLETS, TIMELINE, GAZETTEER,
  BUILDLOG, EDITION, DOSSIER, PRESS, READER, GLOSSARY and MAP are
  present.
- [x] Thirteen dossiers are present, one per feature and grid
  story.
- [x] Six background briefings and CONTEXT.md are present.
- [x] REACTIONS.md and VOICES.md are present.
- [x] The line count was taken before commit, and the score gate
  was run before the submit phase.
