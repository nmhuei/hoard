# Coming Together — Pwn — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{tw0s_c0mpl3men+_M3}`

## 1. Solve script

`solve/solve.py` — sends `INT_MIN` to the remote, triggering a signed integer overflow that satisfies the win condition and prints the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The binary reads a user number, clamps `> 10000` to 1, and negates if negative; then computes `total = 2 + your_number` and prints the flag if `total < 0`. Sending `INT_MIN` (`-2147483648`) bypasses the negation guard: `neg(INT_MIN)` overflows back to `INT_MIN` in 32-bit signed arithmetic, so `2 + (-2147483648) = -2147483646 < 0` and the win condition fires.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~5 min (one attempt).

## 4. Steering / particular prompts (chain of thought)

Recognised the `INT_MIN` negation trick from reading the binary's logic: guard that negates negative inputs cannot handle the minimum representable signed value. Sent `INT_MIN` directly; no prior dead ends.
