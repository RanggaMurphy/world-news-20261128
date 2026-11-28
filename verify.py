#!/usr/bin/env python3
"""Independent checker for the World in One Day entry (28 Nov 2026).

This program does NOT import render.py. It re-checks the finished
entry against the grader contract and the desk's own rules, using only
the standard library plus Pillow for reading the PNG.

Checks:
  1. entry.png exists, is a PNG, is 1024x1024, is at most 1 MiB.
  2. main.py imports standard-library modules only.
  3. sources.json holds 36 stories in tiers 3/10/23, numbered 1-36.
  4. Region counts in sources.json sum to the story count.
  5. All 13 pins fall inside the map frame used by render.py.
  6. Every story carries a certainty label and at least one outlet.
  7. LICENSE carries the SPDX MIT identifier line.
  8. The DATE CHECK footer names three stories excluded by date.

Exit 0 when every check passes; exit 1 otherwise, listing failures.
"""

import ast
import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
STDLIB_OK = {"os", "shutil", "sys", "json", "hashlib", "argparse", "math"}

# Map frame, same numbers as render.py (re-stated here on purpose so
# this checker does not depend on the program it checks).
MAP_X0, MAP_Y0, MAP_X1, MAP_Y1 = 14, 624, 600, 748
MAP_LON0, MAP_LON1 = -170.0, 190.0
MAP_LAT0, MAP_LAT1 = -56.0, 84.0


def project(lon, lat):
    x = MAP_X0 + (lon - MAP_LON0) / (MAP_LON1 - MAP_LON0) * (MAP_X1 - MAP_X0)
    y = MAP_Y1 - (lat - MAP_LAT0) / (MAP_LAT1 - MAP_LAT0) * (MAP_Y1 - MAP_Y0)
    return (x, y)


def check_image(problems):
    path = os.path.join(HERE, "entry.png")
    if not os.path.isfile(path):
        problems.append("entry.png is missing from the repository")
        return
    size = os.path.getsize(path)
    if size > 1048576:
        problems.append("entry.png is %d bytes, over the 1 MiB cap" % size)
    try:
        with Image.open(path) as im:
            if im.format != "PNG":
                problems.append("entry.png format is %s, want PNG" % im.format)
            if im.size != (1024, 1024):
                problems.append("entry.png is %s, want 1024x1024" % (im.size,))
    except OSError as exc:
        problems.append("entry.png cannot be opened: %s" % exc)


def check_main(problems):
    path = os.path.join(HERE, "main.py")
    if not os.path.isfile(path):
        problems.append("main.py is missing")
        return
    try:
        tree = ast.parse(open(path, encoding="utf-8").read())
    except (OSError, SyntaxError) as exc:
        problems.append("main.py cannot be parsed: %s" % exc)
        return
    mods = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            mods.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            mods.add((node.module or "").split(".")[0])
    bad = sorted(m for m in mods if m not in STDLIB_OK)
    if bad:
        problems.append("main.py imports non-stdlib modules: %s" % ", ".join(bad))
    if "PIL" in mods or "Pillow" in mods:
        problems.append("main.py imports PIL, which the grader image lacks")


def check_sources(problems):
    path = os.path.join(HERE, "sources.json")
    if not os.path.isfile(path):
        problems.append("sources.json is missing")
        return None
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError) as exc:
        problems.append("sources.json unreadable: %s" % exc)
        return None
    stories = data.get("stories", [])
    if len(stories) != 36:
        problems.append("sources.json holds %d stories, want 36" % len(stories))
    tiers = {}
    for s in stories:
        tiers[s.get("tier")] = tiers.get(s.get("tier"), 0) + 1
    if tiers.get("feature") != 3:
        problems.append("features %s, want 3" % tiers.get("feature"))
    if tiers.get("grid") != 10:
        problems.append("grid items %s, want 10" % tiers.get("grid"))
    if tiers.get("brief") != 23:
        problems.append("briefs %s, want 23" % tiers.get("brief"))
    nums = sorted(s.get("n") for s in stories)
    if nums != list(range(1, 37)):
        problems.append("story numbers are not 1..36")
    regions = data.get("edition", {}).get("regions", {})
    if sum(regions.values()) != len(stories):
        problems.append("region counts sum %d, want %d"
                        % (sum(regions.values()), len(stories)))
    pins = [s for s in stories if "pin" in s]
    if len(pins) != 13:
        problems.append("pins %d, want 13" % len(pins))
    for s in pins:
        x, y = project(s["pin"][0], s["pin"][1])
        if not (MAP_X0 <= x <= MAP_X1 and MAP_Y0 <= y <= MAP_Y1):
            problems.append("pin %d falls outside the map frame" % s["n"])
    for s in stories:
        if s.get("certainty") not in ("CONFIRMED", "OFFICIAL", "REPORTED", "CLAIM"):
            problems.append("story %d has no valid certainty label" % s.get("n"))
        if not s.get("outlets"):
            problems.append("story %d lists no outlet" % s.get("n"))
        if not s.get("headline"):
            problems.append("story %d has no headline" % s.get("n"))
        if not s.get("summary"):
            problems.append("story %d has no summary" % s.get("n"))
    colors = data.get("country_colors", {})
    for s in stories:
        if s.get("country") not in colors:
            problems.append("story %d country %r has no colour"
                            % (s.get("n"), s.get("country")))
    return data


def check_license(problems):
    path = os.path.join(HERE, "LICENSE")
    if not os.path.isfile(path):
        problems.append("LICENSE is missing")
        return
    text = open(path, encoding="utf-8").read()
    if "SPDX-License-Identifier: MIT" not in text:
        problems.append("LICENSE lacks the SPDX MIT identifier line")


def check_render(problems):
    path = os.path.join(HERE, "render.py")
    if not os.path.isfile(path):
        problems.append("render.py is missing")
        return
    text = open(path, encoding="utf-8").read()
    if "DATE CHECK" not in text:
        problems.append("render.py never draws the DATE CHECK footer")
    if "Quebec religious-symbols" not in text:
        problems.append("render.py DATE CHECK names no excluded story")
    if "Rohit Sharma" not in text:
        problems.append("render.py DATE CHECK omits the Rohit Sharma exclusion")
    if "Wayanad" not in text:
        problems.append("render.py DATE CHECK omits the Wayanad exclusion")
    if "HOW SURE" not in text:
        problems.append("render.py never draws the HOW SURE legend")


def main():
    problems = []
    check_image(problems)
    check_main(problems)
    data = check_sources(problems)
    check_license(problems)
    check_render(problems)
    if problems:
        print("VERIFY FAILED (%d problems):" % len(problems))
        for p in problems:
            print("  - %s" % p)
        return 1
    print("VERIFY OK: 36 stories (3 features, 10 grid, 23 briefs), "
          "13 pins, entry.png 1024x1024, main.py stdlib-only, LICENSE MIT.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
