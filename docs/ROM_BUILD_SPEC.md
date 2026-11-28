# ROM production contract — games_bit

## Current cartridge
- NES NTSC, mapper 0 (NROM-256), iNES format.
- Bytes 0..15: 16-byte iNES header (NES<1A>, PRG banks=2, CHR banks=1, flags=0, remaining bytes zero).
- Bytes 16..32783: 32 KiB PRG-ROM, CPU addresses $8000-$FFFF. NMI, reset, IRQ vectors at PRG offset $7FFA..$7FFF.
- Bytes 32784..40975: 8 KiB CHR-ROM, 512 tiles at 16 bytes each, two 8-byte bitplanes per tile.
- Generated ROM file is **40,976 bytes**. No trainer, bank switching, PRG RAM saves, or battery flag.

## Authored graphics
| Tile IDs | Purpose | Pixel data | Status |
| --- | --- | --- | --- |
| 0 | transparent blank | all zero | implemented |
| 1 | player diamond | original 8x8 bitplane | implemented |
| 2 | collectible | original filled icon | implemented |
| 3..12 | score digits 0..9 | original 3x5 raster digit patterns | implemented |
| 13..511 | reserved | all zero | implemented |

All graphics originate from tools/make_chr.py; no external PNG/ROM source is required. Palette is currently embedded in src/nes/main.s. Palette changes and tile assignments must update this allocation table and automated tests.

## Memory allocation
- $0000+: frame_ready, buttons, player_x, player_y, score, target_x, target_y (zero page).
- $0100..$01FF: 6502 stack.
- $0200..$02FF: OAM shadow copied via $4014 by NMI. Sprite 0=player, 1=collectible, 2=score digit; all remaining entries hidden by Y=$FF.
- $0300..$07FF: unallocated work RAM (the linker declares BSS there for future game state).
- CPU $8000..$FFF9: code, constants, free PRG space padded with $FF.
- $FFFA..$FFFF: NMI/reset/IRQ vectors.

## Runtime game fixture
1. Initialize 2A03/PPU and populate sprites and palette while rendering is disabled.
2. NMI DMA transfers the $0200 shadow to sprite hardware once per frame.
3. The main loop polls controller 1 and moves the player one pixel per frame.
4. Collision with the stationary collectible increments a 0..9 score and selects the next deterministic target position.
5. Score digit is a sprite. It wraps from 9 to 0; an endless score loop is intentional for this fixture.
6. No sound, background playfield, persistent saves, scrolling, or game-over yet.

This is an original **ROM test game fixture**, not a complete commercial-style game. NMI ownership, frame update synchronization, object collision under all inputs and rendering correctness require emulator inspection.

## Build and reproduce
```sh
make test
make clean all
sha256sum build/nes_starter.nes
```

GitHub Actions uploads nes_starter.nes and nes_starter.map as a build artifact. Store SHA256 and compiler version with emulator acceptance evidence. In a CI regression, retrieve the failing log, restore the previous known-good branch commit, and isolate the changed subsystem. Never substitute a downloaded commercial ROM or mark build success as an emulator pass.

## ROM development backlog
- ROM-01: reproducible iNES/NROM image and vector/header/CHR checks.
- ROM-02: emulator reset/NMI trace, first-frame PPU palette, OAM and score visibility.
- ROM-03: controller input trace (single buttons, diagonals, simultaneous opposing directions); document DMC considerations.
- ROM-04: deterministic collection-playback test through score wrapping and all targets.
- ROM-05: synchronize game-state/OAM updates so mid-frame reads cannot tear.
- ROM-06: reusable asset manifest, distinct scene states, restart, font and HUD.
- ROM-07: migrate to mapper with PRG bank switching only if measured NROM limits are reached.
- ROM-08: second-emulator and physical-hardware tests (separately reported).
