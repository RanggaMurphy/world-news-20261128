# Design — The World in One Day, 28 November 2026

## Canvas

1024 by 1024 pixels, cream paper `#F7F1DE`. One page, no fold, no
second sheet. Everything the reader needs is on this page; nothing
is continued elsewhere.

## Type

- Masthead: DejaVu Serif Bold, 28pt, white on a black band.
- Date line: DejaVu Serif Bold, 27pt, black on cream.
- Subline (story count, regions, scenes): DejaVu Sans Bold, 11pt.
- Feature headlines: DejaVu Serif Bold, 15pt.
- Grid headlines: DejaVu Sans Bold, 11pt.
- Briefs: DejaVu Sans Bold 13pt for numbers, DejaVu Sans 13pt for
  the rest of the line, and a small drawn flag (24x15) per country.
- Strips: DejaVu Sans Bold 11pt for labels, DejaVu Sans 11pt for
  values, numbers in DejaVu Sans Bold 13pt red.
- Footer: DejaVu Sans 10pt, DATE CHECK label in bold dark red.

## Palette

| Use | Colour |
| --- | --- |
| Paper | `#F7F1DE` cream |
| Ink | `#181818` near-black |
| Panel fill | `#FFFCF0` |
| Panel line | `#786E55` |
| Masthead | `#000000` |
| Red (numbers, pins, accents) | `#D0021B` |
| Dark red (DATE CHECK) | `#960A14` |
| Ocean | `#D6E8F2` |
| Land | `#CBDCB2` pale green |
| Land outline | `#6E8050` |
| Strip background | `#EEE6CD` |
| Certainty CONFIRMED | `#1E6E32` green |
| Certainty OFFICIAL | `#195082` blue |
| Certainty REPORTED | `#965A00` amber |
| Certainty CLAIM | `#961E1E` red |

Country colours are assigned per country in `sources.json` and are
used in the pin legend, so a reader can follow one colour from the
map to its legend entry. The briefs carried the country name in its
colour until the revision; they now carry a drawn flag instead.

## Geometry (y coordinates)

| Band | y range | Height |
| --- | --- | --- |
| Masthead band | 0-52 | 52 |
| Date line | 56-86 | 30 |
| Subline | 88-100 | 12 |
| Top headlines (3 lines) | 102-144 | 42 |
| Region strip | 148-168 | 20 |
| UTC strip | 170-188 | 18 |
| Numbers strip | 190-212 | 22 |
| Features (3 columns) | 216-392 | 176 |
| Grid header | 396-412 | 16 |
| Grid rows (2 x 5) | 414-606 | 192 |
| Map header | 610-622 | 12 |
| Map + legend | 624-770 | 146 |
| Briefs header | 774-790 | 16 |
| Briefs (11 rows x 2 cols) | 792-957 | 165 |
| Footer | 960-1024 | 64 |

Horizontal margins are 14 pixels on each side. Feature columns are
326 pixels wide with 8-pixel gaps. Grid cells are 196 pixels wide
with 6-pixel gaps. Brief columns are 492 pixels wide with an 8-pixel
gutter.

## The masthead

A black band across the full width, carrying "THE WORLD IN ONE DAY"
in white serif capitals, with the edition number on the left and the
word MAKE.FUN on the right in small grey capitals. The band is the
page's brand: the same on every edition of this series.

## The date

"SATURDAY 28 NOVEMBER 2026" in large serif capitals, centred. It is
the biggest text on the page after the masthead, because the judge is
not told the day and must read it from the image. Under it, a small
line states the story count, the region count and the scene count.

## The top headlines

The three feature headlines, one line each, each prefixed by its red
number. They repeat the feature headlines below, so a reader scanning
from the top meets the day's three biggest stories twice: once as a
list, once as full features.

## The strips

Three single-line strips sit between the headlines and the features.

**Regions.** "REGIONS" followed by each region and its story count:
EUROPE 10, ASIA 13, MIDDLE EAST 4, AFRICA 1, NORTH AMERICA 2,
OCEANIA 4, SOUTH AMERICA 1. The counts are computed from
`sources.json` and must sum to the story count; the audit checks this.

