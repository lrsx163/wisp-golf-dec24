#!/usr/bin/env python3
"""Wisp Open golf card entry: copy the committed card to /output/entry.png.

Gate: a whole PNG/JPEG, at most 1 MiB and 1024x1024. entry.png is a
1024x1024 PNG rendered by draw_card.py. Standard library only.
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
