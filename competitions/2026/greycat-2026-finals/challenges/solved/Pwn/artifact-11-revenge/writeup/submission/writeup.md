# artifact-11-revenge — Pwn

**Flag:** `grey{bu+_t34ch3r_th15_w45_n0+_c0v3r3d_1n_cl455_acdf9c0db3fa012e}`

## 1. Solve script

`writeup/submission/solve/solve.py` (curated — the minimal set that reproduces the flag).

## 2. TL;DR (≤100 words)

Two bugs chain into a shell. Sending a leading-space string to heap slots 1 and 2 triggers a negative-index write (`strlen` returns 0, so `s[-1]--` corrupts the prior slot's NUL terminator), bridging all three heap slots into one long C string. That bridged string is fed into `correct()`, whose unbounded XOR-recurrence output overflows the on-stack buffer with no canary, planting `win+8` (0x401891, fixed non-PIE address) as the saved return address. On return, `system("/bin/sh")` fires.

## 3. Model + time

Codex (gpt-5.5) — single attempt (`solve/attempt-codex-01/`). Estimated wall-clock: ~1–2 hours autonomous.

## 4. Steering / prompts

None — fully autonomous Codex solve via the `solve-wave` harness. No human steering required beyond launching the session.
