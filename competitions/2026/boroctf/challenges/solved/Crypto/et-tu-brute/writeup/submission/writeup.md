# Et Tu, Brute — Crypto — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{@fr13ndn0mor3}`

## 1. Solve script

`solve/solve.py` — decrypts the ciphertext with Caesar shift 3 (letters only), prints and asserts the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The ciphertext `erurFWI{@iu13qgq0pru3}` is a Caesar cipher with shift +3. Known-plaintext analysis on the flag prefix `boroCTF{` reveals a constant per-letter offset of 3 (matching the "Brute/Brutus = 3 stab wounds" hint in the flavour text). Shifting every alphabetic character back by 3 (digits and symbols unchanged) recovers `boroCTF{@fr13ndn0mor3}` ("a friend no more" in leetspeak).

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~5 min.

## 4. Steering / particular prompts (chain of thought)

Known-plaintext analysis against the flag prefix to extract the shift; cultural cue ("Brute" → Brutus → 3) corroborated it. Standard Caesar decrypt with case-preserving, non-alpha pass-through.
