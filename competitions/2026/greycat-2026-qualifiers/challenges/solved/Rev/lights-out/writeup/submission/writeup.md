# lights-out  (Rev — 711)

**Flag:** `grey{addin_redstone_2_my_rEsumE}`

## 1. Solve script
- `oracle.py` — RCON driver for the live Minecraft 1.21.11 machine: presses a lever (swaps concrete -> redstone_block), tick-sprints to settle, reads all 256 bulb latch bits.
- `extract2.py` — black-box extracts the 256x256 GF(2) toggle matrix `A` via a cumulative accumulation sweep (one settle per lever column).
- `solve.py` — solves `A*x = c` over GF(2), flips the one "dropped-wire" bulb to make it consistent, and decodes the unique printable solution coset into the flag.

(Supporting: `rcon.py` RCON client, `build_dp.py` datapack generator, `test_solver.py` GF(2) solver unit tests.)

## 2. TL;DR — vulnerability & solution
The handout is an offline Minecraft 1.21.11 world: a ~5.5M-block redstone "Lights Out" machine, 256 levers and 256 bulbs, no text or source. Static decodes fail because observers are edge-triggered (timing-dependent). We ran the real engine as a headless RCON oracle and black-box-extracted the 256x256 GF(2) toggle matrix `A` plus the displayed board `c`. The matrix is 17-regular except one bulb whose wire "dropped" (the prompt's hint), making `c` inconsistent. Flipping that one bulb makes `A*x = c` solvable; the unique printable solution decodes to the flag.

## 3. Model & time
Solved with **Claude Opus** — roughly **4–5 hours** (the ~30-minute matrix-extraction sweep was the longest single step).

## 4. Steering / prompts (chain-of-thought)
- "Every standard Lights-Out adjacency decode failed and the static GF(2) extraction gives rank-0 garbage — stop trying to read the bulbs as ASCII/base64."
- "The author literally tells you to crank `/tick rate`. The observers are edge-triggered — the logic is timing-dependent, so a timeless XOR is the wrong model."
- "Don't reimplement redstone timing. Run the genuine engine headless (exact 1.21.11, no world upgrade) and treat the whole machine as a black box over RCON."
- "`setblock lever[powered=true]` doesn't propagate to the lamp — power the lamp directly with a redstone_block, and press levers one at a time so the map stays GF(2)-linear."
- "'Dropped my cube, wires messed up' is literal: find the off-by-one wire — the cokernel vector points at bulb 213; flip it to make `A*x=c` solvable, then take the printable coset."