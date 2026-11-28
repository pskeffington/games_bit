# Verification and acceptance register

Evidence levels: PLANNED, IMPLEMENTED, STATIC CHECKED, BUILT, EMULATED, INSPECTED, ACCEPTED.
Do not silently infer later levels from earlier ones.

| Gate | Deterministic condition | Evidence | State at scaffold |
| --- | --- | --- | --- |
| G00 research | URL, technical claim, source category, local decision and uncertainty on each row | research matrix | IMPLEMENTED; independent audit PENDING |
| G01 assets | 8192-byte deterministic CHR; tile 0 blank; test tile nonempty | Python unittest | PENDING |
| G02 linker | ca65/ld65 produce 40976-byte .nes for 16-byte header + 32 KiB PRG + 8 KiB CHR | make log + sha256 | PENDING |
| G03 header | NES signature; 2 PRG, 1 CHR, mapper 0, NTSC, meaningful vectors | tools/check_rom.py | PENDING |
| G04 emulator | ROM boots on MesenCE and shows original sprite | screenshot + emulator version | NOT RUN |
| G05 input | directional button tests and corner bounds produce expected movement | emulator recording / input log | NOT RUN |
| G06 timing | sprite DMA, vblank and NMI within budget, no visible artifacts | profiler / trace | NOT RUN |
| G07 release | licensed content, instructions, checksums, second-emulator review | release manifest | NOT RUN |

CI is a proposal until the workflow actually runs. Build pass is not proof of correct visual rendering. Emulator pass is not proof of original hardware behavior.

## Human review
Before marking a milestone ACCEPTED, the reviewer records: pass ID, commit SHA, exact ROM SHA-256, tool versions, pass/fail evidence, defects and waiver rationale if any.
