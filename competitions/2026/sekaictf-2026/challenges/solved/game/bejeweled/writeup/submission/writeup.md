# Bejeweled — Game

**Flag:** `SEKAI{th3_l4st_d4nc3_By_eana}`

## 1. Solve script

`writeup/submission/solve/solve.py` (requires `client.py` and `solver.py` in the same directory;
install `pyte` first: `pip install pyte`).

## 2. TL;DR (≤100 words)

Remote ncurses Bejeweled TUI (12×7 board, SGR mouse input, 45 s deadline) — reach Level 8
(score ≥ 17500) for the flag. We feed the raw ANSI stream into a `pyte` terminal emulator to
decode the board, then pick swaps by simulating match→clear→gravity cascades on known gems
(treating refills as unknown), choosing the move with the highest guaranteed total clears.
Response-driven drain (idle-socket detection) gives ~10 moves/s. Greedy-only stalls at Level 4;
cascade-aware reaches Level 7–8. Retry whole games on unlucky board RNG until one clears.

## 3. Model + time

**claude-opus-4-8** (autonomous solver session, `attempt-claude-01`). Single-session solve on
2026-06-28; the winning game attempt ran within the 45 s deadline. Earlier GPT sessions
(`attempt-gpt-01`, `attempt-gpt-02`) stalled because they lacked a live network path to the
service — they correctly identified the challenge type but could not connect.

## 4. Steering / prompts

None — fully autonomous. The solver session connected to the live service, reverse-engineered the
board geometry and scoring mechanics over the wire, iterated from a greedy baseline to a
cascade-aware move picker, and submitted the flag via the platform-adapter. No human steering
beyond the initial task description.
