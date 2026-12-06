# Grey Yuumi  (Forensics — 799)

**Flag:** `grey{yuum1logg3r_4ttach3d}`

## 1. Solve script
- `reextract.py` — re-extracts all 81 zstd frames fresh from the `.rofl`, decides the correct de-obfuscation per frame (small chunks plaintext, big chunks/keyframes `^0x1d`), and writes clean plaintext frames to `plain/pXX.bin`.
- `repro.py` — for each periodic small chunk, parses in-range adjacent-`int16` `(x,z)` Summoner's Rift positions and scatter-plots the champion path **per chunk**, rendering the handwritten flag fragments.

## 2. TL;DR — vulnerability & solution
The `.rofl` is a hand-rolled Riot-replay look-alike: zstd frames carrying LoL gameplay chunks. Small periodic (~60s) chunks are plaintext; big chunks/keyframes are obfuscated with a trivial single-byte `XOR 0x1d`. Champion positions are `int16 (x,z)` SR map coordinates (verified by the spawn-fountain oracle at ~14683,14683). The trick: plot each small chunk's champion movement path **separately, not accumulated** — the player handwrote one flag fragment per chunk. The pcapng mouse-doodle (cats) is a decoy. Concatenating fragments gives the flag.

## 3. Model & time
Solved with **Claude Opus** — roughly **5 hours** of analysis.

## 4. Steering / prompts (chain-of-thought)
- "Two artifacts — the hint says 'alt-tabbed to draw cats.' Treat the pcapng cat doodles as a decoy; the flag is in the `.rofl`." (Split the decoy from the real path early.)
- "This isn't a stock Blowfish Riot replay — it's hand-rolled. Carve the zstd frames and figure out the per-frame obfuscation." (Led to `XOR 0x1d`.)
- "Every position scan is hitting noise — check whether saved frames got XOR'd twice. Re-extract from the raw `.rofl`." (Fixed the double-XOR contamination that stalled earlier scans.)
- "Validate the coordinate encoding before trusting it — use the t=0 spawn chunk; the fountains should land at known SR positions." (Confirmed int16 `(x,z)`.)
- "Stop accumulating all positions into one plot — it's a tangle. Render one chunk at a time and read the handwriting." (The unlock: per-chunk fragments grey{y / uum1 / logg3r_ / 4ttach / 3d}.)
