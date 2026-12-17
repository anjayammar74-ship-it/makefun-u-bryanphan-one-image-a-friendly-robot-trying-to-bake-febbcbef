#!/usr/bin/env python3
"""Loaf Achieved — entrypoint (stdlib only).

The grader sandbox has no Pillow, so this program copies the
pre-rendered picture (OUTPUT/entry.png, painted by paint.py) to
/output/entry.png. The picture: a tiny flour-dusted kitchen robot
proudly lifting a giant tilted sourdough like a trophy.
"""
import hashlib
import os
import sys

EXPECTED_SHA256 = "0058fdac81a706488c0ccc69cb30d0fece28ad7dd660e9f655625b962004de53"
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "OUTPUT", "entry.png")


def main():
    with open(SRC, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        sys.stderr.write("OUTPUT/entry.png sha256 mismatch\n")
        return 1
    # Gate self-check: whole PNG, 1024x1024, at most 1 MiB.
    if len(data) > 1048576 or data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.stderr.write("OUTPUT/entry.png is not a gated PNG\n")
        return 1
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        sys.stderr.write("OUTPUT/entry.png is not 1024x1024\n")
        return 1
    for dest in ("/output/entry.png", os.path.join("out", "entry.png")):
        try:
            os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
            with open(dest, "wb") as f:
                f.write(data)
            os.chmod(dest, 0o644)
            return 0
        except OSError:
            continue
    return 1


if __name__ == "__main__":
    sys.exit(main())
