#!/usr/bin/env python3
"""news-image-20261127 entry: copy the rendered broadsheet to /output/entry.png.

The image is rendered from index.html (HTML/CSS typeset broadsheet,
1024x1024) and shipped in this repository as entry.png. This program only
copies it, so the two grader runs are byte-identical by construction.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # the competition cap: at most 1 MiB
EXPECT_W, EXPECT_H = 1024, 1024  # the competition cap: at most 1024x1024


def _ihdr_size(data: bytes) -> tuple:
    # IHDR chunk: 8-byte signature, 4-byte length, 4-byte "IHDR",
    # then width (4 bytes BE) and height (4 bytes BE).
    if len(data) < 29 or data[12:16] != b"IHDR":
        return (0, 0)
    w = int.from_bytes(data[16:20], "big")
    h = int.from_bytes(data[20:24], "big")
    return (w, h)


def main() -> int:
    with open(SRC, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_MAGIC):
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    w, h = _ihdr_size(data)
    if (w, h) != (EXPECT_W, EXPECT_H):
        print(f"entry.png is {w}x{h}, expected "
              f"{EXPECT_W}x{EXPECT_H}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print(f"wrote {dst} ({len(data)} bytes, "
          f"sha256 {hashlib.sha256(data).hexdigest()[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
