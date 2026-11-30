#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry.

Writes the AI-generated cute dog picture (entry.png, 1024x1024) to
/output/entry.png. Pure standard library: copy the file, then leave the
output readable by every user (mode 0644).
"""

import hashlib
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    if os.path.getsize(DST) != os.path.getsize(SRC):
        raise RuntimeError("copy incomplete: size mismatch")
    if hashlib.file_digest(open(SRC, "rb"), "sha256").hexdigest() != hashlib.file_digest(open(DST, "rb"), "sha256").hexdigest():
        raise RuntimeError("copy incomplete: checksum mismatch")
    os.chmod(DST, 0o644)


if __name__ == "__main__":
    main()
