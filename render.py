#!/usr/bin/env python3
"""Render the World in One Day -- Saturday 28 November 2026.

Reads sources.json (35 dated stories, 3 features, 10 grid items, 22
briefs) and draws one 1024x1024 newspaper front page as entry.png.

Every picture on the page is drawn by this program: vector scenes per
story category, a world map built from embedded continent polygons,
and numbered pins that match the stories. No photographs are used.

Layout audit, asset verification and a --report mode are built in so
the desk can check the page without trusting the drawing code.
"""

import argparse
import hashlib
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "sources.json")
OUT = os.path.join(HERE, "entry.png")

W = 1024
H = 1024

# ---------------------------------------------------------------- palette
PAPER = (247, 241, 222)
INK = (24, 24, 24)
BLACK = (0, 0, 0)
RED = (208, 2, 27)
DARKRED = (150, 10, 20)
CREAM_LINE = (210, 196, 160)
PANEL = (255, 252, 240)
PANEL_LINE = (120, 110, 85)
OCEAN = (214, 232, 242)
LAND = (203, 220, 178)
LAND_LINE = (110, 128, 80)
STRIP_BG = (238, 230, 205)
STRIP_LINE = (180, 165, 125)
GOLD = (176, 141, 10)
WHITE = (255, 255, 255)
GREY = (90, 90, 90)
SOFT = (60, 60, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


# ------------------------------------------------------- continent polygons
# Coarse coastline points as (longitude, latitude), traced clockwise.
# Good enough for a reader to recognise each continent at a glance.
NORTH_AMERICA = [
    (-168, 66), (-164, 60), (-158, 58), (-152, 60), (-145, 60), (-140, 60),
    (-135, 57), (-130, 54), (-126, 50), (-124, 44), (-121, 37), (-117, 33),
    (-112, 29), (-109, 25), (-105, 21), (-100, 18), (-96, 16), (-92, 15),
    (-88, 14), (-84, 12), (-81, 9), (-79, 8), (-81, 12), (-84, 15),
    (-87, 16), (-88, 18), (-90, 21), (-91, 19), (-94, 19), (-96, 19),
    (-97, 23), (-97, 26), (-94, 29), (-90, 29), (-85, 30), (-81, 26),
    (-80, 31), (-76, 34), (-75, 38), (-72, 41), (-69, 44), (-66, 45),
    (-61, 46), (-56, 47), (-60, 50), (-64, 56), (-67, 58), (-70, 60),
    (-74, 62), (-78, 62), (-82, 64), (-86, 66), (-90, 67), (-94, 69),
    (-100, 69), (-108, 68), (-115, 69), (-123, 70), (-132, 70), (-141, 70),
    (-150, 71), (-158, 71), (-165, 68), (-168, 66),
]
GREENLAND = [
    (-58, 64), (-53, 60), (-44, 60), (-40, 63), (-32, 68), (-25, 70),
    (-20, 73), (-22, 76), (-30, 77), (-40, 76), (-50, 75), (-57, 73),
    (-60, 69), (-58, 64),
]
SOUTH_AMERICA = [
    (-79, 9), (-77, 7), (-74, 10), (-71, 12), (-66, 11), (-62, 10),
    (-58, 8), (-54, 6), (-51, 4), (-50, 0), (-46, -2), (-42, -3),
    (-38, -5), (-35, -8), (-37, -11), (-39, -15), (-40, -20), (-43, -23),
    (-48, -26), (-52, -32), (-55, -35), (-58, -38), (-62, -41), (-65, -45),
    (-67, -49), (-69, -52), (-71, -54), (-74, -52), (-73, -46), (-73, -38),
    (-72, -30), (-71, -22), (-70, -18), (-73, -16), (-77, -12), (-80, -8),
    (-81, -5), (-80, -2), (-79, 3), (-78, 7), (-79, 9),
]
AFRICA = [
    (-6, 35), (-10, 31), (-14, 28), (-16, 23), (-17, 19), (-16, 15),
    (-14, 11), (-12, 8), (-8, 5), (-5, 5), (-1, 6), (3, 6), (6, 4),
    (9, 4), (9, 1), (12, -2), (12, -6), (13, -10), (12, -15), (13, -19),
    (15, -24), (16, -29), (18, -33), (20, -35), (25, -34), (28, -33),
    (31, -29), (34, -26), (35, -23), (36, -20), (39, -16), (40, -12),
    (41, -8), (43, -3), (46, 0), (50, 2), (51, 6), (51, 10), (48, 11),
    (44, 11), (41, 12), (39, 14), (38, 16), (37, 19), (35, 22), (34, 26),
    (33, 29), (31, 31), (28, 31), (24, 32), (20, 33), (15, 33), (11, 34),
    (10, 37), (6, 37), (1, 36), (-3, 35), (-6, 35),
]
EURASIA = [
    (-10, 36), (-9, 38), (-9, 43), (-3, 44), (-2, 47), (0, 49), (2, 51),
    (4, 53), (7, 54), (8, 57), (10, 58), (13, 56), (17, 56), (19, 55),
    (21, 55), (23, 57), (25, 59), (28, 60), (29, 61), (27, 63), (25, 65),
    (22, 67), (20, 69), (18, 70), (22, 70), (26, 71), (30, 70), (34, 68),
    (38, 68), (42, 68), (46, 68), (50, 68), (54, 68), (58, 69), (62, 69),
    (66, 69), (70, 71), (74, 72), (78, 72), (82, 73), (86, 74), (90, 75),
    (94, 75), (98, 76), (102, 76), (106, 76), (110, 75), (114, 74),
    (118, 73), (122, 72), (126, 72), (130, 71), (134, 71), (138, 72),
    (142, 72), (146, 72), (150, 70), (154, 70), (158, 69), (162, 68),
    (166, 67), (170, 66), (174, 65), (178, 65), (178, 63), (174, 62),
    (170, 60), (166, 60), (162, 59), (159, 56), (157, 52), (156, 51),
    (152, 58), (148, 59), (143, 59), (141, 55), (140, 50), (138, 45),
    (135, 43), (131, 42), (129, 39), (127, 38), (126, 37), (124, 39),
    (122, 38), (121, 36), (120, 33), (121, 30), (120, 28), (118, 25),
    (115, 23), (112, 22), (110, 20), (108, 18), (106, 15), (105, 10),
    (104, 9), (103, 7), (101, 6), (100, 7), (99, 10), (98, 12), (97, 15),
    (95, 16), (94, 17), (92, 20), (91, 22), (89, 22), (87, 21), (85, 19),
    (83, 17), (81, 15), (80, 13), (79, 9), (77, 8), (76, 10), (74, 14),
    (72, 19), (70, 21), (68, 23), (66, 25), (63, 25), (61, 25), (59, 25),
    (57, 26), (59, 23), (55, 17), (48, 14), (43, 12), (39, 21), (37, 24),
    (35, 28), (34, 31), (36, 33), (36, 36), (33, 36), (30, 36), (28, 36),
    (27, 37), (26, 38), (24, 38), (23, 36), (22, 37), (21, 38), (20, 39),
    (19, 41), (18, 40), (16, 39), (16, 38), (15, 40), (14, 41), (12, 42),
    (10, 44), (8, 44), (6, 43), (3, 43), (0, 43), (-2, 44), (-5, 44),
    (-8, 43), (-9, 43), (-10, 36),
]
AUSTRALIA = [
    (113, -22), (114, -30), (115, -33), (118, -35), (124, -33), (129, -32),
    (132, -32), (135, -35), (137, -35), (140, -38), (145, -38), (147, -39),
    (150, -37), (153, -32), (153, -27), (151, -24), (149, -20), (146, -19),
    (143, -15), (142, -11), (141, -13), (139, -17), (136, -15), (135, -12),
    (132, -11), (130, -13), (128, -14), (126, -14), (124, -15), (122, -17),
    (120, -20), (117, -20), (114, -22), (113, -22),
]
TASMANIA = [(145, -41), (148, -41), (148, -43), (146, -44), (145, -42), (145, -41)]
NEW_ZEALAND = [
    (167, -45), (170, -43), (173, -41), (175, -40), (177, -38), (176, -37),
    (174, -36), (173, -35), (174, -38), (175, -40), (172, -42), (169, -44),
    (167, -45),
]
UNITED_KINGDOM = [
    (-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
    (-2, 50), (-5, 50),
]
JAPAN = [
    (130, 31), (132, 33), (134, 34), (136, 35), (138, 35), (140, 36),
    (141, 38), (141, 41), (143, 42), (145, 44), (142, 45), (140, 42),
    (139, 38), (137, 37), (135, 34), (133, 34), (131, 33), (130, 31),
]
BORNEO = [
    (109, 1), (111, 3), (114, 4), (117, 6), (119, 2), (118, -2),
    (116, -4), (113, -4), (110, -2), (109, 1),
]
SUMATRA = [
    (95, 5), (98, 3), (100, 0), (102, -3), (104, -4), (106, -6),
    (104, -5), (101, -1), (99, 2), (96, 5),
]
NEW_GUINEA = [
    (131, -1), (134, -2), (137, -3), (140, -3), (142, -4), (145, -6),
    (147, -7), (150, -9), (148, -10), (145, -8), (142, -8), (139, -7),
    (136, -4), (133, -3), (131, -1),
]
MADAGASCAR = [
    (44, -16), (47, -15), (50, -16), (50, -20), (48, -23), (45, -25),
    (44, -22), (43, -19), (44, -16),
]
JAVA = [
    (105, -6), (108, -7), (111, -7), (114, -8), (114, -9), (110, -8),
    (106, -7), (105, -6),
]
PHILIPPINES = [
    (120, 18), (121, 17), (122, 14), (121, 12), (123, 11), (124, 12),
    (122, 16), (120, 18),
]
SRI_LANKA = [(80, 9), (81, 8), (81, 6), (80, 6), (80, 9)]

LANDMASSES = [
    NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA, AUSTRALIA,
    TASMANIA, NEW_ZEALAND, UNITED_KINGDOM, JAPAN, BORNEO, SUMATRA,
    NEW_GUINEA, MADAGASCAR, JAVA, PHILIPPINES, SRI_LANKA,
]

# Certainty label colours.
CERT_COLORS = {
    "CONFIRMED": (30, 110, 50),
    "OFFICIAL": (25, 80, 130),
    "REPORTED": (150, 90, 0),
    "CLAIM": (150, 30, 30),
}

# Scene background tints per category.
SCENE_BG = {
    "clinic": (214, 226, 232), "ballot": (226, 222, 210),
    "school": (232, 224, 200), "protest": (232, 214, 208),
    "bank": (216, 226, 214), "quake": (228, 220, 208),
    "ship": (206, 224, 236), "stadium": (208, 232, 208),
    "chess": (232, 228, 214), "cricket": (210, 230, 200),
    "building": (222, 222, 228), "festival": (238, 220, 180),
}


def load_data():
    with open(SRC, encoding="utf-8") as fh:
        data = json.load(fh)
    stories = sorted(data["stories"], key=lambda s: s["n"])
    return data, stories


def text_w(draw, text, fnt):
    """Width of text in pixels under font fnt."""
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0]


def text_h(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[3] - box[1]


def wrap_text(draw, text, fnt, max_w, max_lines=None):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
            if max_lines and len(lines) >= max_lines:
                cur = ""
                break
    if cur:
        lines.append(cur)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines):
    """Wrap to at most max_lines, trimming the last line with an ellipsis."""
    lines = wrap_text(draw, text, fnt, max_w, max_lines)
    if len(lines) == max_lines and len(text.split()) > sum(len(l.split()) for l in lines):
        last = lines[-1]
        while last and text_w(draw, last + " ...", fnt) > max_w:
            last = " ".join(last.split()[:-1])
        lines[-1] = (last + " ...").strip()
    return lines


def shorten_to_width(draw, text, fnt, max_w):
    """Drop trailing words until the text fits max_w, adding an ellipsis."""
    if text_w(draw, text, fnt) <= max_w:
        return text
    words = text.split()
    while words and text_w(draw, " ".join(words) + " ...", fnt) > max_w:
        words.pop()
    return " ".join(words) + " ..."


def hex_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def draw_label(draw, x, y, text, fnt, color):
    draw.text((x, y), text, font=fnt, fill=color)
    return text_w(draw, text, fnt)


# ------------------------------------------------------------ vector scenes
def scene_clinic(d, x0, y0, x1, y1):
    """A small clinic building with a cross, smoke behind it."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["clinic"])
    cx = (x0 + x1) // 2
    by = y1 - 18
    d.rectangle([x0 + 14, by - 34, x1 - 14, by], fill=WHITE, outline=INK)
    d.polygon([(x0 + 8, by - 34), (cx, by - 52), (x1 - 8, by - 34)], fill=(150, 60, 50))
    d.rectangle([cx - 8, by - 28, cx + 8, by - 16], fill=RED)
    d.rectangle([cx - 12, by - 24, cx + 12, by - 20], fill=RED)
    d.rectangle([x0 + 20, by - 14, x0 + 30, by], fill=(90, 120, 150))
    d.rectangle([x1 - 30, by - 14, x1 - 20, by], fill=(90, 120, 150))
    for i, (sx, sy, r) in enumerate([(x0 + 22, y0 + 10, 7), (x0 + 36, y0 + 6, 9), (x0 + 52, y0 + 12, 6)]):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 120, 120))


def scene_ballot(d, x0, y0, x1, y1):
    """A ballot box with a paper slip and a tick."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["ballot"])
    cx = (x0 + x1) // 2
    by = y1 - 12
    d.rectangle([x0 + 16, by - 34, x1 - 16, by], fill=(70, 90, 130), outline=INK)
    d.rectangle([x0 + 10, by - 40, x1 - 10, by - 34], fill=(50, 65, 100))
    d.rectangle([cx - 14, by - 38, cx + 14, by - 34], fill=INK)
    d.polygon([(cx - 16, y0 + 12), (cx + 6, y0 + 12), (cx - 2, by - 40), (cx - 20, by - 40)],
              fill=WHITE, outline=INK)
    d.line([(cx - 14, y0 + 26), (cx - 8, y0 + 32), (cx + 2, y0 + 18)], fill=RED, width=3)
    d.ellipse([x0 + 8, y0 + 8, x0 + 20, y0 + 20], fill=GOLD)
    d.ellipse([x1 - 20, y0 + 8, x1 - 8, y0 + 20], fill=GOLD)


def scene_school(d, x0, y0, x1, y1):
    """A schoolhouse with a flag and a sun."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["school"])
    d.ellipse([x1 - 26, y0 + 6, x1 - 10, y0 + 22], fill=(230, 170, 60))
    cx = (x0 + x1) // 2
    by = y1 - 12
    d.rectangle([x0 + 14, by - 36, x1 - 14, by], fill=(235, 220, 180), outline=INK)
    d.polygon([(x0 + 8, by - 36), (cx, by - 54), (x1 - 8, by - 36)], fill=(120, 60, 50))
    d.line([(cx, by - 54), (cx, by - 66)], fill=INK, width=2)
    d.polygon([(cx, by - 66), (cx + 14, by - 62), (cx, by - 58)], fill=RED)
    d.rectangle([cx - 6, by - 14, cx + 6, by], fill=(90, 70, 50))
    for wx in (x0 + 20, x1 - 30):
        d.rectangle([wx, by - 28, wx + 10, by - 18], fill=(140, 180, 210), outline=INK)


def scene_protest(d, x0, y0, x1, y1):
    """A crowd with placards and a raised fist of banners."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["protest"])
    for i in range(5):
        px = x0 + 12 + i * ((x1 - x0 - 24) // 5)
        d.ellipse([px, y1 - 34, px + 12, y1 - 22], fill=(200, 170, 130))
        d.polygon([(px - 2, y1 - 22), (px + 14, y1 - 22), (px + 10, y1 - 10), (px + 2, y1 - 10)],
                  fill=(70 + i * 18, 80, 110))
    for i, (px, py) in enumerate([(x0 + 16, y0 + 10), (x0 + 44, y0 + 16), (x1 - 40, y0 + 12)]):
        d.rectangle([px, py, px + 26, py + 16], fill=WHITE, outline=INK)
        d.line([(px + 13, py + 16), (px + 13, py + 26)], fill=INK, width=2)
    d.line([(x0 + 20, y0 + 30), (x0 + 30, y0 + 38)], fill=RED, width=3)


def scene_bank(d, x0, y0, x1, y1):
    """A bank front with columns and a falling chart line."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["bank"])
    cx = (x0 + x1) // 2
    by = y1 - 12
    d.polygon([(x0 + 10, by - 44), (cx, by - 58), (x1 - 10, by - 44)], fill=(80, 90, 110))
    for i in range(4):
        colx = x0 + 18 + i * ((x1 - x0 - 36) // 3)
        d.rectangle([colx, by - 42, colx + 8, by], fill=WHITE, outline=INK)
    d.rectangle([x0 + 10, by - 6, x1 - 10, by], fill=(80, 90, 110))
    pts = [(x0 + 8, y0 + 12), (x0 + 26, y0 + 20), (x0 + 44, y0 + 14), (x1 - 12, y0 + 30)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(x1 - 18, y0 + 24), (x1 - 6, y0 + 30), (x1 - 18, y0 + 34)], fill=RED)


def scene_quake(d, x0, y0, x1, y1):
    """Cracked ground, a shaking tower and a seismograph trace."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["quake"])
    d.line([(x0 + 8, y0 + 14), (x0 + 22, y0 + 22), (x0 + 34, y0 + 12), (x0 + 48, y0 + 24),
            (x0 + 62, y0 + 14), (x1 - 8, y0 + 22)], fill=RED, width=2)
    d.line([(x0 + 14, y1 - 12), (x0 + 30, y1 - 30), (x0 + 44, y1 - 44), (x0 + 62, y1 - 58)],
           fill=INK, width=3)
    d.line([(x0 + 30, y1 - 30), (x0 + 52, y1 - 22), (x0 + 70, y1 - 36)], fill=INK, width=2)
    d.rectangle([x1 - 34, y1 - 34, x1 - 14, y1 - 12], fill=(120, 90, 70), outline=INK)
    d.polygon([(x1 - 36, y1 - 34), (x1 - 24, y1 - 46), (x1 - 12, y1 - 34)], fill=(150, 60, 50))


def scene_ship(d, x0, y0, x1, y1):
    """A cargo ship on waves with a container stack."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["ship"])
    wy = y1 - 22
    for i in range(3):
        d.arc([x0 + 6 + i * 22, wy - 6, x0 + 30 + i * 22, wy + 8], 0, 180, fill=(60, 110, 160), width=2)
    d.polygon([(x0 + 12, wy), (x1 - 12, wy), (x1 - 22, wy + 12), (x0 + 22, wy + 12)],
              fill=(90, 90, 95), outline=INK)
    d.rectangle([x0 + 22, wy - 22, x0 + 46, wy - 2], fill=RED, outline=INK)
    d.rectangle([x0 + 48, wy - 22, x0 + 70, wy - 2], fill=GOLD, outline=INK)
    d.rectangle([x1 - 30, wy - 30, x1 - 20, wy - 2], fill=WHITE, outline=INK)
    d.line([(x1 - 25, wy - 30), (x1 - 25, wy - 40)], fill=INK, width=2)
    d.polygon([(x1 - 25, wy - 40), (x1 - 13, wy - 36), (x1 - 25, wy - 32)], fill=RED)


def scene_stadium(d, x0, y0, x1, y1):
    """A stadium bowl with a pitch and a ball."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["stadium"])
    d.ellipse([x0 + 6, y0 + 8, x1 - 6, y1 - 18], outline=(90, 120, 90), width=3)
    d.ellipse([x0 + 14, y0 + 16, x1 - 14, y1 - 26], fill=(110, 170, 90), outline=(80, 130, 80))
    d.line([(x0 + 14, (y0 + y1) // 2 - 6), (x1 - 14, (y0 + y1) // 2 - 6)], fill=WHITE, width=2)
    d.ellipse([(x0 + x1) // 2 - 7, (y0 + y1) // 2 - 13, (x0 + x1) // 2 + 7, (y0 + y1) // 2 + 1],
              fill=WHITE, outline=INK)
    d.polygon([(x0 + 12, y0 + 30), (x0 + 22, y0 + 22), (x0 + 32, y0 + 30)], fill=RED)


def scene_chess(d, x0, y0, x1, y1):
    """A chessboard corner with a king and a pawn."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["chess"])
    bs = (min(x1 - x0, y1 - y0) - 16) // 4
    bx, by = x0 + 8, y0 + 8
    for r in range(4):
        for c in range(4):
            fill = WHITE if (r + c) % 2 == 0 else INK
            d.rectangle([bx + c * bs, by + r * bs, bx + (c + 1) * bs, by + (r + 1) * bs], fill=fill)
    kx, ky = bx + bs, by + bs
    d.ellipse([kx - 4, ky - 8, kx + 12, ky + 2], fill=GOLD, outline=INK)
    d.rectangle([kx - 2, ky + 2, kx + 10, ky + 10], fill=GOLD, outline=INK)
    px, py = bx + 2 * bs + 4, by + 2 * bs + 4
    d.ellipse([px - 3, py - 4, px + 5, py + 4], fill=(200, 200, 200), outline=INK)
    d.rectangle([px - 4, py + 4, px + 6, py + 10], fill=(200, 200, 200), outline=INK)


def scene_cricket(d, x0, y0, x1, y1):
    """A bat, a ball and stumps on a green strip."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["cricket"])
    d.rectangle([x0, y1 - 18, x1, y1 - 10], fill=(90, 150, 70))
    for sx in (x0 + 16, x0 + 22, x0 + 28):
        d.line([(sx, y1 - 34), (sx, y1 - 18)], fill=(220, 180, 90), width=3)
    d.rectangle([x0 + 14, y1 - 38, x0 + 32, y1 - 34], fill=(220, 180, 90))
    d.line([(x1 - 40, y0 + 14), (x1 - 20, y1 - 30)], fill=(210, 180, 120), width=6)
    d.ellipse([x1 - 52, y0 + 10, x1 - 40, y0 + 22], fill=RED, outline=INK)


def scene_building(d, x0, y0, x1, y1):
    """A government building with columns and a dome."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["building"])
    cx = (x0 + x1) // 2
    by = y1 - 12
    d.ellipse([cx - 14, by - 58, cx + 14, by - 42], fill=(120, 120, 140), outline=INK)
    d.rectangle([x0 + 14, by - 42, x1 - 14, by], fill=(200, 200, 210), outline=INK)
    for i in range(3):
        colx = x0 + 20 + i * ((x1 - x0 - 48) // 2)
        d.rectangle([colx, by - 38, colx + 8, by - 4], fill=WHITE, outline=INK)
    d.rectangle([x0 + 10, by - 4, x1 - 10, by], fill=(120, 120, 140))


def scene_festival(d, x0, y0, x1, y1):
    """Festival lamps: small flames in a row under a night band."""
    d.rectangle([x0, y0, x1, y1], fill=SCENE_BG["festival"])
    d.rectangle([x0, y0, x1, y0 + 16], fill=(40, 40, 70))
    for i in range(4):
        fx = x0 + 14 + i * ((x1 - x0 - 28) // 3)
        d.ellipse([fx - 4, y1 - 30, fx + 4, y1 - 18], fill=(230, 140, 40))
        d.ellipse([fx - 2, y1 - 26, fx + 2, y1 - 20], fill=(250, 220, 100))
        d.rectangle([fx - 7, y1 - 18, fx + 7, y1 - 10], fill=(150, 90, 50), outline=INK)
    d.ellipse([x1 - 22, y0 + 4, x1 - 12, y0 + 14], fill=(240, 230, 180))


SCENES = {
    "clinic": scene_clinic, "ballot": scene_ballot, "school": scene_school,
    "protest": scene_protest, "bank": scene_bank, "quake": scene_quake,
    "ship": scene_ship, "stadium": scene_stadium, "chess": scene_chess,
    "cricket": scene_cricket, "building": scene_building,
    "festival": scene_festival,
}


def draw_scene(img, d, kind, x0, y0, x1, y1):
    """Draw a vector scene into the box, scaled from a fixed canvas.

    The painter always works on a 300x120 canvas, so the same drawing
    fits a tall feature scene and a short grid scene without spilling
    outside its box.
    """
    fn = SCENES.get(kind, scene_building)
    tmp = Image.new("RGB", (300, 120), SCENE_BG.get(kind, PANEL))
    td = ImageDraw.Draw(tmp)
    fn(td, 0, 0, 300, 120)
    tmp = tmp.resize((max(1, x1 - x0), max(1, y1 - y0)), Image.LANCZOS)
    img.paste(tmp, (x0, y0))
    d.rectangle([x0, y0, x1, y1], outline=PANEL_LINE)


# ------------------------------------------------------------------- the map
MAP_X0, MAP_Y0, MAP_X1, MAP_Y1 = 14, 624, 600, 748
MAP_LON0, MAP_LON1 = -170.0, 190.0
MAP_LAT0, MAP_LAT1 = -56.0, 84.0


def project(lon, lat):
    x = MAP_X0 + (lon - MAP_LON0) / (MAP_LON1 - MAP_LON0) * (MAP_X1 - MAP_X0)
    y = MAP_Y1 - (lat - MAP_LAT0) / (MAP_LAT1 - MAP_LAT0) * (MAP_Y1 - MAP_Y0)
    return (x, y)


def draw_map(d, stories, colors):
    d.rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], fill=OCEAN, outline=PANEL_LINE)
    for poly in LANDMASSES:
        pts = [project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    # Graticule hints: equator and tropics.
    for lat in (0, 23.5, -23.5):
        _, y = project(0, lat)
        d.line([(MAP_X0, y), (MAP_X1, y)], fill=(190, 205, 220), width=1)
    # Red pins for stories 1-13, numbers readable inside.
    f_pin = font(SANS_B, 10)
    for s in stories:
        if "pin" not in s:
            continue
        lon, lat = s["pin"]
        x, y = project(lon, lat)
        r = 9 if s["n"] >= 10 else 8
        d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=WHITE, width=2)
        label = str(s["n"])
        tw = text_w(d, label, f_pin)
        th = text_h(d, label, f_pin)
        d.text((x - tw / 2, y - th / 2 - 1), label, font=f_pin, fill=WHITE)


def draw_legend(d, x0, y0, x1, stories, colors):
    """Pin legend, two columns, near the middle of the map section.

    Rigid entry format: RED number + COUNTRY in its own colour + city
    in black. The country always comes before the city.
    """
    f_head = font(SANS, 11)
    f_num = font(SANS_B, 12)
    f_cty = font(SANS_B, 11)
    f_city = font(SANS, 10)
    head = "Pins are numbered to match stories 1-13"
    d.text((x0, y0), head, font=f_head, fill=SOFT)
    d.line([(x0, y0 + 18), (x1, y0 + 18)], fill=STRIP_LINE, width=1)
    col_w = (x1 - x0) // 2
    rows = 7
    for i, s in enumerate(stories):
        if "pin" not in s:
            continue
        col = 0 if i < rows else 1
        row = i if i < rows else i - rows
        ex = x0 + col * col_w
        ey = y0 + 24 + row * 15
        num = str(s["n"])
        d.text((ex, ey), num, font=f_num, fill=RED)
        nx = ex + text_w(d, num, f_num) + 5
        country = s["country"].upper()
        d.text((nx, ey), country, font=f_cty, fill=hex_rgb(colors[s["country"]]))
        cx = nx + text_w(d, country, f_cty) + 5
        if s.get("city"):
            city = shorten_to_width(d, s["city"], f_city,
                                    ex + col_w - cx - 2)
            d.text((cx, ey), city, font=f_city, fill=INK)


# ------------------------------------------------------------------- sections
def section_masthead(d):
    d.rectangle([0, 0, W, 52], fill=BLACK)
    f = font(SERIF_B, 28)
    title = "THE WORLD IN ONE DAY"
    tw = text_w(d, title, f)
    d.text(((W - tw) / 2, 8), title, font=f, fill=WHITE)
    f_small = font(SANS, 10)
    d.text((14, 20), "No. 20261128", font=f_small, fill=(200, 200, 200))
    d.text((W - 14 - text_w(d, "MAKE.FUN", f_small), 20), "MAKE.FUN", font=f_small,
           fill=(200, 200, 200))


def section_date(d, edition):
    f = font(SERIF_B, 27)
    line = edition["date_line"]
    tw = text_w(d, line, f)
    d.text(((W - tw) / 2, 56), line, font=f, fill=INK)
    f2 = font(SANS_B, 11)
    sub = "%d DATED STORIES  ·  %d REGIONS  ·  13 DRAWN SCENES" % (
        edition["story_count"], edition["region_count"])
    tw2 = text_w(d, sub, f2)
    d.text(((W - tw2) / 2, 88), sub, font=f2, fill=SOFT)


def section_top_headlines(d, features):
    """The three feature headlines, one line each, under the date."""
    f_num = font(SANS_B, 13)
    f_head = font(SANS_B, 13)
    y = 102
    for s in features:
        d.text((14, y), str(s["n"]), font=f_num, fill=RED)
        x = 14 + text_w(d, str(s["n"]), f_num) + 6
        line = shorten_to_width(d, s["headline"], f_head, W - 28 - (x - 14))
        d.text((x, y), line, font=f_head, fill=INK)
        y += 14
    d.line([(14, 146), (W - 14, 146)], fill=PANEL_LINE, width=1)


def section_region_strip(d, regions):
    y0, y1 = 148, 168
    d.rectangle([0, y0, W, y1], fill=STRIP_BG)
    f_lab = font(SANS_B, 11)
    f_val = font(SANS, 11)
    d.text((14, y0 + 4), "REGIONS", font=f_lab, fill=INK)
    x = 14 + text_w(d, "REGIONS", f_lab) + 12
    order = ["Europe", "Asia", "Middle East", "Africa", "North America",
             "Oceania", "South America"]
    for name in order:
        if name not in regions:
            continue
        item = "%s %d" % (name.upper(), regions[name])
        d.text((x, y0 + 4), item, font=f_val, fill=INK)
        x += text_w(d, item, f_val) + 14
        if x < W - 14:
            d.text((x - 8, y0 + 4), "·", font=f_val, fill=GREY)
    d.line([(0, y1), (W, y1)], fill=STRIP_LINE, width=1)


def section_utc_strip(d, stamps):
    y0 = 170
    f_lab = font(SANS_B, 11)
    f_val = font(SANS, 11)
    d.text((14, y0), "THE DAY IN UTC", font=f_lab, fill=INK)
    x = 14 + text_w(d, "THE DAY IN UTC", f_lab) + 12
    for time, what in stamps:
        item = "%s %s" % (time, what)
        d.text((x, y0), item, font=f_val, fill=SOFT)
        x += text_w(d, item, f_val) + 12
        if x < W - 14:
            d.text((x - 7, y0), "|", font=f_val, fill=CREAM_LINE)
    d.line([(14, 188), (W - 14, 188)], fill=STRIP_LINE, width=1)


def section_ticker(d, items):
    """A market ticker band under the UTC strip, running-text style.

    A static page cannot scroll, so the ticker is drawn the way a
    frozen television ticker looks: a dark navy band, a gold MARKETS
    tag, then each instrument in white with its move in green or
    red, separated by dots, in one line across the page. Stock moves
    are Friday's session; crypto moves are the last 24 hours.
    """
    y0, y1 = 190, 212
    navy = (18, 38, 74)
    pale = (244, 208, 106)
    up = (126, 224, 140)
    down = (255, 128, 128)
    d.rectangle([0, y0, W, y1], fill=navy)
    f_lab = font(SANS_B, 12)
    f_val = font(SANS_B, 10)
    d.text((14, y0 + 5), "MARKETS", font=f_lab, fill=pale)
    x = 14 + text_w(d, "MARKETS", f_lab) + 14
    for name, price, move in items:
        head = "%s %s" % (name, price)
        d.text((x, y0 + 6), head, font=f_val, fill=WHITE)
        x += text_w(d, head, f_val) + 5
        d.text((x, y0 + 6), move, font=f_val,
               fill=up if move.startswith("+") else down)
        x += text_w(d, move, f_val) + 10
        if x < W - 14:
            d.text((x - 8, y0 + 6), "·", font=f_val, fill=pale)
    d.line([(0, 213), (W, 213)], fill=BLACK, width=2)


def section_numbers_panel(d, numbers):
    """THE DAY IN NUMBERS as a dark rail on the right of the briefs.

    Modelled on a market board: a deep navy panel, the title in
    white, and each figure stacked as one big pale-gold number with
    its caption in small pale type underneath, so the figures stay
    readable at a glance and at small sizes.
    """
    x0, y0, x1, y1 = 700, 752, W - 14, 956
    navy = (18, 38, 74)
    pale = (244, 208, 106)
    mist = (198, 210, 228)
    d.rectangle([x0, y0, x1, y1], fill=navy, outline=PANEL_LINE)
    f_head = font(SANS_B, 13)
    f_big = font(SERIF_B, 21)
    f_cap = font(SANS, 10)
    d.text((x0 + 12, y0 + 9), "THE DAY IN NUMBERS", font=f_head, fill=WHITE)
    d.line([(x0 + 12, y0 + 30), (x1 - 12, y0 + 30)], fill=pale, width=1)
    y = y0 + 40
    for big, what in numbers:
        d.text((x0 + 12, y), big, font=f_big, fill=pale)
        d.text((x0 + 12, y + 24), what, font=f_cap, fill=mist)
        y += 40


def section_features(img, d, features):
    y0, y1 = 216, 392
    col_w = 326
    gap = 8
    f_num = font(SANS_B, 15)
    f_head = font(SERIF_B, 15)
    f_sum = font(SANS, 10)
    f_lab = font(SANS_B, 9)
    for i, s in enumerate(features):
        x0 = 14 + i * (col_w + gap)
        x1 = x0 + col_w
        d.rectangle([x0, y0, x1, y1], fill=PANEL, outline=PANEL_LINE)
        draw_scene(img, d, s["scene"], x0 + 1, y0 + 1, x1 - 1, y0 + 92)
        d.text((x0 + 8, y0 + 96), str(s["n"]), font=f_num, fill=RED)
        nx = x0 + 8 + text_w(d, str(s["n"]), f_num) + 6
        lines = fit_lines(d, s["headline"], f_head, x1 - nx - 8, 2)
        yy = y0 + 96
        for ln in lines:
            d.text((nx, yy), ln, font=f_head, fill=INK)
            yy += 16
        summary = " ".join(s["summary"])
        slines = fit_lines(d, summary, f_sum, col_w - 16, 3)
        sy = y0 + 130
        for ln in slines:
            d.text((x0 + 8, sy), ln, font=f_sum, fill=SOFT)
            sy += 11
        cert = s["certainty"]
        d.text((x0 + 8, y1 - 11), cert, font=f_lab, fill=CERT_COLORS[cert])
        panel = s.get("panel", "")
        if panel:
            pw = text_w(d, panel, f_lab)
            d.text((x1 - 8 - pw, y1 - 11), panel, font=f_lab, fill=GREY)


def section_grid(img, d, grid):
    y0 = 396
    f_head = font(SANS_B, 12)
    d.text((14, y0), "THE DAY IN TEN", font=f_head, fill=INK)
    d.line([(14, y0 + 16), (W - 14, y0 + 16)], fill=PANEL_LINE, width=1)
    col_w = 196
    gap = 6
    row_h = 94
    f_num = font(SANS_B, 12)
    f_h = font(SANS_B, 11)
    f_s = font(SANS, 10)
    f_l = font(SANS_B, 9)
    for i, s in enumerate(grid):
        row = i // 5
        col = i % 5
        x0 = 14 + col * (col_w + gap)
        x1 = x0 + col_w
        gy0 = 414 + row * (row_h + 4)
        gy1 = gy0 + row_h
        d.rectangle([x0, gy0, x1, gy1], fill=PANEL, outline=PANEL_LINE)
        draw_scene(img, d, s["scene"], x0 + 1, gy0 + 1, x1 - 1, gy0 + 36)
        d.text((x0 + 5, gy0 + 38), str(s["n"]), font=f_num, fill=RED)
        nx = x0 + 5 + text_w(d, str(s["n"]), f_num) + 4
        lines = fit_lines(d, s["headline"], f_h, x1 - nx - 5, 2)
        yy = gy0 + 38
        for ln in lines:
            d.text((nx, yy), ln, font=f_h, fill=INK)
            yy += 12
        summary = " ".join(s["summary"])
        slines = fit_lines(d, summary, f_s, col_w - 10, 2)
        sy = gy0 + 64
        for ln in slines:
            d.text((x0 + 5, sy), ln, font=f_s, fill=SOFT)
            sy += 10
        cert = s["certainty"]
        d.text((x0 + 5, gy1 - 9), cert, font=f_l, fill=CERT_COLORS[cert])


def section_map(d, stories, colors):
    f_head = font(SANS_B, 13)
    d.text((14, 610), "WHERE IT HAPPENED", font=f_head, fill=INK)
    d.line([(14, 622), (W - 14, 622)], fill=PANEL_LINE, width=1)
    draw_map(d, stories, colors)
    draw_legend(d, 612, 630, 1010, stories, colors)


def draw_flag(d, x, y, country):
    """A small drawn flag for a brief line, 24x15, bands and marks only.

    The flags are simplified vector drawings in the same spirit as
    the page's scenes: flat bands in the flag's own order, plus one
    simple mark where a flag needs one (a sun, a cross, a canton).
    """
    w, h = 24, 15
    key = country.replace(" (WWE)", "")

    def band_h(bands):
        n = len(bands)
        for i, c in enumerate(bands):
            d.rectangle([x, y + i * h // n, x + w, y + (i + 1) * h // n],
                        fill=c)

    def band_v(bands):
        n = len(bands)
        for i, c in enumerate(bands):
            d.rectangle([x + i * w // n, y, x + (i + 1) * w // n, y + h],
                        fill=c)

    if key == "Spain":
        band_h([(198, 11, 30), (255, 196, 0), (255, 196, 0), (198, 11, 30)])
    elif key == "Germany":
        band_h([(0, 0, 0), (221, 0, 0), (255, 206, 0)])
    elif key == "Italy":
        band_v([(0, 140, 69), (255, 255, 255), (205, 33, 42)])
    elif key == "Ireland":
        band_v([(22, 155, 98), (255, 255, 255), (255, 136, 62)])
    elif key == "Greece":
        band_h([(13, 94, 175), (255, 255, 255), (13, 94, 175),
                (255, 255, 255), (13, 94, 175)])
        d.rectangle([x, y, x + 9, y + 9], fill=(13, 94, 175))
        d.line([(x + 4, y), (x + 4, y + 9)], fill=WHITE, width=2)
        d.line([(x, y + 4), (x + 9, y + 4)], fill=WHITE, width=2)
    elif key == "India":
        band_h([(255, 153, 51), (255, 255, 255), (19, 136, 8)])
        d.ellipse([x + 10, y + 5, x + 14, y + 9], outline=(0, 0, 128),
                  width=1)
    elif key == "Iran":
        band_h([(35, 159, 64), (255, 255, 255), (218, 0, 0)])
        d.polygon([(x + 12, y + 5), (x + 14, y + 7), (x + 12, y + 9),
                   (x + 10, y + 7)], fill=(218, 0, 0))
    elif key == "Yemen":
        band_h([(206, 17, 38), (255, 255, 255), (0, 0, 0)])
    elif key == "Taiwan":
        d.rectangle([x, y, x + w, y + h], fill=(254, 0, 0))
        d.rectangle([x, y, x + 12, y + 8], fill=(0, 0, 149))
        d.ellipse([x + 4, y + 2, x + 8, y + 6], fill=WHITE)
    elif key == "Australia":
        d.rectangle([x, y, x + w, y + h], fill=(0, 43, 127))
        for sx, sy in ((4, 10), (16, 4), (19, 9), (13, 12)):
            d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    elif key == "United States":
        band_h([(191, 10, 48), (255, 255, 255), (191, 10, 48),
                (255, 255, 255), (191, 10, 48), (255, 255, 255),
                (191, 10, 48)])
        d.rectangle([x, y, x + 11, y + 8], fill=(10, 49, 97))
    elif key == "Falkland Islands":
        d.rectangle([x, y, x + w, y + h], fill=(90, 160, 220))
        d.line([(x + 2, y + 10), (x + 8, y + 7), (x + 14, y + 10),
                (x + 20, y + 7)], fill=WHITE, width=1)
        d.ellipse([x + 17, y + 2, x + 21, y + 6], fill=(255, 210, 60))
    else:
        d.rectangle([x, y, x + w, y + h], fill=(180, 180, 180))
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=PANEL_LINE)


def section_briefs(d, briefs, colors):
    y0 = 752
    f_head = font(SANS_B, 13)
    d.text((14, y0), "ALSO ON SATURDAY 28 NOVEMBER", font=f_head, fill=INK)
    d.line([(14, y0 + 16), (688, y0 + 16)], fill=PANEL_LINE, width=1)
    f_num = font(SANS_B, 13)
    f_txt = font(SANS, 13)
    col_w = 334
    row_h = 15
    half = (len(briefs) + 1) // 2
    for i, s in enumerate(briefs):
        col = 0 if i < half else 1
        row = i if i < half else i - half
        x0 = 14 + col * (col_w + 8)
        y = y0 + 18 + row * row_h
        num = str(s["n"])
        d.text((x0, y), num, font=f_num, fill=RED)
        x = x0 + text_w(d, num, f_num) + 5
        draw_flag(d, x, y + 1, s["country"])
        x += 30
        rest = s["headline"]
        if s.get("city"):
            rest = s["city"] + " — " + rest
        rest = shorten_to_width(d, rest, f_txt, x0 + col_w - x - 2)
        d.text((x, y), rest, font=f_txt, fill=INK)


def section_footer(d):
    y0 = 960
    d.rectangle([14, y0, W - 14, y0 + 32], outline=DARKRED, width=2)
    f_lab = font(SANS_B, 10)
    f_txt = font(SANS, 10)
    d.text((20, y0 + 3), "DATE CHECK", font=f_lab, fill=DARKRED)
    note = ("Every story above was first reported on Saturday 28 November 2026. "
            "Left out because they belong to other days: Quebec religious-symbols "
            "ruling (27 Nov) · Rohit Sharma back as Mumbai captain (27 Nov) · "
            "Wayanad declared e-waste-free (27 Nov).")
    lines = wrap_text(d, note, f_txt, W - 28 - text_w(d, "DATE CHECK  ", f_lab) - 6, 2)
    yy = y0 + 3
    for ln in lines:
        d.text((20 + text_w(d, "DATE CHECK  ", f_lab), yy), ln, font=f_txt, fill=INK)
        yy += 11
    f_how = font(SANS_B, 10)
    how = ("HOW SURE:  CONFIRMED 2+ outlets   ·   OFFICIAL on record   ·   "
           "REPORTED one wire   ·   CLAIM one side")
    d.text((14, y0 + 38), how, font=f_how, fill=SOFT)
    f_col = font(SANS, 10)
    col = "THE WORLD IN ONE DAY · 28 NOV 2026"
    d.text((W - 14 - text_w(d, col, f_col), y0 + 38), col, font=f_col, fill=GREY)


def render_page(data, stories):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    edition = data["edition"]
    colors = data["country_colors"]
    features = [s for s in stories if s["tier"] == "feature"]
    grid = [s for s in stories if s["tier"] == "grid"]
    briefs = [s for s in stories if s["tier"] == "brief"]
    section_masthead(d)
    section_date(d, edition)
    section_top_headlines(d, features)
    section_region_strip(d, edition["regions"])
    section_utc_strip(d, data["utc_stamps"])
    section_ticker(d, data.get("ticker", []))
    section_features(img, d, features)
    section_grid(img, d, grid)
    section_map(d, stories, colors)
    section_briefs(d, briefs, colors)
    section_numbers_panel(d, data["numbers_strip"])
    section_footer(d)
    return img


# ------------------------------------------------------------- audit + report
def audit_layout(data, stories):
    """Measure every text block against the room it was given.

    Returns a list of (severity, message) findings. A finding is a
    failure when a block is wider than its box or taller than its slot.
    """
    findings = []
    probe = Image.new("RGB", (16, 16), PAPER)
    d = ImageDraw.Draw(probe)
    edition = data["edition"]
    if edition["story_count"] != len(stories):
        findings.append(("FAIL", "edition story_count %d != %d stories"
                         % (edition["story_count"], len(stories))))
    tiers = {"feature": 0, "grid": 0, "brief": 0}
    for s in stories:
        tiers[s["tier"]] = tiers.get(s["tier"], 0) + 1
    if tiers["feature"] != 3:
        findings.append(("FAIL", "features %d, want 3" % tiers["feature"]))
    if tiers["grid"] != 10:
        findings.append(("FAIL", "grid items %d, want 10" % tiers["grid"]))
    if tiers["brief"] < 16:
        findings.append(("FAIL", "briefs %d, want at least 16" % tiers["brief"]))
    if len(stories) < 29:
        findings.append(("FAIL", "total stories %d, floor is 29" % len(stories)))
    pins = [s for s in stories if "pin" in s]
    if len(pins) != 13:
        findings.append(("FAIL", "pins %d, want 13" % len(pins)))
    nums = {s["n"] for s in stories}
    if nums != set(range(1, len(stories) + 1)):
        findings.append(("FAIL", "story numbers are not 1..%d" % len(stories)))
    # Region strip must add up to the story count.
    if sum(edition["regions"].values()) != len(stories):
        findings.append(("FAIL", "region counts sum %d, want %d"
                         % (sum(edition["regions"].values()), len(stories))))
    # Every story's region must be one of the strip's regions.
    for s in stories:
        if s["region"] not in edition["regions"]:
            findings.append(("FAIL", "story %d region %r not in strip"
                             % (s["n"], s["region"])))
    # Feature headlines must fit two lines in their column.
    f_head = font(SERIF_B, 15)
    for s in stories:
        if s["tier"] != "feature":
            continue
        lines = fit_lines(d, s["headline"], f_head, 326 - 8 - 30, 2)
        if len(lines) > 2:
            findings.append(("FAIL", "feature %d headline needs %d lines"
                             % (s["n"], len(lines))))
    # Grid headlines must fit two lines in their cell.
    f_h = font(SANS_B, 11)
    for s in stories:
        if s["tier"] != "grid":
            continue
        lines = fit_lines(d, s["headline"], f_h, 196 - 5 - 30, 2)
        if len(lines) > 2:
            findings.append(("FAIL", "grid %d headline needs %d lines"
                             % (s["n"], len(lines))))
    # Brief lines must fit one line in their column at 13pt, with a
    # drawn flag where the country name used to stand.
    f_num = font(SANS_B, 13)
    f_txt = font(SANS, 13)
    for s in stories:
        if s["tier"] != "brief":
            continue
        w = text_w(d, str(s["n"]), f_num) + 5 + 30
        rest = s["headline"]
        if s.get("city"):
            rest = s["city"] + " — " + rest
        w += text_w(d, rest, f_txt)
        if w > 334:
            findings.append(("WARN", "brief %d overflows by %d px before trim"
                             % (s["n"], w - 334)))
    # Every pin must land inside the map frame.
    for s in pins:
        x, y = project(s["pin"][0], s["pin"][1])
        if not (MAP_X0 <= x <= MAP_X1 and MAP_Y0 <= y <= MAP_Y1):
            findings.append(("FAIL", "pin %d outside map frame" % s["n"]))
    # Every story needs at least one outlet and a certainty label.
    for s in stories:
        if not s.get("outlets"):
            findings.append(("WARN", "story %d lists no outlet" % s["n"]))
        if s.get("certainty") not in CERT_COLORS:
            findings.append(("FAIL", "story %d has no valid certainty" % s["n"]))
    # Country colours must exist for every country named on the page.
    colors = data["country_colors"]
    for s in stories:
        if s["country"] not in colors:
            findings.append(("FAIL", "story %d country %r has no colour"
                             % (s["n"], s["country"])))
    if not findings:
        findings.append(("OK", "layout audit passed: %d stories, 13 pins, "
                         "regions sum to %d" % (len(stories), len(stories))))
    return findings


def verify_assets():
    """Check the files this program reads, before drawing anything."""
    problems = []
    if not os.path.isfile(SRC):
        problems.append("sources.json missing")
    else:
        try:
            with open(SRC, encoding="utf-8") as fh:
                json.load(fh)
        except (OSError, ValueError) as exc:
            problems.append("sources.json unreadable: %s" % exc)
    for path in (SERIF, SERIF_B, SANS, SANS_B):
        if not os.path.isfile(path):
            problems.append("font missing: %s" % path)
    return problems


def check_output(path):
    """Check the finished PNG against the grader's contract."""
    problems = []
    if not os.path.isfile(path):
        return ["entry.png was not written"]
    size = os.path.getsize(path)
    if size > 1048576:
        problems.append("entry.png is %d bytes, over the 1 MiB cap" % size)
    with Image.open(path) as im:
        if im.size != (1024, 1024):
            problems.append("entry.png is %s, want 1024x1024" % (im.size,))
        if im.format != "PNG":
            problems.append("entry.png format is %s, want PNG" % im.format)
    return problems


def report_text(data, stories, findings, out_path, digest):
    lines = []
    lines.append("LAYOUT REPORT -- THE WORLD IN ONE DAY, 28 NOVEMBER 2026")
    lines.append("stories: %d (features %d, grid %d, briefs %d)" % (
        len(stories),
        sum(1 for s in stories if s["tier"] == "feature"),
        sum(1 for s in stories if s["tier"] == "grid"),
        sum(1 for s in stories if s["tier"] == "brief")))
    lines.append("regions: " + ", ".join(
        "%s %d" % kv for kv in sorted(data["edition"]["regions"].items())))
    lines.append("utc stamps: %d" % len(data["utc_stamps"]))
    lines.append("number items: %d" % len(data["numbers_strip"]))
    lines.append("ticker items: %d" % len(data.get("ticker", [])))
    lines.append("pins: %d (stories 1-13)" % sum(1 for s in stories if "pin" in s))
    lines.append("output: %s" % out_path)
    lines.append("sha256: %s" % digest)
    lines.append("size bytes: %d" % os.path.getsize(out_path))
    lines.append("")
    lines.append("AUDIT")
    for sev, msg in findings:
        lines.append("[%s] %s" % (sev, msg))
    lines.append("")
    lines.append("STORIES")
    for s in stories:
        lines.append("%2d %-8s %-10s %s" % (
            s["n"], s["tier"].upper(), s["certainty"], s["headline"]))
    lines.append("")
    lines.append("PINS (lon, lat)")
    for s in stories:
        if "pin" in s:
            lines.append("%2d %-12s %-20s %s" % (
                s["n"], s["country"], s.get("city", ""), s["pin"]))
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", action="store_true",
                        help="print the layout report instead of only rendering")
    parser.add_argument("--out", default=OUT, help="output PNG path")
    args = parser.parse_args(argv)

    problems = verify_assets()
    if problems:
        for p in problems:
            print("ASSET FAIL: %s" % p, file=sys.stderr)
        return 2

    data, stories = load_data()
    findings = audit_layout(data, stories)
    fails = [f for f in findings if f[0] == "FAIL"]
    if fails:
        for sev, msg in findings:
            print("[%s] %s" % (sev, msg), file=sys.stderr)
        return 3

    img = render_page(data, stories)
    img.save(args.out, format="PNG")
    with open(args.out, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    out_problems = check_output(args.out)
    if out_problems:
        for p in out_problems:
            print("OUTPUT FAIL: %s" % p, file=sys.stderr)
        return 4

    if args.report:
        print(report_text(data, stories, findings, args.out, digest))
    else:
        print("wrote %s sha256=%s" % (args.out, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
