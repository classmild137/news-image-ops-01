#!/usr/bin/env python3
"""news-image-ops-01 entry (Python 3, standard library only).

The front page for Sunday 6 December 2026 is rendered in advance and
shipped beside this file as entry.png; the program checks it against the
gate caps and copies it to the grader's output directory as
/output/entry.png.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """Width and height of a PNG from its IHDR chunk, else None."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    dims = picture_size(src)
    problems = []
    if size > MAX_BYTES:
        problems.append(
            "picture cap: entry.png is %s bytes (max %s)"
            % (f"{size:,}", f"{MAX_BYTES:,}")
        )
    if dims is None:
        problems.append("picture: entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append(
            "picture cap: entry.png is %sx%s pixels (max %sx%s)"
            % (dims[0], dims[1], MAX_WIDTH, MAX_HEIGHT)
        )
    if problems:
        print("main.py: entry.png fails the gate (%d reason%s):"
              % (len(problems), "" if len(problems) == 1 else "s"),
              file=sys.stderr)
        for line in problems:
            print("  " + line, file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    print("main.py: copied entry.png (%s bytes, %sx%s pixels) to %s"
          % (f"{size:,}", dims[0], dims[1], dst))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
