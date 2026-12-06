# Half Bit Wonder — Crypto

**Flag:** `grey{bLe1cH3nb4Ch3R_iZ_n0_1_Hit_WonD3R_oK4y???}`

## 1. Solve script

`writeup/submission/solve/solve.py` — reproduced directly from `solve/attempt-codex-01/solve.py`.

## 2. TL;DR (≤100 words)

Twenty blocks each give 4096 samples $(a_i, z_i)$ with $a_i < 2^{20}$, constraining $y_t = r_t \cdot sk \bmod q$ via the half-MSB nonce condition $z_i + a_i y_t \bmod q < q/2$. Sorting by $a_i$ and intersecting modular intervals narrows each $y_t$ to a window of width $\approx 2^{222}$. These 20 constraints form a Hidden Number Problem solved with a scaled CVP lattice: diagonal $q$-rows plus one combined $r_t$ row, LLL-reduced and decoded with Babai nearest-plane. The recovered secret key decrypts the SHAKE256-XOR ciphertext.

## 3. Model + time

Codex (gpt-5.5), single attempt (`attempt-codex-01`). Estimated wall-clock: ~1–2 hours (autonomous single-session run).

## 4. Steering / prompts

None — fully autonomous Codex solve. No human steering after the initial handoff prompt.
