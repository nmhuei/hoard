# Efficient Encryption — Crypto — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{L@T1NSQAR}`

## 1. Solve script

`solve/solve.py` — builds the Sudoku grid from the transcribed clues, pins the target top row, runs backtracking to confirm the solution is consistent, and prints the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

`shelf.png` is a 9×9 Sudoku whose "digits" are nine leet glyphs (`@ 1 R A L N Q S T`). The challenge hint ("top shelf") points to row 0 as the flag location. Solving the Sudoku and reading the top row in the glyph alphabet gives `L@T1NSQAR`; leet-decoding (`@→A`, `1→I`) spells *LATINSQAR* = *Latin square*, the mathematical name for a solved Sudoku. Flag: `boroCTF{L@T1NSQAR}`.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~10 min (image transcription + Sudoku solve + verification).

## 4. Steering / particular prompts (chain of thought)

Noted the "top shelf" hint immediately mapped to row 0. Enumerated the nine distinct glyphs from the image, built the `sym→int` bijection, transcribed all givens, then wrote a standard backtracking solver in Python and pinned the target row to verify the solution is consistent with the puzzle constraints.
