# File File Crocodile — Misc — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{n3v3r_sm1l3_4t_4_p0lygl0t_cr0c0d1l3}`

## 1. Solve script

`solve/solve.py` — extracts the 239-byte ZIP trailer from the PNG, restores the stomped PK magic bytes, and writes `recovered.zip`; then `unzip -P croc recovered.zip` yields the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The PNG handout is a polyglot: a valid 800×1280 image with a 239-byte ZIP appended after the IEND chunk. Every `PK` magic-byte pair in the ZIP was replaced with `FC` ("File File Crocodile" / "digested file signatures"). Fix the three magic bytes (`FC 03 04` → `PK 03 04`, `FC 01 02` → `PK 01 02`, `FC 05 06` → `PK 05 06`), write out the result as a ZIP, then decrypt with password `croc` (the "only word he knew").

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 attempt, approximately 10 minutes.

## 4. Steering / particular prompts (chain of thought)

Checked for trailing bytes after `IEND`, identified the custom `FC` marker as a direct substitution for `PK`, restored in a single `str.replace` chain. Password lifted straight from the challenge flavour text ("only word he seemed to know was 'croc'").
