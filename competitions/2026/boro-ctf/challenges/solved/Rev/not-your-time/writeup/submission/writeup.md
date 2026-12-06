# Not Your Time — Rev — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{N0t_nO+_tH3_FL@g}`

## 1. Solve script

`solve/solve.py` — two lines: apply bitwise NOT to each stored byte, mask to 8 bits, print the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

Non-stripped x86-64 ELF. `main` reads 25 chars via `scanf`, then loops comparing `input[i] == (~stored[i]) & 0xff` — a simple bitwise NOT check. Extract the 25 stored bytes from the disassembly, apply `chr((~b) & 0xff)` to each, and read off the flag. Verified by piping the result back to the binary ("Correct flag!"). Total: one `objdump`, one two-line script.

## 3. Model used + how long it took

Model: Claude Opus 4.8. Time: ~5 min (one attempt).

## 4. Steering / particular prompts (chain of thought)

Read the hint ("one of the trifecta of bitwise operations") as pointing directly at NOT. Disassembled with `objdump -d`; spotted `not eax` in the comparison loop; extracted the stored byte array; inverted offline rather than running the binary.
