# Survival: dodge / endurance game

Build with make build/nes_survival.nes. Assembly GAME_MODE=2.
Avoid a hazard that steps horizontally toward your X coordinate every four game frames. Score advances each 60 game ticks. You have three collision hits; after the third, player movement freezes. The current score HUD does not show lives or a game-over screen, so this is a rules prototype, not a releasable complete game.

Acceptance: survive 60 frames, take three non-overlapping hits, verify terminal state, inspect collision replay and visual feedback. New variant: gameplay NOT YET VERIFIED.
