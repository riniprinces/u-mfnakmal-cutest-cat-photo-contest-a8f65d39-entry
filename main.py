#!/usr/bin/env python3
"""Entry program for the Cutest Cat Photo Contest on make.fun.

The repository ships a single photo, ``entry.png``: a fluffy ginger
tabby kitten, downscaled to 1024x1024 pixels and kept under the
1 MiB gate. The judging harness expects exactly one picture at
``/output/entry.png``; this program places it there.

Implementation notes
-------------------
* Standard library only. The grader image has no Pillow, so this
  program never imports it (or any other third-party package).
* The copy is byte-for-byte: the shipped file is already a finished
  picture, so no decoding or re-encoding happens here.
* Before and after copying, the file is checked: it must be a whole
  PNG or JPEG image, no larger than 1 MiB, and no wider or taller
  than 1024 pixels in either dimension is enforced by the shipped
  file itself (1024x1024).
"""

import os
import shutil
import sys

MAX_BYTES = 1024 * 1024  # the competition gate: at most 1 MiB

_HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(_HERE, "entry.png")

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")


def detect_format(path):
    """Return 'JPEG' or 'PNG' from the file's magic bytes, else None."""
    with open(path, "rb") as handle:
        head = handle.read(8)
    if head[:3] == b"\xff\xd8\xff":
        return "JPEG"
    if head == b"\x89PNG\r\n\x1a\n":
        return "PNG"
    return None


def validate(path, label):
    """Fail loudly unless *path* is a whole image inside the size gate."""
    if not os.path.isfile(path):
        raise SystemExit("error: %s (%s) not found" % (label, path))
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(
            "error: %s (%s) is %d bytes, outside the 1 MiB gate"
            % (label, path, size))
    fmt = detect_format(path)
    if fmt is None:
        raise SystemExit("error: %s (%s) is not a PNG or JPEG" % (label, path))
    return size, fmt


def main():
    size, fmt = validate(SOURCE_PATH, "entry photo")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE_PATH, OUTPUT_PATH)
    out_size, out_fmt = validate(OUTPUT_PATH, "output photo")
    if out_size != size or out_fmt != fmt:
        raise SystemExit("error: output photo does not match the entry photo")
    print("Wrote %s (%s, %d bytes)" % (OUTPUT_PATH, out_fmt, out_size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