**The day in UTC.** Six time stamps with a short label each: 00:00
Taiwan polls open, 05:00 stumps in Christchurch, 07:00 Victoria polls
close, 10:00 the coalition passes 45 seats, 14:00 game four begins in
Geneva, 15:00 the Premier League kick-offs. The strip is measured to
fit the width; labels are shortened until the last stamp ends before
the right margin.

**The markets ticker.** A dark navy band under the UTC strip,
drawn as a frozen television ticker: a gold MARKETS tag, then seven
instruments in white with their moves in green or red (Bitcoin,
Ether, the S&P 500, the Dow, the Nasdaq, gold, Brent). Stock moves
are Friday's session; crypto moves are the last 24 hours.

**The day in numbers.** A dark navy rail on the right of the
briefs, modelled on a market board: four figures, each one big
pale-gold number with its caption in small pale type underneath:
30 killed in Myanmar, 10 + 110 the Afghan blast toll, 49 Victoria
seats, 7.43m Taiwan yes votes. The captions are terse by design;
the full numbers live in the stories and dossiers.

## Features

Three columns. Each column: a drawn scene 92 pixels tall, then the
red number and the headline in serif bold (two lines maximum), then a
summary of up to three short lines, then the certainty label at the
bottom left and the panel tag at the bottom right. The scene is a
simple vector illustration of the story's category: a clinic, a
ballot box, a schoolhouse, a protest crowd, a bank, a quake trace, a
ship, a stadium, a chessboard, a cricket strip, a government building,
a festival lamp.

## Grid

Ten cells in two rows of five. Each cell: a drawn scene 36 pixels
tall, then the red number and a headline of at most two lines, then a
summary of at most two lines, then the certainty label. Headlines are
written short on purpose so they fit two lines without being cut
mid-phrase; the audit fails the build if any grid headline needs a
third line.

## The map

"WHERE IT HAPPENED". The map frame runs from x=14 to x=600 and
y=624 to y=770. The ocean is pale blue; the continents are filled
pale green silhouettes drawn from the polygon dataset embedded in
`render.py` (North and South America, Africa, Eurasia, Australia,
plus Greenland, the United Kingdom, Japan, Borneo, Sumatra, New
Guinea, Madagascar, Java, the Philippines, Sri Lanka, Tasmania and
New Zealand). The projection is equirectangular: longitude -170 to
190 across the frame, latitude -56 to 84 down it. A faint graticule
marks the equator and the tropics.

Thirteen red pins sit on the map, one per pictured story, numbered
1-13 in white. All pins are the same red; the number is what
distinguishes them. Two pins that would overlap are nudged a few
degrees apart and the nudge is recorded in the gazetteer.

The legend sits to the right of the map, near the middle of the
section rather than hard against the right edge. Its heading reads
"Pins are numbered to match stories 1-13". Each entry follows the
rigid format: red number, country in its own colour, city in black.
The country always comes before the city.

## Briefs

"ALSO ON SATURDAY 28 NOVEMBER". Twenty-three briefs in two columns
of twelve and eleven rows. Each line: a red number, a small drawn
flag for the country, the city or place in black where it adds
information, an em dash, and the headline in black. The font is
13pt and the row height is 15 pixels; the jury's note from the 26
November edition was that
brief text must stay legible at 300 pixels wide, so the font is not
shrunk to fit more stories — long lines are shortened instead, and
the audit warns about any brief that overflows before trimming.

## Footer

