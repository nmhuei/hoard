# Efficient DSA Algorithm — Crypto

**Flag:** `grey{LFSR_i5_n0t_4_C5PRNG_at_aL1!!!}`

## 1. Solve script

`writeup/submission/solve/solve.py` (curated — the minimal set that reproduces the flag).

## 2. TL;DR (≤100 words)

The DSA scheme derives each signing nonce $k$ from a 32-bit LFSR instead of a CSPRNG, and leaks the 96 LFSR output bits that precede $k$.  Because the LFSR satisfies a linear recurrence over $\mathrm{GF}(2)$, 64 consecutive equations (from the 96-bit leak) uniquely determine the 32-bit feedback mask via Gaussian elimination.  Extending the stream 256 more bits recovers $k$ exactly; one modular equation $d = (sk - z) r^{-1} \bmod n$ then yields the private key, and the XOR ciphertext decrypts with $\mathrm{SHA256}(d)$ as the key.

## 3. Model + time

Solved by **Codex (gpt-5.5)** in a single autonomous attempt (`solve/attempt-codex-01/`).  Estimated wall-clock: under 10 minutes (one attempt, no dead ends).

## 4. Steering / prompts

None — fully autonomous.  The Codex session was launched via the standard `solve-wave` handoff; no human steering was required beyond challenge intake.
