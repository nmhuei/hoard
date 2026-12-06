# Jin Sakai — Pwn — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{gh0st_0f_3xpl01t4t10n}`

## 1. Solve script

`solve/solve.py` — raw socket driver; no pwntools required for remote. Sends phase-1 overflow payload then walks the phase-2 menu, draining ANSI output between steps.

## 2. TL;DR — vuln + how to solve (≤100 words)

Two chained C bugs: (1) `gets(buffer)` in a struct with `int samurai_hp` immediately after — 32 bytes of padding + `\xff\xff\xff\xff` overwrites `samurai_hp` to `-1`, satisfying the `<= 0` phase-transition check. (2) Phase 2 starts `samurai_hp = INT_MAX`; menu path 3→1→2→amount sends `1`, triggering `INT_MAX + 1` signed overflow to `INT_MIN`, which matches the win condition and prints `flag.txt`. No ROP needed — pure logic/integer exploitation.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 attempt, single session.

## 4. Steering / particular prompts

Decompiled `boss` to identify struct layout and adjacent-field overflow for phase 1. Recognised signed-integer wraparound as the win path for phase 2 (`INT_MAX + 1 = INT_MIN` in two's-complement). Remote wrapper (`server.py`) renders ANSI — no `PROMPT|` sentinel over the network, so the script sends lines blindly with short sleeps and drains with a socket timeout.
