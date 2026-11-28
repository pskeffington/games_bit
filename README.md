# games_bit

Original, open-source homebrew games for NES-class 8-bit systems.

**Status:** initial research, engineering and agent scaffolding on a development branch. The NES starter source and CI configuration have been authored; an emulator-visible game has not been verified. Existing project license: MIT.

## First target
NTSC NES, NROM-256 (mapper 0), 32 KiB PRG-ROM, 8 KiB CHR-ROM, 6502-compatible assembly and a one-sprite directional movement demonstration. The source uses original procedurally generated CHR graphics.

## Build
Install Python 3, GNU Make, and the cc65 toolchain (`ca65` and `ld65`):

```sh
make test
make clean all
```

Expected artifact: `build/nes_starter.nes`. A checker validates iNES layout, file length, reset/NMI/IRQ vectors, and generated tile bytes. A ROM that passes static tests still requires emulator validation; load it in Mesen Community Edition, document the emulator version, verify a sprite appears and arrow controls move within bounds.

## Research and coordination
- [Hardware/source literature crosswalk](research/LITERATURE_MATRIX.md)
- [NES hardware architecture](docs/ARCHITECTURE.md)
- [Engineering passes](docs/ROADMAP.md)
- [Acceptance evidence](docs/ACCEPTANCE.md)
- [Architecture decisions](docs/DECISIONS.md)
- [Agent operating policy](AGENTS.md)
- [Workforce roles and handoff](agents/WORKFORCE.md)

No Nintendo ROMs, disassemblies or proprietary music/assets are required. Add only original or appropriately licensed art/audio and log provenance before distribution.
