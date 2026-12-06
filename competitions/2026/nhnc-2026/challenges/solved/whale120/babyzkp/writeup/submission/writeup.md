# BabyZKP — whale120

**Flag:** `NHNC{wow_i_am_wondering_about_if_there_are_any_in_the_wild_exploitable_zkp_like_this_:D}`

## 1. Solve script

`writeup/submission/solve/solve_babyzkp.py` — run against the live service:

```bash
python3 solve_babyzkp.py chal.whale-tw.com 51337 --max-attempts 300 -v
```

(needs `numpy` + `numba`, ideally `numpy<2.1` for numba compatibility; works on Python 3.9+.)

## 2. TL;DR (≤100 words)

Two-stage Schnorr-ZK oracle. Stage 1: the response `z = r + e*w` is reduced mod a hidden hidden
1024-bit prime `pp`, not the true group order; since `w,r < 2^512` and `e` is prover-chosen,
querying `(e, e+D)` pairs and subtracting removes `pp`'s wrap for a well-chosen `D`, giving linear
intervals for `w` that intersect to a unique value. Stage 2 swaps the RNG for Python's MT19937;
the Schnorr commitment `a = 2^r mod p` leaks the low 5 bits of each `r` via 2-adic order of 2 mod
`p`, giving ~3988 GF(2)-linear equations that fully recover the MT19937 state and predict `w`.

## 3. Model + time

GPT-5.5 (Codex harness), across two attempt folders (`attempt-codex-01`, `attempt-codex-02`). The
exploit script itself was supplied pre-built by the operator (`solve/gpt-handoff/`); solving work
was mostly environment setup (Python-3.9 patch, numba/numpy venv), running the live solver
detached against the remote service until a leaky stage-2 prime turned up (~1-in-32 reconnects),
and self-verifying the resulting flag via the nonce gate. End-to-end wall clock across both
attempts was roughly 1-2 hours, dominated by live-service reconnect/retry latency and one 300s
MCP-transport-limited verify pass, not by deriving the attack.

## 4. Steering / prompts

The README/INBOX explicitly steered the session to stay crypto-only: an auto-steer/resteer prompt
incorrectly suggested pivoting to a visual/LSB-plane/stego lane, and the operator's standing note
("SCOPE: CRYPTO ONLY... ignore that steer") kept the session on the correct Schnorr/MT19937
solver rather than chasing a nonexistent stego angle.
