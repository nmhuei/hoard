# deadgame2 — Misc

**Flag:** `SeKaiCTF{lol_fl2g_EN_TARO_HERO_GG}`

## 1. Solve script

`writeup/submission/solve/solve.py` — self-contained; reads the replay from
`handout/misc_deadgame2/DeadGame2.SC2Replay` (or a path passed as `argv[1]`).
No third-party dependencies beyond the Python standard library.

## 2. TL;DR (≤100 words)

The `.SC2Replay` is an MPQ archive. `replay.message.events` yields partial flag fragments via
in-game chat, and `replay.tracker.events` (Blizzard versioned-data encoding) records all unit
events. Owner-2 Protoss Probe deaths in three late game-loop groups (73086, 73290, 73563) carry
$(x, y)$ positions that form glyphs spelling `EN`, `TARO`, and an ambiguous four-letter word
resolved to `HERO` by brute-forcing all $26^4$ uppercase combos against the provided flag MD5.

## 3. Model + time

- **Model:** GPT-5.5 Pro (GPT handoff; misc specialist).
- **Harness:** gpt (`solve/attempt-gpt-01/`).
- **Approximate wall-clock:** single attempt session; elapsed time inferred as roughly 1–2 hours
  from the volume of exploratory scripts and visualisation artefacts in the attempt folder.

## 4. Steering / prompts

Autonomous solve — no human steering beyond initial challenge intake. The key pivot from "inspect
chat events" to "decode Probe death positions in tracker events" was reached independently by the
model. The MD5 oracle usage (brute-forcing the last word) was also model-initiated, not prompted.
