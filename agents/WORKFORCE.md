# NES agent workforce

Role definitions for Codex/GitHub agent runs. Roles are capabilities, not automatically running workers. Default work-in-progress limit: one active pass per subsystem and one integrating agent.

| ID | Agent | Scope / owned paths | Handoff artifact | Independent reviewer |
| --- | --- | --- | --- | --- |
| A00 | Technical director | backlog, integration, docs/ROADMAP.md | prioritized pass with acceptance | A08 |
| A01 | Literature and provenance researcher | research/* | source-to-claim matrix, conflicts, archival links | A08 |
| A02 | 6502 runtime engineer | src/nes core initialization, stack, IRQ/NMI | documented CPU state and ROM build | A08 |
| A03 | PPU/graphics engineer | CHR, sprites, nametables, palette, vblank | frame budget and emulator screenshot | A08 |
| A04 | Input and gameplay engineer | controller polling, movement, game state | input trace and replayable scenario | A08 |
| A05 | Audio engineer | future src/audio, pulse/triangle/noise/DMC | timing and collision budget | A02 + A08 |
| A06 | Toolchain and CI engineer | Makefile, cfg, scripts, workflows | reproducible build logs, checksum | A08 |
| A07 | Game and asset designer | future games/*, original tiles, level specs | game design brief and license manifest | A03 + A08 |
| A08 | QA and emulation engineer | tests/*, docs/ACCEPTANCE.md | pass/fail matrix, emulator evidence | A00 |
| A09 | Accessibility and release reviewer | docs/releases, input usability, asset rights | readable instructions, provenance audit | A00 |

## Delegation interfaces
- A00 creates an engineering pass from .github/ISSUE_TEMPLATE/engineering_pass.md and defines one concrete acceptance test.
- A01 supplies the relevant literature rows before hardware assumptions are frozen. A01 marks conflicts and unknowns, not fake consensus.
- A02, A03, and A04 coordinate RAM addresses, frame timing, sprite memory, and input bit ordering in docs/ARCHITECTURE.md.
- A06 provides the canonical build command and records tool versions. No role independently invents an incompatible ROM format.
- A08 verifies the changed behavior independently and distinguishes static checks, emulator screenshots, and physical hardware observations.
- A09 checks names, controls, accessibility, and asset provenance before a tagged release. A00 decides integration based on evidence.

## Acceptance hierarchy
Planned -> implemented -> statically checked -> built -> emulated -> inspected -> accepted.
A role may advance only to the last observed step.

## First dispatch queue
- M00-P01 A01 with A08: source inventory and hardware facts. Status REVIEW; links collected, row-by-row replication pending.
- M01-P01 A02+A06, reviewed by A08: minimal ROM build and automated image checks. Status READY.
- M01-P02 A03, reviewed by A08: screenshot/palette/sprite OAM visual check. Status BLOCKED until M01-P01 builds.
- M01-P03 A04, reviewed by A08: controller movement and boundary behavior. Status BLOCKED until M01-P02.
- M02-P01 A07+A03: first original playable loop and documented asset pipeline. Status NOT STARTED.

## Multi-game backend pass ownership
- A04 owns `src/nes/engine/rules.inc` and the per-mode runtime contracts; no independent edits to 6502 initialization.
- A07 owns `games/catalog.json` and `games/<genre>/README.md` describing supported and planned genres; every game gets one unique ID, mode and ROM filename.
- A06 owns `Makefile`, binary invariant checks and the CI artifact containing all variants.
- A08 owns variant-specific gameplay playback and verifies each new game's ROM SHA256, movements, collision outcomes, timing and terminal states.
- A03 must review sprite rendering and OAM scanline limits before expanded mode HUD/UI work.
- A00 integrates after baseline regression and mode-specific emulator receipts, not on build success alone.
