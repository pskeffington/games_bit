# Collect: static-target arcade game

Build with make build/nes_collect.nes. Assembly GAME_MODE=0.
Move the player using emulator keyboard direction mappings. Contact with a target increments the one-digit score and moves the target to a deterministic next position. Score wraps 9 -> 0. The existing nes_starter.nes must remain byte-identical to the collect variant.

Acceptance: ROM build, emulator target collision and score display, wrap, and screen bounds. Build checks are not gameplay verification.
