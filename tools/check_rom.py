#!/usr/bin/env python3
"""Check structural invariants of the NROM iNES ROM, not runtime correctness."""
from pathlib import Path
import argparse
import hashlib

EXPECTED_SIZE = 16 + (2 * 16384) + 8192


def validate(data: bytes) -> None:
    assert len(data) == EXPECTED_SIZE, f"length {len(data)}, expected {EXPECTED_SIZE}"
    assert data[:4] == b"NES\x1a", "invalid iNES magic"
    assert data[4:6] == bytes((2, 1)), "incorrect PRG / CHR bank counts"
    assert data[6] & 0xF0 == 0 and data[7] & 0xF0 == 0, "non-NROM mapper"
    assert not (data[7] & 0x0C), "unexpected NES 2.0 / reserved header bits"
    assert data[6] & 0x0F == 0, "unexpected mirroring/trainer/battery flags"
    assert data[8:16] == bytes(8), "unexpected reserved header fields"
    # End of 32 KiB PRG corresponds to CPU $FFFA-$FFFF.
    vectors = [int.from_bytes(data[16 + 0x7FFA + i:16 + 0x7FFA + i + 2], "little")
               for i in (0, 2, 4)]
    assert all(0x8000 <= v < 0xFFFA for v in vectors), f"invalid vectors {vectors}"
    assert data[-8192:-8176] == bytes(16), "expected blank CHR tile 0"
    chr_rom = data[-8192:]
    for tile_index in range(1, 13):
        tile = chr_rom[tile_index * 16:(tile_index + 1) * 16]
        assert any(tile[:8]), f"missing player/target/digit CHR tile {tile_index}"
        assert tile[8:] == bytes(8), f"unexpected second bitplane for tile {tile_index}"
    assert chr_rom[13 * 16:] == bytes(8192 - 13 * 16), "unexpected data outside authored tiles"
    assert len(set(vectors)) == 3, "NMI, reset and IRQ vector addresses must be distinct"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("rom", type=Path)
    args = parser.parse_args()
    data = args.rom.read_bytes()
    validate(data)
    print(f"PASS NROM size/header/vectors/CHR: {args.rom}")
    print(f"sha256 {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
