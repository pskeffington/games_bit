# NES hardware best-practice audit — M02-P03

Review date: 2026-11-27 America/New_York. Audit method: read NESdev technical reference text, compare code paths in src/nes/main.s and src/nes/engine/rules.inc, implement narrowly scoped corrections. This is a **source-to-code audit**, not a hardware measurement, frame capture, or peer-reviewed literature systematic review. Each claim has a reference and separate runtime-verification gate.

| Audit | Source / segment | Source category | Code location / risk | Action | Acceptance / remaining uncertainty |
| --- | --- | --- | --- | --- | --- |
| BP-01 | [NESdev PPU OAM — DMA](https://www.nesdev.org/wiki/PPU_OAM#DMA) | community technical reference | nmi copies $0200 shadow at every NMI; main writes OAM shadow asynchronously | add oam_ready commit gate around shadow edits, skip DMA while busy | static source invariant; debugger trace must verify no incomplete OAM transfer |
| BP-02 | [NESdev PPU power up state — Best practice](https://www.nesdev.org/wiki/PPU_power_up_state#Best_practice) | technical reference describing hardware behavior | reset PPU warmup | preserve two $2002 vblank waits before PPU setup | inspect cold boot and reset trace on MesenCE and hardware |
| BP-03 | [NESdev PPU registers — PPUSCROLL](https://www.nesdev.org/wiki/PPU_registers#PPUSCROLL) | community register reference | palette PPUADDR writes also influence internal address/scroll state | initialize $2005 twice after clearing latch with PPUSTATUS | emulator screenshot / scroll register trace pending |
| BP-04 | [NESdev Controller reading code — DPCM safety](https://www.nesdev.org/wiki/Controller_reading_code#DPCM_Safety) | hardware workaround reference | serial polling $4016 cannot be claimed DPCM-safe | disable APU via $4015 while no audio exists; prohibit DPCM playback until input routine reviewed | audible DPCM and controller concurrency test required before APU phase |
| BP-05 | [NESdev PPU OAM — DMA](https://www.nesdev.org/wiki/PPU_OAM#DMA) | hardware programming reference | OAM DMA usually takes 513 or 514 CPU cycles | keep DMA in NMI and do not modify buffer mid-transfer | emulator CPU timeline / missed-frame monitoring pending |
| BP-06 | [NESdev CPU memory map](https://www.nesdev.org/wiki/CPU_memory_map) | memory-map technical reference | $0200-$02FF OAM shadow; ZP variables separate | maintain explicit zero-page allocations and ensure $0300+ BSS does not alias OAM | linker map and symbol inspection pending |
| BP-07 | [NESdev iNES](https://www.nesdev.org/wiki/INES) | community format reference | hard-coded 32 KiB PRG/8 KiB CHR | validate four output images and mapper 0 header | CI build check |
| BP-08 | [cc65 ca65 documentation](https://cc65.github.io/doc/ca65.html) and [ld65 documentation](https://cc65.github.io/doc/ld65.html) | official project toolchain docs | assemble code and linker layout | keep build deterministic and save ROM checksums | compare hashes in CI and artifact |
| BP-09 | [NESdev PPU OAM — Sprite evaluation](https://www.nesdev.org/wiki/PPU_OAM#Internal_operation) | hardware rendering reference | only eight visible sprites per scanline | current three sprite case is small, but future entity pool needs scanline accounting | A03 sprite overflow test pending |
| BP-10 | [NESdev Controller reading](https://www.nesdev.org/wiki/Controller_reading) | hardware programming reference | serial $4016 is a virtual controller input despite user keyboard | keep controller polling distinct from emulator keyboard mapping; use Start edge from sampled bit 4 | keyboard and physical controller acceptance separately |

## Findings and corrections

1. **High — OAM ownership:** previously the NMI DMA read the same shadow region that the main loop could be updating. Committed changes set `oam_ready=0` before writing sprite bytes and `oam_ready=1` only after the final byte; NMI skips DMA when not ready. No double-buffering yet. This blocks partial-shadow transfer when the flag is cleared before shadow writes. It does **not** by itself prove absence of frame lag or tearing; trace still needed.
2. **Medium — state handling:** use an 8-bit monotonic NMI frame serial for main pacing. A state flag supports PLAY (0), PAUSE (1) and GAME OVER (2), with Start edge detection. Start after game-over calls `reset_round` to clear dynamic game state. No visible title, pause banner or game-over graphic exists yet, so release UI requirements remain open.
3. **Medium — PPU/APU init:** retain cold-start PPU warmup, set both scroll bytes to zero, and explicitly disable $4015 (APU channels) while deferring audio. Audio cannot be enabled until control-sampling and DMA interaction is investigated.
4. **Medium — gameplay validation:** earlier user verified an older collectible ROM and advancing counter. Refactoring changes ROM bytes: require emulator regression on new Collect, Chase, and Survival. Score-wrap and restart behavior are still unproven.
5. **Open — state transition display:** pause state is internal only, and survival GAME OVER freezes movement without text. Add original HUD art and explicit visual state in a later pass.
6. **Open — NMI lag handling:** OAM commit flag avoids copying a mid-write buffer but is not a full double-buffered command queue. A future design should check lag metrics and implement a buffer swap if frame workload expands.
7. **Open — test strength:** Python tests validate generated bytes and structural contracts; without instrumented execution there is no verified frame timing or controller behavior for new game modes.

## Decision / next verification
- Status: IMPLEMENTED, emulator review PENDING.
- Source citations above are contextual evidence for engineering assumptions. No independent original-hardware measurement performed.
- QA commands: `make test && make clean all`; then MesenCE: Cold boot each ROM; press Start to pause and resume; overlap target; score update; Survival three hits and Start restart; inspect $2000/$2005/$4014 and the OAM shadow state across NMI. Record ROM hash, emulator version, video and CPU trace.
