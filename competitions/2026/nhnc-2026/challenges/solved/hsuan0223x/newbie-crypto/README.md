# newbie-crypto  ·  hsuan0223x · 500 pts

## Challenge

Please don't use AI to solve this challenge. :(

## Handout

- `chal.zip`

## Analysis

- `chall.py` encrypts all guest tickets and the admin ticket under AES-CTR with the same key and fixed nonce `ticket42`, so known guest JSON plaintext recovers the CTR keystream.
- `solve/attempt-codex-01/solve_ctr_reuse.py` uses the long known guest ticket to decrypt the full admin ticket and recover `NHNC{c7r_k3y57r34m5_5h0uld_n3v3r_r37urn}`; nonce-gated verification reproduced it with high confidence.

- **SOLVED (operator, crypto):** AES-CTR **nonce reuse** — every ticket uses the same key+nonce, so one keystream encrypts all JSON tickets. Known guest tickets leak the keystream; the long guest ticket covers enough keystream to decrypt the full admin ticket. Flag `NHNC{c7r_k3y57r34m5_5h0uld_n3v3r_r37urn}` (candidate — pending platform verdict / handout repro).
