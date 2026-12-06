# Flipper's Dilemma — Crypto — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{F!ipP1n_0u+}`

## 1. Solve script

`solve/solve.py` — XORs each ciphertext byte with key `0x15` and prints the plaintext.

## 2. TL;DR — vuln + how to solve (≤100 words)

Description-only challenge. "Flipping" signals XOR; "0x15 times" gives the key byte directly ($k = 0\text{x}15 = 21$). The 20-byte ASCII ciphertext `wzgzVASnS4|eE${J%\`>h` from the description is decrypted with one line: `bytes(c ^ 0x15 for c in ct)`, yielding the flag. Known-plaintext confirmation: XOR `w` with `0x15` gives `b` (first byte of `boroCTF{`).

## 3. Model used + how long it took

Model: Claude Opus 4.8. Time: ~2 min (description-only, no files).

## 4. Steering / particular prompts (chain of thought)

Identified "flip = XOR" idiom and read `0x15` directly as the key from the description text. No handout to analyze. Verified with `assert pt == b'boroCTF{F!ipP1n_0u+}'` in the solve script before submission.
