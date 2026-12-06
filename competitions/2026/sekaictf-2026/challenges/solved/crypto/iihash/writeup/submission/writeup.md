# Iihash — Cryptography

**Flag:** `SEKAI{Im4g1n3_U5iNg_LLL_!n_d1ff3rEn7IAL_Cryp7aN@lySis}`

## 1. Solve script

`writeup/submission/solve/live_solve.py` (live driver, depends on `solve.py`, `known_seed_solver.py`,
`xxh3py.py` in the same directory).

## 2. TL;DR (≤100 words)

XXH3_128 uses a secret-seeded custom key: product terms $k_\text{lo} \cdot k_\text{hi}$ in the
accumulator are bilinear in the seed. Toggling high-half bit 0 of two lane-0 words in opposite
stripes of a 1024-byte message cancels direct-addition terms; the collision condition becomes a
single 32-bit equation in one seed half, solvable by carry/borrow DP. A few collision equations
reduce $2^{32}$ candidates to $O(10^2)$; an exact predicate confirms the value. Repeated for the
high half. With the 64-bit seed known, forge a 320-byte preimage by forcing every product term to
zero (setting one key half to zero), making the accumulator purely additive and fully invertible.

## 3. Model + time

Offline engine developed by **GPT-5.5 Pro** over four rounds (`attempt-gpt-01` through
`attempt-gpt-04`); live flag capture driven by **Codex** (`attempt-codex-01`).
Live wall-clock: **295 s** (163,857 hash oracle queries).

## 4. Steering / prompts

Rounds gpt-01 through gpt-03 explored SMT-based seed recovery (Z3, Bitwuzla, CVC5 — all timed
out) and established the pure-Python XXH3 model, the pair-isolation reduction, and the exact
half-collision predicates. Round gpt-04 was steered with the explicit suggestion to use
bit-toggle probes that cancel direct accumulator additions between two stripes, isolating one
seed half per equation. Codex was then prompted to drive the gpt-04 engine against the live
service and capture the flag autonomously.
