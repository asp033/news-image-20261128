#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261128.

Copies the bundled front-page image for Saturday 28 November 2026 to
the output directory as entry.png. Python 3.13, standard library only:
no network, no dynamic code, no environment secrets. The image is
fixed, so running this twice writes the same bytes both times.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def png_size(path):
    """Width and height from a PNG file's IHDR chunk, or None."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != PNG_MAGIC or head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    size = os.path.getsize(target)
    if size > MAX_BYTES:
        sys.exit("error: output is %d bytes, over the 1 MiB gate" % size)
    dims = png_size(target)
    if dims is None:
        sys.exit("error: output is not a PNG file")
    print("wrote %s (%d bytes, %dx%d)" % (target, size, dims[0], dims[1]))


if __name__ == "__main__":
    main()
