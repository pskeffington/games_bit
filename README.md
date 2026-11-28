# games_bit

Original, open-source homebrew games for NES-class 8-bit systems.

**Status:** the original collectible game was user-playtested successfully with keyboard movement and an advancing counter. A shared backend now builds three experimental NES game variants; chase and survival gameplay are not yet emulator-verified. Existing project license: MIT.

## First target
NTSC NES, NROM-256 (mapper 0), 32 KiB PRG-ROM, 8 KiB CHR-ROM, 6502-compatible assembly and a small playable collection fixture: player movement, collectible targets, and 0–9 score sprites. The source uses original procedurally generated CHR graphics.

## Build
Install Python 3, GNU Make, and the cc65 toolchain (`ca65` and `ld65`):

```sh
make test
make clean all
```

Expected artifact: `build/nes_starter.nes` (40,976 bytes). A checker validates iNES layout, file length, reset/NMI/IRQ vectors, and generated CHR tiles. A ROM that passes static tests still requires emulator validation; load it in Mesen Community Edition, document the emulator version, verify a player and collectible sprite appear, that directional controls work, and that collecting a target advances the displayed score.

Verified CI evidence: [Actions run 46102199430](https://github.com/pskeffington/games_bit/actions/runs/46102199430) assembled and validated the expanded ROM (SHA-256 `ecc9ef25ef2b80ba2605863eaeadc2133a6a939dba1c61e09713d80939470597`). [Download the ROM build artifact from GitHub Actions](https://github.com/pskeffington/games_bit/actions/runs/46102199430/artifacts/15246061112). Gameplay and visual emulator verification are still pending.

## Game modes

The shared 6502 engine builds `build/nes_starter.nes`, `build/nes_collect.nes`, `build/nes_chase.nes`, and `build/nes_survival.nes`. The new variants reuse movement, 8x8 collision, scoring, rendering and controller infrastructure. See [Game-type backend](docs/GAME_TYPES.md), [game catalog](games/catalog.json), and individual game descriptions under `games/`. The collector is the regression baseline; only the original collector has user-playtest evidence.

## Engineering best-practice audit

The next shared-engine pass applies NESdev hardware guidance to NMI/OAM ownership, PPU initialization, frame pacing, and input state transitions. See [source-to-code audit](research/BEST_PRACTICES_AUDIT.md). Compilation and source-contract tests do not establish emulator correctness for newly changed game modes.

## Research and coordination
- [ROM layout and gameplay fixture](docs/ROM_BUILD_SPEC.md)
- [Emulator gameplay test plan](docs/GAMEPLAY_TEST_PLAN.md)
- [Hardware/source literature crosswalk](research/LITERATURE_MATRIX.md)
- [NES hardware architecture](docs/ARCHITECTURE.md)
- [Engineering passes](docs/ROADMAP.md)
- [Acceptance evidence](docs/ACCEPTANCE.md)
- [Architecture decisions](docs/DECISIONS.md)
- [Agent operating policy](AGENTS.md)
- [Workforce roles and handoff](agents/WORKFORCE.md)

No Nintendo ROMs, disassemblies or proprietary music/assets are required. Add only original or appropriately licensed art/audio and log provenance before distribution.