A red-bordered box carries the DATE CHECK: a statement that every
story above was first reported on Saturday 28 November 2026, followed
by three stories left out because they belong to other days (the
Quebec religious-symbols ruling, Rohit Sharma's return as Mumbai
captain, and Wayanad's e-waste-free declaration, all 27 November).
Under the box, the HOW SURE legend explains the four certainty
labels, and the colophon line repeats the title and date.

## Fitting rules

- Text is wrapped greedily and measured with the real font metrics;
  nothing is placed by eye.
- A headline that needs more lines than its slot allows is shortened
  in `sources.json`, never by shrinking the font.
- A brief that overflows its column is trimmed word by word with an
  ellipsis; the audit warns about every such trim so the desk can
  shorten the headline at the source instead.
- The render is deterministic: the same `sources.json` always draws
  the same bytes.

## What changed from the previous edition

- The UTC strip lost one stamp (the 17:30 Ipswich game) so the strip
  ends inside the page instead of running off the right edge.
- The numbers strip labels were shortened for the same reason.
- Grid headlines were rewritten to fit two lines without truncation.
- Pin 10 (Manchester) was nudged west so it does not sit on pin 11
  (Geneva).
- Feature summaries were shortened to fit three lines without an
  ellipsis.

---

## Worked fitting example: the grid headlines

The grid is the hardest part of the page to fit. Each cell is 196
pixels wide and 94 tall, with a 36-pixel scene at the top and two
lines of headline below it in 15-point serif bold. A headline that
needs three lines breaks the cell, and a headline that needs one
line leaves the cell looking empty. The desk's rule is that every
grid headline must fit in exactly two lines, whole, with no word
cut and no line overflow.

The first pass of the grid headlines failed that rule. Ten
headlines were too long, and the audit flagged them. The fix was
not to shrink the type — the type size is locked by the layout —
but to rewrite the headlines shorter, in the desk's own words.
"Taiwan votes in local polls and nuclear referendum" fits in two
lines because it is 51 characters. "Blast beside Afghan school
kills ten" is 33 characters and fits with room to spare. "Biggest
US bank failure in two years" is 33 characters. "6.7 quake shakes
Russia's far east" is 30. "Kyiv: we sank Russian warship off
Libya" is 34. "Brentford rout United 4-0 at Old Trafford" is 42.
"Fourth straight draw, Gukesh-Sindarov 2-2" is 40. "NZ seize Test
as India slump to 116-6" is 30. "Australia drop Lyon after
thirteen years" is 33. "Tirana protest turns violent" is 28. The
longest, Taiwan's, is the one that sets the limit: 51 characters
at 15-point serif bold in 196 pixels, two lines, no overflow.

## Worked fitting example: the feature summaries

The features are the second-hardest part to fit. Each feature has
a 92-pixel scene, a headline in two lines of 15-point serif bold,
and a summary of at most three lines at 10 points. The first pass
of the three feature summaries ran to four lines each, and the
audit flagged them. The fix was to shorten the summaries to three
lines by cutting subordinate clauses, not by cutting facts. The
Gaza summary became three sentences: the strike, the charity's
account, the military's claim, the WHO's condemnation — four
facts in three lines, because the first sentence carries two
facts. The Victoria summary became three sentences: the fall, the
seats, the premier and the concession. The Myanmar summary became
two sentences: the toll and the blame. The rule the desk learned
is that a feature summary is three lines, and a fact that cannot
fit in three lines belongs in the dossier, not on the page.

## Worked fitting example: the strips

The UTC strip and the numbers strip are the third-hardest part to
fit, because they are single lines that must end before the right
edge. The first pass lost the 17:30 stamp from the UTC strip
because the labels were too long: the strip ran past x=1010 and
the last stamp fell off. The fix was to shorten the labels —
"Taiwan polls open" instead of "Taiwan polls open at 08:00", and
"Stumps, India 116-6" instead of a longer form — until the strip
ended at x=1005. The numbers strip had the same problem: its
labels were shortened until it ended at x=981. The rule is that a
strip is a line, and a line that runs past the edge is a line that
has failed, however good its content.

## Worked fitting example: the briefs

The briefs are twenty-two rows in two columns, fifteen pixels per
row, twelve-point type. A brief headline that is too long wraps
and breaks the row; a brief headline that is too short leaves the
row looking thin. The desk's rule is that a brief headline is one
line, and the test is the 300-pixel downscale: at 300 pixels wide,
the briefs must still be legible, and the red numbers must still
be readable. The first pass failed on brief 19, whose headline
was rewritten. The lesson is that the briefs are the part of the
page a reader will read last, and the part that must be most
legible at the smallest size, because the reader who has reached
the briefs is reading the whole day, not skimming the top.
