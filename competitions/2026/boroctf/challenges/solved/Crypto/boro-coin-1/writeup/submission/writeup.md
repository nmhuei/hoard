# Boro Coin 1 — Crypto — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{1b7ba9dafeb7c7a30fd8043a656c3ab89509db070dbd48b593d8e266b56ca22d}`

## 1. Solve script

`solve/solve.py` — scans all outgoing transaction DER signatures for a repeated `r` value, recovers
the private key via ECDSA nonce-reuse arithmetic, and prints it with inline self-verification.

## 2. TL;DR — vuln + how to solve (≤100 words)

Boro Coin signs transactions with secp256k1 ECDSA. Two outgoing transactions (Tx4 and Tx19) share
the same `r` value, revealing that the same nonce `k` was reused. Given two message hashes and two
`(r, s)` pairs with the same `r`, the private key is recovered with pure modular arithmetic:
$k = (h_1-h_2)(s_1-s_2)^{-1} \bmod n$, then $d = (s_1 k - h_1)r^{-1} \bmod n$. The recovered
private key is the flag.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~10 min (one attempt).

## 4. Steering / particular prompts (chain of thought)

Parsed all DER signatures, grouped outgoing transactions by `r`. Found the single repeated `r`
across Tx4 and Tx19. Applied the two-equation nonce-reuse formula. Verified the recovered key
reproduces both `s` values before submitting.
