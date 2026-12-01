#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam — make.fun bounty entry.

Writes one square PNG picture — a tiny honey-yellow robot buddy hugging
a steaming terracotta mug of coffee, latte heart on top, heart-tipped
antenna, warm cream-and-gold palette — to /output/entry.png.

The picture is drawn at build time (robot.html, rendered with the
lemo-opuscar library's Playwright Chromium to 1024x1024) and shipped in
this repository as entry.png (487,740 bytes, sha256
bf15f2093c94bef7441099963aede33bf746c7fb6cde0f313452b758522ad5f4); the
grading sandbox is stdlib-only, so this program only copies those exact
bytes. The copy is deterministic: every run writes the identical file.

Usage:
    python3 main.py                  # write the picture to /output/entry.png
    python3 main.py --dest out.png   # write it somewhere else instead
    python3 main.py --self-test      # check the gate, print the hash, exit
"""

import argparse
import hashlib
import os
import struct
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"

# Gate from RULES.txt: a whole PNG, at most 1 MiB, 1024 by 1024 pixels.
MAX_BYTES = 1_048_576
EXPECT_WIDTH = 1024
EXPECT_HEIGHT = 1024


def png_dimensions(data: bytes):
    """Return (width, height) from a PNG's IHDR chunk, or None if invalid."""
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def gate_ok(data: bytes) -> bool:
    """The bounty gate: whole PNG, <= 1 MiB, exactly 1024x1024."""
    if len(data) > MAX_BYTES:
        return False
    dims = png_dimensions(data)
    return dims == (EXPECT_WIDTH, EXPECT_HEIGHT)


def emit_picture(dest: Path) -> bytes:
    """Copy entry.png to dest byte-for-byte and verify the round trip."""
    data = SRC.read_bytes()
    if not gate_ok(data):
        raise ValueError("entry.png fails the gate; refusing to write")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    written = dest.read_bytes()
    if written != data:
        raise ValueError("round-trip mismatch; refusing to report success")
    return data


def self_check() -> int:
    """Verify the shipped picture against the gate and report its fingerprint."""
    data = SRC.read_bytes()
    dims = png_dimensions(data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"source: {SRC}")
    print(f"dimensions: {dims[0]}x{dims[1]}" if dims else "dimensions: not a PNG")
    print(f"bytes: {len(data)}  (limit {MAX_BYTES})")
    print(f"sha256: {digest}")
    print(f"gate: {'PASS' if gate_ok(data) else 'FAIL'}")
    return 0 if gate_ok(data) else 1


def parse_args(argv) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    default_dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"
    parser.add_argument(
        "--dest",
        type=Path,
        default=default_dest,
        help="where to write the picture (default: $MAKEFUN_OUTPUT_DIR/entry.png)",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="check the picture against the gate instead of writing it",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    if args.self_test:
        return self_check()
    try:
        data = emit_picture(args.dest)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes to {args.dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
