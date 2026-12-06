# Boro Coin 2 — Crypto — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{304402202cbda85fc21f5e62f94d8378d2dad1a05bc5d5522d5a717f2bdf1df13d558ec70220033a47e398c6d81b053a235884c13b41f5618a6fa85715198a09beefdd5c3342}`

## 1. Solve script

`writeup/submission/solve/solve.py` — reads `transactions.json` from boro-coin-1, recovers the nonce $k$ and private key $d$ from the nonce-reuse pair (Transaction 4 + Transaction 19), re-derives original tx DERs bit-for-bit to validate, then forges and outputs the confiscation signature.

## 2. TL;DR — vuln + how to solve (≤100 words)

Transactions 4 and 19 in boro-coin-1 share the same ECDSA $r$ value (nonce reuse on secp256k1). This leaks the nonce $k = (h_1 - h_2)(s_1 - s_2)^{-1} \bmod n$ and private key $d$. The challenge says "reuse the nonce again", so we sign `Suspect:Boro_Confiscation_Committee:32.35` (the current wallet balance) with the same $k$, apply low-s normalization, and DER-encode. The result (lowercase hex, no prefix) is the flag.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 attempts, approximately 20 min total (first attempt used wrong amount 51.42 and omitted low-s normalization; second attempt fixed both).

## 4. Steering / particular prompts (chain of thought)

First attempt recovered $k$ and $d$ from the BC1 nonce-reuse pair correctly but guessed amount `51.42` (the starting wallet balance) and skipped low-s normalization. Escalated to a second attempt that: (a) computed the actual current balance $32.35$ by summing sender/recipient flows across all 20 transactions, (b) applied low-s ($s \leq n/2$), and (c) rigorously validated by re-deriving TX4 and TX19's published DERs bit-for-bit before forging the new signature.
