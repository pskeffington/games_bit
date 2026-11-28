# games_bit engineering roadmap

Goal: ship at least one original, legally distributable NES homebrew ROM from a reproducible build, after independent emulator verification, with reusable architecture for subsequent NES games.

## Milestone register

| ID | Outcome | Dependencies | Owner | Acceptance gate | Initial status |
| --- | --- | --- | --- | --- | --- |
| M00 | sourced hardware/specification and decision baseline | repository inventory | A01 | source rows link to claims, reviewer checks scope | REVIEW |
| M01 | bootable NROM starter with controllable original sprite | M00 | A02 | clean assembly/link, header/size test, emulator boot and controls | REVIEW: build passed and user-confirmed gameplay, instrumented edge checks pending |
| M02 | reusable tile/sprite and game-loop framework | M01 | A03+A04 | build variant rules, test collision/frame states and 8-sprites-per-line checks | IN PROGRESS: three mode ROMs built in CI, new mode gameplay pending |
| M03 | original prototype with title, goals, scoring, fail/retry | M02 | A07 | recorded complete playthrough, no hard locks | NOT STARTED |
| M04 | APU music/SFX and input collision tests | M02 | A05 | perceptual playback review, DMC conflict checks if used | NOT STARTED |
| M05 | cross-emulator, region, performance, legal/accessibility audit | M03, M04 | A08 | deterministic ROM checksum and manual visual/audio report | NOT STARTED |
| M06 | public tagged homebrew release | M05 | A00 | ROM, source, license/asset inventory and release notes | NOT STARTED |

## Executable passes

| Pass | Preconditions | Deliverables | Verification | Failure / rollback |
| --- | --- | --- | --- | --- |
| M00-P01 | source discovery | research/LITERATURE_MATRIX.md, research/SOURCE_INVENTORY.csv | references and technical claims independently spot-checked | retain unresolved row with question |
| M01-P01 | ca65/ld65 installed | src/nes/main.s, src/nes/nrom.cfg, Makefile, CHR generator | make clean all; Python ROM checks | revert only pass files |
| M01-P02 | ROM passes build | emulator boot observation and screenshot | verify palette, sprite position, no corruption in MesenCE | reopen P01 with trace |
| M01-P03 | visible sprite | verified controller A/B/directions as applicable | right, left, up, down, corners and input ordering | isolate polling code |
| M02-P01 | controlled sprite prototype | modular entity/tile/state engine | CPU-cycle and vblank budgets, deterministic frame test | revert subsystem only |
| M02-P02 | engine stable | second original graphics set | palette, CHR layout and sprite-scanline stress test | revert asset addition |
| M03-P01 | engine and assets | game design doc and one vertical slice | manual full loop demonstration | retain last known-good ROM |
| M04-P01 | M02 complete | APU driver | no timer or IRQ regressions, emulator audio evidence | disable audio integration |
| M05-P01 | playable slice | regression suite and matrix | MesenCE plus second emulator, separate real-hardware flag | block release on mismatch |
| M06-P01 | prior acceptance | release package | checksum, provenance, instructions and human approval | do not tag |

## Working priorities
First: reproducibility, reset/NMI correctness, input, CHR. Second: visuals and collision. Third: audio and expanded mappers. Do not add MMC3, scrolling, save RAM, multiplayer, or a bespoke engine in the M01 scope.

## Acceptance evidence
See docs/ACCEPTANCE.md. Status denotes observed evidence, not estimated completion. Source compilation, emulator execution, and real-console testing are three different claims.

## First playable acceptance observation
User-confirmed interactive gameplay on 2026-11-27: keyboard movement worked, in-game actions behaved correctly and the counter advanced. Treat as a successful qualitative gameplay milestone, not proof of all E01–E10 criteria. Next targeted pass: A08 documents emulator/version and exact ROM hash, then verifies boundary and score-wrap cases; A02 reviews frame synchronization. See docs/GAMEPLAY_TEST_PLAN.md.

## M02 genre backend implementation pass
M02-P02A: A04/A06 authored a shared 6502 rules module, a machine-readable game registry, three cartridge variants (collect, chase, survival), and per-mode static packaging tests. Build evidence: [GitHub Actions run #44](https://github.com/pskeffington/games_bit/actions/runs/46103073103) passed five automated tests, compiled all four ROM outputs and validated headers, CHR, PRG and collect/starter equivalence. Status BUILT. A later survival damage-cooldown patch requires its own green CI evidence. A08 must test chase bounces, survival hits and scoring, and existing collect behavior in an emulator. The prior user's collect playtest applies to the earlier verified ROM, not automatically to a refactored binary.

## M02-P03 — NES best-practices gate and common state machine
- Purpose: carry the NES hardware/software literature findings into the working shared ROM engine before more genres are developed.
- Sources: NES-001/002/003/004/006/008/010/011; see research/BEST_PRACTICES_AUDIT.md for source segments, exact decisions, risks and validation actions.
- Code: src/nes/main.s now supports PLAY/PAUSE/GAME OVER state, Start-edge pause/restart, NMI frame serial, OAM update commit gate, explicit PPU scroll initialization and audio disable while no DPCM routine exists.
- Tests: tests/test_source_contract.py statically enforces key source contracts; actual ROM compilation and emulator behavior must still be recorded.
- Reviewer: A08 for input and state transition, A03 for NMI/OAM/PPU, A06 for build and checksums.
- Acceptance: four ROMs build, source-contract tests pass; emulator verifies Start toggle, terminal restart, target scoring and no partial OAM updates. Unverified visual UI/state indicators remain M02-P04.
- Failure/rollback: restore prior source revision if CI regresses; do not overwrite the user's previously tested build artifact.
- Status: IN PROGRESS, awaiting post-change CI and emulator evidence.
