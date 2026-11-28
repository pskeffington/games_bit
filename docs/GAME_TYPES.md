# Multi-game NES backend — architecture and genre roadmap

## Common engine
The current code uses one NROM-256 assembly source with a compile-time GAME_MODE. Shared hardware bootstrap, palette, input, player motion, sprite DMA, fixed CHR bank, HUD sprite and spawn table remain unchanged across game types. src/nes/engine/rules.inc owns collision and game-type policy. This avoids multiplying hardware bugs across three implementations and keeps the original game as a byte-for-byte regression reference.

Build targets:
- build/nes_starter.nes and build/nes_collect.nes: GAME_MODE=0. Static-target collection.
- build/nes_chase.nes: GAME_MODE=1. Horizontal-moving target bounces between 16 and 232.
- build/nes_survival.nes: GAME_MODE=2. Moving hazard follows player X every four frames, survival score per 60 frames, three-hit terminal freeze and 45-frame damage grace after the first two hits.

The ROMs share 16-byte iNES header, 32 KiB PRG, and 8 KiB CHR. Individual files are independent game cartridges, not a game-selection menu. This is deliberate for mapper 0.

## Backend subsystems
| System | Implementation | Next gate |
| --- | --- | --- |
| CPU reset / NMI / OAM DMA | Shared main.s | instrument NMI and buffer contention |
| Input | Shared serial controller read | keyboard-to-virtual-controller replay / DMC-safe polling |
| Entity state | player/target coordinates in zero page | RAM schema and general 8-object pool |
| Collision | 8x8 AABB in rules.inc returning carry | emulator overlap tests and boundary offsets |
| Score | one digit HUD (0..9) | multi-digit counter and HUD |
| Game clock | 8-bit game tick divider | monotonic frame counter and pause semantics |
| Target spawns | deterministic table of ten positions | seeded sequence generator and placement safety |
| Game mode rules | compile-time GAME_MODE 0,1,2 | run each ROM, confirm differing gameplay |
| Render | original generated CHR tiles, sprite-based OAM | sprite buffer synchronization and scanline loads |
| Audio | not yet implemented | event queue -> APU driver |
| Level/map | not yet implemented | nametable map and metatile collision |
| Save system | not yet implemented, no save battery | mapper decision and persistent state spec |

## Genre expansion backlog
| Genre | New mechanics | Shared dependencies | Status |
| --- | --- | --- | --- |
| Puzzle / maze | tile occupancy, turns, exit conditions, grid pathfinding | metatile collision, map loader | PLANNED |
| Platformer | fixed-point acceleration, jumping, gravity, slopes, collision response | physics tick, level data | PLANNED |
| Shooter | projectile pool, cooldown, spawn waves, damage events | entity pool, collision, APU | PLANNED |
| Racing | lanes, obstacles, speed ramp and time trial | movement, timers, map loader | PLANNED |
| Adventure | rooms, inventory, NPC triggers, flags | state machine, map loader, dialogue | PLANNED |
| RPG | stats, turn order, combat and progression | state machine, save/mapper policy | PLANNED |

## Milestone passes
- M02-P02A: assemble all four cartridge outputs and prove the collect variant matches the established starter.
- M02-P02B: QA team checks moving-target and survival timing in emulator. Capture three mode-specific videos or short traces.
- M02-P03: implement title/play/game-over/restart game-state machine. Survival must show remaining lives and explicit game-over.
- M02-P04: add fixed-size entity arrays with spawn/update/render contracts, event queue and isolated collision system.
- M02-P05: original 16x16 metatile engine, nametable update queue, level asset format and Python converter.
- M03-P01: playable vertical slice for maze; use the exact same engine.
- M03-P02: introduce projectile components and shooter prototype.
- M04: APU sound effects and music system, region-aware frame budgets.

## Agent boundaries
A02 owns CPU initialization and ABI, A03 PPU/OAM and tile transport, A04 gameplay states and rules, A06 per-ROM toolchain and CI, A07 genre manifests and design data, A08 independent emulator tests, A09 legal and accessibility review. A00 integrates only after the test receipts identify commit, artifact hash and observed emulator behavior.

## Verification
Build PASS means byte-valid ROMs, not gameplay correctness. New chase/survival modes are unverified in an emulator until their ROM hashes and behavior traces are recorded. Retain the previous user-verified collect ROM and compare its movement and scoring before any merge.

## M02-P03 state-management contract
- run_state zero-page value 0: PLAY, updates movement and rules.
- run_state 1: PAUSE, reads inputs only. Start rising edge returns to PLAY.
- run_state 2: GAME OVER, Start rising edge resets player position, score, mode timers, lives and target spawn. Only Survival currently enters GAME OVER upon three hits.
- Frame pacing uses `frame_serial` incremented in NMI and `last_frame` consumed in the main loop.
- Main sets `oam_ready=0` before editing OAM shadow, and commits with `oam_ready=1` after completing edits. NMI skips DMA unless committed. The source-to-hardware basis and remaining limits are documented in research/BEST_PRACTICES_AUDIT.md.
- These states have **no visible title/pause/end overlay yet**; game-level UI/asset implementation and emulator tests remain separate.
