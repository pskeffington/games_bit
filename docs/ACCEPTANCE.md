# Verification and acceptance register

Evidence levels: PLANNED, IMPLEMENTED, STATIC CHECKED, BUILT, EMULATED, INSPECTED, ACCEPTED.
Do not silently infer later levels from earlier ones.

| Gate | Deterministic condition | Evidence | State at scaffold |
| --- | --- | --- | --- |
| G00 research | URL, technical claim, source category, local decision and uncertainty on each row | research matrix | IMPLEMENTED; independent audit PENDING |
| G01 assets | 8192-byte deterministic CHR; tile 0 blank; authored player/target/digits present | Python unittest | BUILT: 3/3 tests in Actions run 46102199430 |
| G02 linker | ca65/ld65 produce 40976-byte .nes for 16-byte header + 32 KiB PRG + 8 KiB CHR | make log + sha256 | BUILT: Actions run 46102199430 |
| G03 header | NES signature; 2 PRG, 1 CHR, mapper 0, NTSC, meaningful vectors | tools/check_rom.py | STATIC CHECKED: Actions run 46102199430 |
| G04 emulator | ROM boots and shows original sprites | user gameplay report, emulator version/screenshot not supplied | USER VERIFIED: played game with visible keyboard movement and score; instrumented evidence pending |
| G05 input | directional button tests and corner bounds produce expected movement | user gameplay report; frame trace not supplied | PARTIAL USER VERIFIED: keyboard movement and actions behaved correctly; corner and per-direction tests pending |
| G06 timing | sprite DMA, vblank and NMI within budget, no visible artifacts | profiler / trace | NOT RUN |
| G07 release | licensed content, instructions, checksums, second-emulator review | release manifest | NOT RUN |

CI is a proposal until the workflow actually runs. Build pass is not proof of correct visual rendering. Emulator pass is not proof of original hardware behavior.

## Human review
Before marking a milestone ACCEPTED, the reviewer records: pass ID, commit SHA, exact ROM SHA-256, tool versions, pass/fail evidence, defects and waiver rationale if any.

## M01-P01 actual build evidence (2026-11-28 UTC)
- Workflow: https://github.com/pskeffington/games_bit/actions/runs/46102199430
- Source head: `02bb3169d69d3871145a7a7e5a0c5cd6dc03aa2e`
- Executed: `make test` -> 3 tests passed; `make clean all` -> ca65/ld65 build and `tools/check_rom.py` PASS.
- ROM: `nes_starter.nes`, 40,976 bytes, SHA-256 `ecc9ef25ef2b80ba2605863eaeadc2133a6a939dba1c61e09713d80939470597`.
- Artifact: https://github.com/pskeffington/games_bit/actions/runs/46102199430/artifacts/15246061112
- Evidence level: BUILT + STATIC CHECKED. Emulator visual/input testing: NOT RUN; hardware test: NOT RUN. Build artifacts are not the same as accepted gameplay.

## Gameplay observation — 2026-11-27 (America/New_York)
The user confirmed the game ran and played, keyboard movement and gameplay actions behaved correctly, and the score counter increased. This is positive first-hand qualitative gameplay evidence from the user, distinct from captured input/PPU traces and physical console validation. E05 target collision/score behavior is supported qualitatively; score wrap, screen-edge tests, duration, exact ROM checksum used, and emulator version remain unconfirmed. No faults reported. Do not mark the full M01 milestone ACCEPTED until its remaining test receipt is attached.

## Multi-game backend build evidence
- [GitHub Actions run #44](https://github.com/pskeffington/games_bit/actions/runs/46103073103): all four mapper-0 NROM images assembled and validated; five Python tests passed. Starter and collect images were byte-identical. Chase and Survival had distinct PRG bytes while retaining the same CHR data.
- [GitHub Actions run #50](https://github.com/pskeffington/games_bit/actions/runs/46103098317): success after adding survival damage cooldown and hit-position changes.
- Evidence type: BUILT + STATIC CHECKED. The new Chase and Survival genres have not had emulator gameplay verified. The earlier user playtest of Collect does not prove the refactored ROM was re-tested.

## M02-P03 best-practices pass — compiled evidence (2026-11-28 UTC)
- [CI run #73](https://github.com/pskeffington/games_bit/actions/runs/46103621483) at source commit `ef0d0db07de10e83be1c95d31ad1153c42a81245`: SUCCESS, 12 Python unit/source-contract tests, all four NROM ROMs assembled/linked, header/vector/CHR checks PASS, starter=collect binary identity check PASS.
- [Full artifact](https://github.com/pskeffington/games_bit/actions/runs/46103621483/artifacts/15246209156) includes ROMs and linker maps.
- SHA256: starter and collect `fb1a204c8bf27e3da4ed6c3c77a628768b0dc2ebba27ffafda96d018440e0724`; chase `3d7d7458f06e050c99adad48d6393d006b98df5065a17fb6fb3a5e41c47dfce7`; survival `17565a38e488e2ff399adb0bd7b26076514296935eda770189a1471f98f02c7e`.
- Best practices source-to-code review: research/BEST_PRACTICES_AUDIT.md, linking OAM ownership, NMI framing, PPU warmup/scroll initialization, APU silence, and DPCM controller limitations to code and follow-up acceptance conditions.
- Acceptance level: BUILT + STATIC CHECKED. Source review does not prove crash-free runtime, NMI cycle budget, accurate pause/resume or terminal restart. Those are pending explicit emulator verification of this build.

## Multi-game load observation — 2026-11-27 (user report)
The user stated, "games load," following delivery of the four multi-game NES images. Record a positive user-reported load/boot observation for the game builds. The report does not identify emulator version, exact ROM filenames/hashes used, or whether all three modes were individually tested. Do not infer movement, score, Start pause/restart, survival damage, timing or hardware compatibility from loading alone. Status: USER VERIFIED (load only), detailed regression REVIEW.
