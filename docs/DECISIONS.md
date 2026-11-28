# Architecture decision log

| ID | Decision | Status | Reason / alternatives | Evidence needed to revisit |
| --- | --- | --- | --- | --- |
| ADR-001 | First target NROM-256 mapper 0, NTSC | ADOPTED for scaffold | lowest board complexity; MMC1/MMC3 deferred | gameplay demonstrably exceeds PRG/CHR capacity |
| ADR-002 | ca65 + ld65, explicit linker config | ADOPTED for scaffold | readable 6502, documented linker ROM segments | reproducible measured toolchain mismatch |
| ADR-003 | source-available original CHR from Python generator | ADOPTED for scaffold | no opaque or unlicensed art blobs | richer asset pipeline passes provenance review |
| ADR-004 | game update in main loop; DMA in NMI | PROVISIONAL | separation of simulation from rendering | emulator timing/OAM tearing investigation |
| ADR-005 | keep existing MIT LICENSE | PRESERVED | license already in initial repository commit | new asset licenses handled separately |
| ADR-006 | target Mesen Community Edition, not archived Mesen2 | ADOPTED for planned QA | Mesen2 repository redirects to maintained MesenCE | emulator availability or compatibility change |
| ADR-007 | PAL/Dendy deferred | DEFERRED | initial scope NTSC; region timing differs | M05 regional compatibility gate |

Add decisions before high-impact structural changes. Separate observed facts from architectural proposals.
