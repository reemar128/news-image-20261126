#!/usr/bin/env python3
"""Entry point for the news-image-20261126 bounty.

Copies the pre-built entry.png next to this file into the output
directory (MAKEFUN_OUTPUT_DIR, default /output/entry.png).

Standard library only. No network, no randomness, no timestamps.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.png")
    # MAKEFUN_OUTPUT_DIR may be a directory or a full file path.
    if out_dir.endswith(".png"):
        dst = out_dir
    else:
        dst = os.path.join(out_dir, "entry.png")
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    sys.exit(main())
