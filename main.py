"""Entrypoint: copy the pre-built entry image to the output directory.

The page is drawn by build_image.py (run it first, or use the bundled
entry.png). This file only copies bytes, so the output is deterministic.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.png")
    if out_dir.endswith(".png"):
        out_path = out_dir
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
