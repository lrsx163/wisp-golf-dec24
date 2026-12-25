#!/usr/bin/env python3
"""Wisp Open golf card entry: copy the committed card to /output/entry.png.

Gate: a whole PNG/JPEG, at most 1 MiB and 1024x1024. entry.png is a
1024x1024 PNG (about 215 KB) rendered by draw_card.py: golfer @lrsx163,
six holes solved, 227 bytes total. Standard library only; the output
file is chmodded 0644 so the collector (another uid) can read it.

Why copy instead of re-rendering: the card is finished artwork, reviewed
as committed, so a byte-for-byte copy keeps the graded image identical
to the one in this repo and removes Pillow, font files, and rendering
nondeterminism from the grading environment entirely. Only the output
*file* is chmodded, never the /output directory itself, which the
collector may own under a different uid.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    try:
        os.chmod(dst, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
