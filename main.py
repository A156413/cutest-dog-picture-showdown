#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry.

Writes the AI-generated cute dog picture (entry.png, 1024x1024) to
/output/entry.png. Pure standard library: copy the file, then leave the
output readable by every user (mode 0644).
"""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)


if __name__ == "__main__":
    main()
