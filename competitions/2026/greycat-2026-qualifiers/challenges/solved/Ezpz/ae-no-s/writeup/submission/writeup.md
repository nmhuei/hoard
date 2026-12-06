# AE-no-S — Ezpz — 100 pts

> **Submission Writeup** — the organiser hand-in ticket (short). Audience: the organisers.

**Flag:** `grey{iT5_4LL_l1N3R_aLGyBeR?_a1WaY5_HaZ_B1n...}`

## 1. Solve script
See `solve/` (curated) — `solve.py` captures the flag. It reads the bundled
`output.txt` (the handout oracle dump), reconstructs the affine map, inverts it
over GF(2), and prints the flag. Run: `python3 solve/solve.py`.

## 2. TL;DR — vuln + how to solve (≤100 words)
The handout is hand-rolled AES-128 with SubBytes (and SubWord) replaced by the
identity. SubBytes is AES's only non-linear step, so the whole cipher collapses
to an affine map over GF(2)^128: `E(p) = L·p XOR k`. `output.txt` provides the
all-zero pair (giving `k = E(0)`) and 128 unit-vector basis pairs (giving the
columns of L). Build L, Gaussian-eliminate over GF(2) to get L⁻¹, then decrypt
each flag block with `p = L⁻¹·(c XOR k)` and strip PKCS7 — recovering the flag
without ever knowing the key.

## 3. Model used + how long it took
Model: Claude Opus 4.8 (`claude/opus T2`). Time: not recorded
(single attempt, solved 2026-05-30 ~10:20 per ATTEMPTS.md).

## 4. Steering / particular prompts (chain of thought)
The challenge title "AE-no-S" plus the in-code comment ("AES normally applies
SubBytes here. AE-no-S replaces it with identity") were the key steer: recognise
that removing the S-box makes AES fully linear/affine over GF(2). From there the
chain was: `k = E(0)` from the zero pair → columns of L from the 128 basis pairs
→ GF(2) Gaussian elimination for L⁻¹ → `p = L⁻¹·(ct XOR k)` per ECB block → strip
PKCS7. All steps self-verified (128 basis pairs reproduced, L⁻¹L = I, valid
PKCS7, flag starts with `grey{`).
