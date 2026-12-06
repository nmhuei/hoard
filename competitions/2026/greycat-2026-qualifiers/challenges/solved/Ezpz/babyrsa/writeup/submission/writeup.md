# babyRSA — Ezpz — 100 pts

> **Submission Writeup** — the organiser hand-in ticket (short). Audience: the organisers.

**Flag:** `grey{th1s_15_pr0b4bly_t00_34sy_n0w4d4y5_1n34v80n23}`

## 1. Solve script
See `solve/solve.sage` (curated — Coppersmith small-roots + decrypt; recovers the flag end-to-end). Params (N, e, c, p_msb) are baked in from the handout.

## 2. TL;DR — vuln + how to solve (≤100 words)
RSA with `N = p^2 * q`, `e = 65537`, and a leak `p_msb = (p >> 320) << 320` — the top 704 bits of the 1024-bit prime `p`, only 320 bits unknown. Because `p^2 | N`, set `F(x) = (p_msb + x)^2`, whose root mod `p^2` (a divisor `≈ N^(2/3)`, so `beta = 2/3`) is the missing low bits. Sage's `small_roots(X=2^320, beta=2/3)` reaches `~N^(2/9) ≈ 2^682 ≫ 2^320`, recovering `p` instantly. Then `q = N // p^2`, the non-standard totient `phi = p*(p-1)*(q-1)`, `d = e^-1 mod phi`, `m = c^d mod N` → flag.

## 3. Model used + how long it took
Model: Claude Opus 4.8 (claude/opus T2). Time: not recorded (single-pass solve, flag recovered first attempt on 2026-05-30).

## 4. Steering / particular prompts (chain of thought)
The two driving cues, identified at triage: (1) `N = p^2 * q` (repeated factor) signals Coppersmith rather than standard factoring; (2) `p_msb` leaks 704 of 1024 bits of `p`, leaving 320 unknown — well inside the small-roots bound. Key steering decision: **square the hint polynomial** to `(p_msb + x)^2` so the relevant divisor becomes `p^2 | N`, raising `beta` from `1/3` to `2/3` and the reachable bound from `~N^(1/9)` to `~N^(2/9)` — a huge margin that lets Sage's default epsilon converge with a small, fast lattice. Final wrinkle flagged: use `phi(p^2 q) = p*(p-1)*(q-1)`, not `(p-1)(q-1)`.
