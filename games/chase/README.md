# Chase: moving-target arcade game

Build with make build/nes_chase.nes. Assembly GAME_MODE=1.
Player moves with directional inputs while the target advances horizontally every four game frames and reverses at X=16 and X=232. Catching it increments score and relocates the target.

Acceptance: prove both bounce directions and collectible score in an emulator, and inspect timing under sustained input. New variant: gameplay NOT YET VERIFIED.
