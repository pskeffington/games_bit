# NES development literature / engineering crosswalk

Research status: curated primary/reference entrypoints; row-by-row independent source audit pending. These are technical references, not a peer-reviewed research synthesis. Each row joins a source, technical question, intended design consequence, and test. Do not present a source category as a claim that all details have been personally reproduced.

| ID | Source / URL | Type | Subject | Engineering implication | Validation task | State |
| --- | --- | --- | --- | --- | --- | --- |
| NES-001 | [NESdev CPU](https://www.nesdev.org/wiki/CPU) | community technical reference | 2A03/6502 memory and execution | assembly targets 2A03-compatible instructions | assemble, reset trace, instruction test ROMs | REVIEW |
| NES-002 | [NESdev CPU memory map](https://www.nesdev.org/wiki/CPU_memory_map) | technical reference | 2 KiB RAM, mapped I/O | reserve RAM and OAM shadow regions | assert symbol and buffer addresses | REVIEW |
| NES-003 | [NESdev PPU](https://www.nesdev.org/wiki/PPU) | technical reference | vblank, registers, rendering | guard palette/VRAM operations by timing | emulator PPU trace | REVIEW |
| NES-004 | [NESdev PPU OAM](https://www.nesdev.org/wiki/PPU_OAM) | technical reference | sprite object storage / limits | 4-byte sprite layout, 64 sprite entries | inspect OAM and scanline overflow | REVIEW |
| NES-005 | [NESdev NROM](https://www.nesdev.org/wiki/NROM) | mapper board reference | mapper 0 PRG/CHR variants | initial fixed 32 KiB PRG, 8 KiB CHR | ROM header+linker size assertions | REVIEW |
| NES-006 | [NESdev iNES](https://www.nesdev.org/wiki/INES) | file-format reference | 16-byte header, ROM layout | strict binary header and length test | test expected bytes | REVIEW |
| NES-007 | [NESdev NES 2.0](https://www.nesdev.org/wiki/NES_2.0) | file-format reference | expanded cartridge metadata | document conversion, remain iNES 1.0 in M01 | parser round-trip later | REVIEW |
| NES-008 | [NESdev Controller reading](https://www.nesdev.org/wiki/Controller_reading) | hardware programming reference | $4016 serial polling | read 8 buttons with strobe | replay directional tests; investigate DPCM glitches | REVIEW |
| NES-009 | [NESdev APU](https://www.nesdev.org/wiki/APU) | technical reference | 2 pulse, triangle, noise, DMC | audio deferred; preserve timers and DMA constraints | audible emulator test later | REVIEW |
| NES-010 | [cc65 ca65 documentation](https://cc65.github.io/doc/ca65.html) | official assembler documentation | 6502 assembler syntax, segments | canonical assembly source format | actual ca65 build | REVIEW |
| NES-011 | [cc65 ld65 documentation](https://cc65.github.io/doc/ld65.html) | official linker documentation | linker MEMORY/SEGMENTS design | controlled fixed image layout | map file and header verify | REVIEW |
| NES-012 | [Mesen Community Edition](https://github.com/MesenCE/Mesen2) | emulator project / debugger | CPU/PPU breakpoints and traces | primary target for human emulation QA | screenshot, trace, record version | REVIEW |
| NES-013 | [NESdev emulator tests](https://www.nesdev.org/wiki/Emulator_tests) | testing reference inventory | instruction/timing ROMs | use proven test ROMs where permitted | select and log suitable suites | REVIEW |
| NES-014 | [NESdev PPU rendering](https://www.nesdev.org/wiki/PPU_rendering) | technical reference | background/sprite pixel priorities | tile and sprite engine design gate | visible priority/overflow scenario | REVIEW |
| NES-015 | [NESdev Programming guide](https://www.nesdev.org/wiki/Programming_guide) | technical guide | initialization and rendering routines | review reset and PPU warmup sequence | debugger trace during first frames | REVIEW |

## Research priorities
R01 Verify source URLs and last relevant revision, recording access date and exact section. R02 reproduce memory maps, reset vectors and PPU initialization on a known-good emulator. R03 compare 6502 test ROM behavior against the assembly output. R04 quantify NTSC vblank DMA/sprite update constraints from traces. R05 catalogue mapper feature/cost tradeoffs (UNROM, MMC1, MMC3). R06 catalogue audio implementations and DPCM controller interference. R07 distinguish community explanations, official toolchain documentation, emulator source, and original hardware experiments.

## Evidence policy
Each new design decision must cite one or more NES-IDs and a command, trace or observable criterion. Preserve disagreements and regional differences as explicit unknowns. Never claim a community wiki page is a hardware measurement.

## Crosswalk pass M02-P03 — source-to-code best-practice audit
Review performed for NES-001/002/003/004/006/008/010/011, with source-linked claims and code-specific acceptance checks in [BEST_PRACTICES_AUDIT.md](BEST_PRACTICES_AUDIT.md). Status is **SOURCE REVIEWED / runtime reproduction pending**, not hardware-verified. Added new decision topics: main-thread OAM ownership, NMI frame serial, PPU scrolling after palette writes, $4015 channel silence prior to DPCM audio, Start-edge state transitions. Primary source locators (stable URL anchors), local code paths, observations, and open risks are recorded there. No source claim was validated using a commercial ROM.
