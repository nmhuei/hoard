# wintertime 2 — Crypto

**Flag:** `grey{th1s_1s_why_y0u_must_MASK_y0ur_valu3s!}`

## 1. Solve script

`writeup/submission/solve/solve.sage` — runs in any SageMath environment with the handout modules on the path.

## 2. TL;DR (≤100 words)

The POKÉ-based key-generation publishes `hint = (X_A, Y_A)` alongside `(delta*X_A, delta*Y_A)` in the public key, leaking the secret mask `delta` via a Weil-pairing discrete log in the smooth $5^{18}$-order group (Pohlig–Hellman). The x-only 2-power torsion images additionally leak `deg*(A-deg) mod 4A` through the Weil-pairing determinant; a 2-adic Hensel lift recovers the secret degree `deg`. With both secrets in hand, standard POKÉ-style decryption via `EllipticProductIsogeny` recovers the shared secret and decrypts the flag.

## 3. Model + time

Solved by **gpt-5.5** (Codex harness, attempt-codex-01), single session. Estimated wall-clock ~60–90 minutes (triage + two probe scripts + final solver with Sage execution in Docker).

## 4. Steering / prompts

Fully autonomous — no human steering beyond the standard handoff prompt. The model identified both leakage paths (delta pairing DLP + degree Weil-pairing determinant) independently from source analysis and wrote the solver without hints.
