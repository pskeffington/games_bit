#!/usr/bin/env python3
"""Generate original deterministic 8 KiB CHR-ROM for the NROM collection demo."""
from pathlib import Path
import argparse

SIZE = 8192
# Eight pixel rows per sprite; low bitplane only (NES palette color index 1).
PLAYER = (0x18, 0x24, 0x42, 0x81, 0x81, 0x42, 0x24, 0x18)
TARGET = (0x00, 0x3C, 0x7E, 0x7E, 0x7E, 0x7E, 0x3C, 0x00)
# Hand-authored 3x5 digits, rendered at x=2..4 and y=1..5.
DIGITS = (
    ("111", "101", "101", "101", "111"),  # 0
    ("010", "110", "010", "010", "111"),  # 1
    ("111", "001", "111", "100", "111"),  # 2
    ("111", "001", "111", "001", "111"),  # 3
    ("101", "101", "111", "001", "001"),  # 4
    ("111", "100", "111", "001", "111"),  # 5
    ("111", "100", "111", "101", "111"),  # 6
    ("111", "001", "001", "001", "001"),  # 7
    ("111", "101", "111", "101", "111"),  # 8
    ("111", "101", "111", "001", "111"),  # 9
)


def tile(rows: tuple[int, ...]) -> bytes:
    if len(rows) != 8 or any(not 0 <= v < 256 for v in rows):
        raise ValueError("CHR tile must consist of eight 8-bit rows")
    return bytes(rows) + bytes(8)


def digit_tile(glyph: tuple[str, ...]) -> bytes:
    if len(glyph) != 5 or any(len(row) != 3 for row in glyph):
        raise ValueError("digit must be a 3x5 bitmap")
    rows = [0]
    for line in glyph:
        rows.append(sum((1 << (5 - x)) for x, bit in enumerate(line) if bit == "1"))
    rows.extend([0, 0])
    return tile(tuple(rows))


def generate() -> bytes:
    out = bytearray(SIZE)
    # Tile 0 blank, 1 player, 2 collectible, 3..12 digits 0..9.
    for index, rows in ((1, PLAYER), (2, TARGET)):
        out[index * 16:(index + 1) * 16] = tile(rows)
    for number, glyph in enumerate(DIGITS):
        index = 3 + number
        out[index * 16:(index + 1) * 16] = digit_tile(glyph)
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
