"""DIVAA's Wisp Open golf card entry.

Copies the rendered card.png (drawn by draw_card.py with Pillow, kept in
this repository) to $MAKEFUN_OUTPUT_DIR/entry.png using only the standard
library, so the grader needs nothing beyond Python itself.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "card.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert 0 < size <= 1_048_576, size  # gate: at most 1 MiB
    print(dst, size)


if __name__ == "__main__":
    main()
