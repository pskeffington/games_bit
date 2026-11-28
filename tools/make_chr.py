#!/usr/bin/env python3
"""Generate original 8 KiB CHR-ROM: blank tile 0, outlined diamond tile 1."""
from pathlib import Path
import argparse

SIZE = 8192
DIAMOND = (
    0b00011000,
    0b00100100,
    0b01000010,
    0b10000001,
    0b10000001,
    0b01000010,
    0b00100100,
    0b00011000,
)


def generate() -> bytes:
    out = bytearray(SIZE)
    out[16:24] = bytes(DIAMOND)
    # Plane 1 stays clear: color index 1, transparent elsewhere.
    return bytes(out)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(generate())
    print(f"wrote {args.output}: {SIZE} bytes")


if __name__ == "__main__":
    main()
