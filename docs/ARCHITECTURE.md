# NES hardware and implementation baseline

## Scope
- NTSC NES/Famicom NROM-256, iNES/NES 2.0 mapper 0.
- 32 KiB PRG-ROM, CPU $8000-$FFFF; 8 KiB CHR-ROM, PPU $0000-$1FFF.
- Console CPU RAM: 2 KiB at $0000-$07FF; zero page at $0000-$00FF, stack at $0100-$01FF.
- CPU-side OAM shadow uses $0200-$02FF, aligned for $4014 DMA; remaining game state must not overlap.
- ROM vectors at $FFFA-$FFFF (NMI, reset, IRQ).
- Initial graphics: tile 0 blank and tile 1 generated from original pixel data; no Nintendo ROMs or art.

## Frame contract
1. Reset disables interrupts/rendering, initializes stack/APU/PPU-facing state and waits for safe PPU warmup.
2. Main loop waits for a vblank NMI tick, reads controller 1, updates player state, then prepares OAM shadow for the next frame.
3. NMI saves A/X/Y, transfers $0200-$02FF to OAM via $4014, sets an observable frame flag, restores registers, returns with RTI.
4. Palette and large nametable updates remain outside rendering and must be constrained to vblank or forced blank.
5. Current code does not promise glitch-free behavior without emulation evidence; review NMI/OAM-write concurrency before expanded gameplay.

## Input contract
Controller 1 is strobed at $4016 high then low, followed by eight serial reads of D0. Bit meanings must be tested; NESdev lists the serial sequence A, B, Select, Start, Up, Down, Left, Right. DPCM sample playback can interfere with reads: defer DMC until the audio agent chooses a safe polling strategy.

## Resource limits
- Visible picture: 256 x 240 pixels.
- OAM: 64 sprites, each represented by four bytes, with at most eight selected on one scanline.
- CPU graphics uploads during vblank have a limited budget; NTSC vblank is not a free-running graphics window.
- APU has 2 pulse, triangle, noise, and DMC channels; sound is deferred in M01.
- NROM has no bank switching and no assumed battery-backed save RAM.

## Directory boundaries
- src/nes: cartridge source, linker layout and hardware-facing routines.
- assets/chr: generated CHR output, excluded from Git and reconstructed by tooling.
- tools: deterministic asset creation and ROM validation, Python standard library only.
- tests: static and binary invariants, not a replacement for emulator review.
- research: source-to-claim crosswalk and research backlog.
- agents: workforce role ownership and evidence handoffs.
- docs: engineering decisions, roadmap, acceptance.

## Development stack
ca65 + ld65 (cc65 distribution) and Python 3. On supported hosts use make clean all and python3 -m unittest discover -s tests. Emulator evaluation targets Mesen Community Edition (MesenCE), with another emulator on the cross-emulator pass.

## Dependencies and provenance
The repo already holds an MIT LICENSE; it applies to authored source subject to its terms. Imported art/music/code requires an asset-level license record. Avoid redistributing commercial cartridges, proprietary characters, samples or copyrighted disassemblies.
