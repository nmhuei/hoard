# Long Khipu Braids — Crypto

**Flag:** `grey{kn0t5_BiNd_s3CreTs_w1Th0Ut_w0rdZ_0ops_1_t1nK_i_Ti3D_mY_h4Ndz_2gether...}`

## 1. Solve script

`writeup/submission/solve/solve.py` — parses the SVG cord files into signed Artin generators, evaluates the 28-dimensional Lawrence-Krammer representation over $\mathbb{F}_{10000019}$ (with $q=17$, $t=42$), solves the linear system $X \sigma_i = P_i X$ to recover the conjugators for both parties, and opens the sealed cord using the commutator $A B A^{-1} B^{-1}$.

## 2. TL;DR (≤100 words)

The scheme is a non-abelian Diffie-Hellman in $B_8$: Bob and Alice each conjugate the standard generators by a secret braid and publish the result as SVG cords. The Conjugacy Search Problem is broken by the Lawrence-Krammer representation — a faithful linear representation mapping conjugation to matrix conjugation over $\mathbb{F}_P$. Solving the resulting $5488 \times 784$ sparse linear system recovers each conjugator up to scalar. The scalars cancel in the commutator $A B A^{-1} B^{-1}$, giving the exact shared state that decrypts the flag.

## 3. Model + time

Solved by **gpt-5.5** (Codex harness, `attempt-codex-01`), one autonomous session, approximately 1–2 hours wall-clock.

## 4. Steering / prompts

None — fully autonomous. The Codex session launched via `toolkit/launch` with the standard solve prompt; no additional human steering was required. The only human action was confirming the flag on the CTFd platform.
