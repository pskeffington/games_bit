# NES collectible prototype — gameplay/emulator validation

## Manual emulator procedure
Emulator: Mesen Community Edition (record exact version/OS and ROM SHA256). Do not claim PASS until recorded.

| Case | Procedure | Expected behavior | Status |
| --- | --- | --- | --- |
| E01 | Cold boot with no buttons | black background, player diamond, target icon, score 0 | NOT RUN |
| E02 | Hold right for 10 frames | player moves 10 pixels right within screen | PARTIAL: user reports keyboard-directed player movement; direction, frame count and displacement not recorded |
| E03 | Hold left/up/down independently | exactly one-pixel-per-frame direction | NOT RUN |
| E04 | Move into each corner | player cannot leave visible tile bounds | NOT RUN |
| E05 | Collide with first target at (48,80) | score increments 0->1, target relocates to (192,160) | PARTIAL USER VERIFIED: gameplay actions worked and score advanced; exact target coordinates and relocation not individually established |
| E06 | Collect nine more targets | score progresses through 9, then wraps to 0 | NOT RUN |
| E07 | Hold both left and right, up and down | deterministic result, no memory corruption | NOT RUN |
| E08 | Inspect PPU sprite OAM after NMI | 3 visible sprites with tile IDs 1,2,3+score | NOT RUN |
| E09 | Run 5-minute session with controls | no crash, PPU artifact or persistent input hang | NOT RUN |
| E10 | Inspect input with DMC disabled | stable controller reads | NOT RUN |

## Follow-up user gameplay confirmation — 2026-11-27 (America/New_York)
The user additionally confirmed: "game played, moved and acted correctly during game ply, the counter ticks up." This supports successful interactive execution, keyboard-driven player movement, gameplay action response, and visible positive score increments. This supersedes the earlier absence of score evidence, but does not establish the exact first-target location, per-frame movement, every direction, corner clamping, nine-target wrap, emulator version, ROM hash in use, or hardware compatibility. Record as **USER VERIFIED / qualitative playtest**, not independently captured emulator trace. No defects were reported in the observed session.

## Engineering notes
A player and a target on the same scanline count against the NES limit of eight sprites/scanline. Avoid assuming full 256-byte OAM is simultaneously visible. Rendering the sprite score as a tile rather than a background text layer is intentional until nametable writes are implemented. Color or timing inconsistencies must be captured with emulator screenshots and CPU/PPU breakpoints.

## Evidence receipt
Record branch/commit, compiler versions, ROM SHA256, emulator version, tested region, screenshot/trace paths, observed results, and any defects. Emulator acceptance is distinct from static tests and real hardware acceptance.

## User gameplay observation — 2026-11-27 (America/New_York)
User reports having run the compiled game using keyboard input in an emulator and verified that the on-screen player moves. This is direct user-reported interactive evidence, not independently captured emulator telemetry. Exact emulator/version, mapped keys, ROM checksum, movement directions, frame duration, screenshots, collectible collisions, score changes, and boundary cases were not supplied. Credit the narrow observed behavior (visible keyboard-controlled player movement) without marking E02's 10-frame quantitative criterion or E03-E10 accepted. Source: conversation confirmation. Follow-up: independently record representative input trace and test E04-E06.

## Multi-game load observation — 2026-11-27 (user report)
The user confirmed "games load" after the M02-P03 multi-cartridge build. Mark interactive loading as user-observed, not independently recorded. Exact ROM IDs, hashes, emulator version and the separate Chase/Survival mechanics tests remain to be captured. This report does not close E02-E10 or the new Start/pause/restart acceptance cases.
