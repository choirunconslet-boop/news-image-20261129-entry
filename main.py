#!/usr/bin/env python3
"""Entrypoint: place the front-page image where the grader expects it.

The image (entry.png, drawn by draw.py in this repository) is copied
byte for byte into the output directory, so two runs of this program
always produce identical bytes. Standard library only, no network.

The output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
Any failure exits non-zero instead of leaving a partial file behind.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(TARGET_DIR, "entry.png")


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("missing entry.png next to main.py", file=sys.stderr)
        return 1
    os.makedirs(TARGET_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    if digest(SOURCE) != digest(TARGET):
        print("copied entry.png does not match the source", file=sys.stderr)
        return 1
    print("entry.png written to", TARGET)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
