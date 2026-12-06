# random_brainrot — Crypto

**Flag:** `grey{d4t4_4n4ly71c5_15_m4th_15_cRyp70_l0l_s1xs3v3n67676767}`

## 1. Solve script

`writeup/submission/solve/solve.py` (curated — the minimal set that reproduces the flag).

## 2. TL;DR (≤100 words)

The server reveals the logistic-map parameter $r$ and XOR-encrypts each byte with a 16-byte cycling SECRET. Sending 1800 zero bytes yields ciphertext from which we derive, for each of the 16 residues, a set of feasible $(SECRET[j], SECRET[j+1])$ pairs by intersecting logistic-map interval-transition constraints across all positions with that residue. A DFS over the 16 cyclic edge relations produces a unique 16-byte SECRET. Sending it back to the same connection triggers the flag.

## 3. Model + time

Solved autonomously by **Codex (gpt-5.5)** in `solve/attempt-codex-01`. One attempt; estimated wall-clock ~20–30 minutes for a live oracle session.

## 4. Steering / prompts

None — fully autonomous solve via the standard Codex specialist dispatch. No human steering required beyond challenge intake.
