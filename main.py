#!/usr/bin/env python3
"""Entry point for the World in One Day image (28 November 2026).

The image is already drawn and stored in this repository as entry.png.
This program only copies it to the output folder the grader names.

The page itself was revised after its first build: a markets ticker
under the UTC strip, the day's numbers as a dark rail of big figures
beside the briefs, drawn flags in place of country names on the
brief lines, and a thirty-sixth story for the week's market close.

Standard library only: no Pillow, no system fonts, no network. The
source is the folder the bot was unpacked into when MAKEFUN_BOT_DIR
is set, otherwise the folder this file lives in.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def source_dir():
    """Where the image lives: the bot folder first, else this file's folder.

    MAKEFUN_BOT_DIR names the folder the grader unpacked the repository
    into. When it is absent (a local run), the image sits next to this
    file, so the file's own folder is the fallback.
    """
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        return bot_dir
    return os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(source_dir(), IMAGE_NAME)
    if not os.path.isfile(src):
        print("entry image not found: %s" % src, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, IMAGE_NAME)
    if os.path.abspath(src) == os.path.abspath(dst):
        return 0
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        print("copy incomplete: %s" % dst, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
