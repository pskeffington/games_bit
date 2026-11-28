# games_bit agent operating contract

Objective: develop original NES/Famicom homebrew with readable 6502 code, reproducible ROM builds, and evidence-linked engineering decisions. The initial target is NTSC NROM-256 (mapper 0); do not silently substitute emulator-only behavior.

## Every agent must
1. Read README.md, docs/ARCHITECTURE.md, docs/ROADMAP.md, docs/ACCEPTANCE.md, and the applicable rows in research/LITERATURE_MATRIX.md before editing.
2. Choose one pass ID and declare the target files, dependencies, expected artifact, and acceptance check. Keep changes within the declared scope.
3. Preserve existing working files; do not replace other agents' work, force-push, add binary commercial ROMs, or copy proprietary sprites, music, or disassemblies.
4. Use original assets or material with a proven compatible license. Record the source and license for every imported dependency or asset.
5. Write maintainable 6502 assembly with register, RAM, PPU-timing, and side-effect comments where they matter. Avoid decorative comments and unverifiable claims.
6. Respect NTSC vs PAL timing differences. NROM is the only active mapper; propose others through a design decision before integrating.
7. Run applicable deterministic checks and record their actual commands and outputs. A file commit is not an emulator test.
8. Report: files changed, test evidence, known uncertainty, rollback point, reviewer, and next unblocked pass. Status vocabulary: NOT STARTED, READY, IN PROGRESS, BLOCKED, REVIEW, ACCEPTED.

## Coordinated workforce
The roles, reviewer matrix, and handoff format are in agents/WORKFORCE.md and agents/HANDOFF.md. These are role definitions for agents invoked by a human or orchestration environment; committing this file does not itself launch background workers.

## Mandatory merge gates
- Traceable hardware/reference citations for register or timing decisions.
- Passing clean ROM build and size/header checks for code changes.
- Emulator evidence for gameplay/rendering claims; hardware evidence separately when claimed.
- Cross-review by an agent other than the implementing role for PPU, input, APU, mapper, or timing changes.
- A human final acceptance decision for merging a milestone.

## Immediate pass
M01-P01: create the minimal NROM ROM, generate an original CHR tile, poll controller 1, and expose a movable sprite in an emulator. Do not mark gameplay visible until observed in an emulator.
