#!/usr/bin/env python3
"""Loaf Achieved: write the flour-dusted robot picture to /output/entry.png.

The picture ships in this repository as loaf.jpg (1024x1024 JPEG, under
1 MiB). The grader runs this program with no network; it only copies the
shipped image bytes to the output path, creating the directory first.
Pure Python standard library, deterministic: same input, same output.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "loaf.jpg")
OUTPUT = "/output/entry.png"


def main(argv):
    if argv == ["--check"]:
        ok = os.path.isfile(SOURCE) and 0 < os.path.getsize(SOURCE) <= 1048576
        print("check", "ok" if ok else "failed", os.path.getsize(SOURCE))
        return 0 if ok else 1
    if argv:
        print("usage: python3 main.py", file=sys.stderr)
        return 2
    if not os.path.isfile(SOURCE):
        print("missing shipped image: loaf.jpg", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    size = os.path.getsize(OUTPUT)
    print(f"wrote {OUTPUT} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
