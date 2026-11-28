# The map — how to read the thirteen pins

The map sits in the middle of the page, between the grid and the
briefs, and it is the only part of the page that shows the whole
day at once. Thirteen red pins mark the thirteen stories the page
gives room to: the three features and the ten grid stories. The
briefs have no pins, because a map with thirty-five pins would be
unreadable. The map's job is to show where the day happened, and
to let a reader who sees a pin find the story that goes with it.

## The projection

The map is drawn on an equirectangular projection: longitude runs
from -170 to 190 across the frame, latitude from -56 to 84 down
it. The frame runs from x=14 to x=600 and from y=624 to y=770 on
the 1024-pixel page. The projection is not the prettiest — it
stretches the far north and the far south — but it is the honest
one for a page that must show the whole world in 586 by 146
pixels: every place on earth appears once, in the right place
relative to every other place, and no continent is cut in half.

## The continents

The continents are drawn as filled polygons, not as outlines. The
dataset in render.py holds the polygons for North America, South
America, Africa, Eurasia and Australia, plus twelve islands:
Greenland, Iceland, the British Isles, Madagascar, Sri Lanka,
Borneo, Sumatra, Java, New Guinea, New Zealand's two islands, and
Tasmania. The polygons are simplified — they are recognisable, not
exact — because a 586-pixel-wide map cannot carry coastline
detail, and because the map's job is orientation, not navigation.
A reader who looks at the map should see the earth: the Americas
on the left, Europe and Africa in the middle, Asia on the right,
Australia at the bottom right. The visual check confirmed that the
continents read as a real earth map, not as abstract shapes.

## The pins

Thirteen pins, numbered 1 to 13, in red. The numbers match the
story numbers on the page, so pin 1 is the Gaza clinic strike, pin
2 is the Victoria election, pin 3 is the Myanmar school strike,
and so on through pin 13, the Australia squad. The pins are drawn
as red circles with white numbers, large enough to read at full
size and at the 300-pixel downscale. Three pins were nudged from
their first positions after the visual check: pin 2, Melbourne,
was moved to 144.6 east, 37.6 south so that it sits on the city
rather than in the sea; pin 10, Manchester, was moved west to
-3.0 east, 54.8 north so that it sits on the city rather than on
the Irish Sea; pin 13, Melbourne again, was moved to 146.6 east,
38.6 south for the same reason. The nudges are recorded in the
dossiers and in BUILDLOG.md.

## The legend

The legend sits beside the map, and its format is rigid: a red
number, a coloured country name, and a black city name, with the
country always first. The format is rigid because the legend is
the key to the map, and a key that changes shape from line to line
is not a key. The country names are coloured with the same palette
as the stories, so that a reader who has learned the palette from
the features can read the legend without thinking. The cities are
black, because the city is the place and the colour is the country,
and the two must not be confused.

## What the map does not show

The map does not show the briefs. It does not show the stories
that were excluded by the DATE CHECK. It does not show the places
where nothing happened on 28 November, because a map of the whole
world with thirteen pins is a map of the day, and a map with
thirty-five pins and twenty exclusions would be a map of nothing.
The map's omissions are deliberate: the briefs are listed below
it, the exclusions are listed in the footer, and the map is left
to do the one job it can do well, which is to show where the
thirteen biggest stories of the day happened.
