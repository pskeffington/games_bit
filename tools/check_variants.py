#!/usr/bin/env python3
"""Check multi-ROM cartridge invariants; this does not emulate CPU execution."""
from pathlib import Path
import argparse
import hashlib

def validate_variants(paths: list[Path]) -> dict[str, str]:
    if len(paths) != 4:
        raise ValueError("expected starter, collect, chase, survival ROM paths")
    data = [p.read_bytes() for p in paths]
    if data[0] != data[1]:
        raise ValueError("collect variant differs from starter regression control")
    if len({d[:16] for d in data}) != 1:
        raise ValueError("ROM headers diverge")
    if len({d[-8192:] for d in data}) != 1:
        raise ValueError("CHR bank diverges")
    if data[2][16:-8192] == data[0][16:-8192]:
        raise ValueError("chase PRG does not differ from collect PRG")
    if data[3][16:-8192] in (data[0][16:-8192], data[2][16:-8192]):
        raise ValueError("survival PRG must differ from other game types")
    return {p.name: hashlib.sha256(d).hexdigest() for p, d in zip(paths, data)}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("roms", nargs=4, type=Path)
    args = parser.parse_args()
    for name, sha in validate_variants(args.roms).items():
        print(f"PASS {name} sha256 {sha}")

if __name__ == "__main__":
    main()
