# How to read this page

This page is a front page, not a feed. It is built to be read the
way a newspaper front page is read: from the top, in order, with the
eye landing first on the biggest stories and then working down to
the rest of the day. Everything on the page is dated 28 November
2026, and everything on it was first reported on that day or
happened on it. Nothing from 27 November is on the page except in
the DATE CHECK box at the bottom, which names three stories that
looked like today's news but were not.

## The order of the page

The page opens with the masthead and the date line. Below that are
three headlines, the three stories the desk judged the most
important of the day: a strike on a clinic in Gaza City, the fall
of a twelve-year government in Victoria, and a strike on a school
in Myanmar. Then come three strips that tell the reader, at a
glance, what the day contained: the regions the stories came from,
the hours at which the day turned, and the numbers that mattered.
Then the three feature stories, each with a drawn scene, a headline
and a summary. Then the grid: ten stories, two rows of five, each
with a small scene and a headline. Then the map, with thirteen red
pins and a legend. Then twenty-two briefs in two columns. Then the
footer, with the DATE CHECK and the HOW SURE key.

## What the numbers mean

Every story on the page carries a number from 1 to 35. The numbers
are the desk's filing system: story 1 is the lead, stories 2 and 3
are the other features, stories 4 to 13 are the grid, stories 14
to 35 are the briefs. The map pins carry the same numbers, so a
reader who sees a pin in Australia can find story 2 in the features
and story 13 in the grid. The briefs carry their numbers in red so
that the eye can follow them down the columns. The numbers are not
a ranking beyond the tiers: within the grid, the order is the order
the desk laid the page, not a judgement that story 4 matters more
than story 13.

## What the colours mean

Each story is coloured by its country, and the colour is the same
wherever the story appears: in the feature label, in the grid cell,
in the brief line, and in the map legend. The palette is defined at
the top of sources.json, and it is the same palette the map uses.
A reader who learns that Australia is dark green will find
Australia dark green everywhere. The map pins are red, all thirteen
of them, because a pin has to stand out against the filled
continents, and red is the colour that does it on every screen and
in print.

## What the labels mean

Every story carries a certainty label. CONFIRMED means two or more
independent outlets carried it. OFFICIAL means it rests on a
statement made on the record. REPORTED means a single wire or a
single local source carried it. The labels are explained in the
HOW SURE line in the footer, and the evidence behind each label is
in SOURCES.md, story by story. The labels are the desk's promise:
the reader can see, for every story, how sure the desk is, and can
check the work.

## What the strips mean

The region strip counts the stories by region: Europe 10, Asia 13,
the Middle East 4, Africa 1, North America 2, Oceania 4, South
America 1. The counts add to 35, the number of stories on the page,
and the audit in render.py checks that they do. The UTC strip gives
six hours at which the day turned: midnight in Taiwan, stumps in
Christchurch, the polls closing in Victoria, the coalition passing
45 seats, game four in Geneva, and the Premier League kicking off.
The numbers strip gives six numbers that sum up the day: thirty
killed in Myanmar, ten killed and more than a hundred wounded in
Afghanistan, forty-nine seats in Victoria, two-all in Geneva, a
6.7 quake in Kamchatka, and 7.43 million yes votes in Taiwan.

## How to check the page

The page is checkable. SOURCES.md gives the outlets, the facts and
the confirmation matrix for every story. The dossiers in stories/
give the evidence story by story, with the headline taken apart
phrase by phrase. The briefings in background/ give the context
behind the day's six big themes. TIMELINE.md gives the day hour by
hour. GAZETTEER.md gives every place on the page. A reader who
doubts a story can follow it from the page to the dossier to the
source, and the trail is complete: nothing on the page is asserted
without a source named somewhere in the package.

## What the page does not do

The page does not carry opinion. It does not endorse a party, a
government or a claim. Where a story is a claim — Kyiv's claim
about a warship, Tehran's claim about tankers — the page says whose
claim it is. Where the sources give a minimum, the page says "at
least". Where the sources give a range, the page gives the range.
Where no toll was published, the page reports none rather than
guessing. Where a seat was projected but not declared, the page
says projected, not won. These are not hedges; they are the rules
of the desk, and they are applied the same way to every story.

## Who the page is for

The page is for a reader who missed the day and wants to know what
happened, in order, with the evidence attached. It is not for a
reader who wants to be told what to think. The desk's job is to
gather the day, sort it, check it, and lay it out so that the
reader can see it whole. The reader's job is to read it, check it
if they wish, and decide what it means.
