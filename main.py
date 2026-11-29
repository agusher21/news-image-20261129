#!/usr/bin/env python3
"""
make.fun news-image-20261129 entry — GRADER ENTRY POINT (stdlib only)
"The World in One Day — Sunday 29 November 2026"

This is the grader's entry point. It does NOT draw the image.
The image is pre-rendered by render.py (which uses PIL) and committed as out/entry.png.
This program simply copies the pre-rendered image to the grader's output directory
and verifies it meets the constraints: 1024x1024 PNG, < 1 MiB.
"""

import os
import shutil
import struct
import hashlib
import sys

# The pre-rendered entry.png lives at repo_root/out/entry.png relative to this script
REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_PATH = os.path.join(REPO_ROOT, "out", "entry.png")

def read_png_dimensions(path):
    """Read width and height from PNG IHDR chunk using struct."""
    with open(path, "rb") as f:
        # Skip 8-byte signature
        f.read(8)
        # Read chunks until IHDR
        while True:
            chunk_header = f.read(8)
            if len(chunk_header) < 8:
                raise ValueError("Truncated PNG chunk header")
            length = struct.unpack(">I", chunk_header[:4])[0]
            chunk_type = chunk_header[4:8]
            if chunk_type == b"IHDR":
                ihdr_data = f.read(length)
                if len(ihdr_data) < 8:
                    raise ValueError("Truncated IHDR chunk")
                width = struct.unpack(">I", ihdr_data[:4])[0]
                height = struct.unpack(">I", ihdr_data[4:8])[0]
                return width, height
            # Skip chunk data + CRC
            f.seek(length + 4, os.SEEK_CUR)
        raise ValueError("IHDR chunk not found")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")

    # Copy the pre-rendered image
    shutil.copyfile(SRC_PATH, out_path)
    os.chmod(out_path, 0o644)

    # Verify constraints
    size = os.path.getsize(out_path)
    width, height = read_png_dimensions(out_path)

    print(f"Copied {SRC_PATH} -> {out_path}")
    print(f"Size: {size} bytes ({width}x{height})")

    # Verify constraints
    if width != 1024 or height != 1024:
        raise ValueError(f"Expected 1024x1024, got {width}x{height}")
    if size > 1048576:
        raise ValueError(f"File too large: {size} bytes (max 1048576)")

    # Print sha256 for verification
    with open(out_path, "rb") as f:
        sha256 = hashlib.sha256(f.read()).hexdigest()
    print(f"SHA256: {sha256}")

    return 0

if __name__ == "__main__":
    sys.exit(main())