# orbital-strike — Cryptography

**Flag:** `SEKAI{orbital_strike_like_miku_miku_beam!!!}`

## 1. Solve script

`writeup/submission/solve/solve.py` (curated — the minimal script that reproduces the flag).

## 2. TL;DR (≤100 words)

Two nested LCGs with mismatched prime sizes (outer 256-bit, inner 311-bit) produce 14 outer outputs.  First-differencing the outputs eliminates the unknown outer multiplier; sliding-window length-11 integer relations force the inner multiplier $a$ to be a common root of short polynomials modulo the unknown inner prime $p$.  Pairwise resultants of those polynomials share $p$; polynomial GCD over $\mathbb{F}_p$ recovers $a$.  Rational reconstruction gives the outer prime $P$; a four-sample HNP/Babai CVP recovers the first moon difference $D$.  Sign-testing recovers the outer multiplier $A$ and AES key $X$; AES-ECB decryption yields the flag.

## 3. Model + time

GPT-5.5 Pro (`attempt-gpt-03` was the winning attempt; preceded by two analytical/dead-end attempts `attempt-gpt-01` and `attempt-gpt-02`, a total of three active attempts).  Rough wall-clock: ~3–4 hours across three iterative sessions.  The winning solve script runs in ~11 seconds.

## 4. Steering / prompts

Autonomous multi-attempt GPT handoff.  The human provided the challenge handout and the flag format `SEKAI{...}`.  No specific steering prompts were required — the model independently identified the sliding-window resultant strategy in `attempt-gpt-03` after `attempt-gpt-01` confirmed standard LCG attacks fail and `attempt-gpt-02` established the first-difference relation algebra.
