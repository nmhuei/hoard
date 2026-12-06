# caexor  (Crypto — 375)

**Flag:** `grey{why_lattice_enumerate_when_you_can_bkz}`

## 1. Solve script
- `solve/solve.py` — full solver: embeds the reference `word` class, builds the integer model over Z/29^16, derives the affine closed form, runs pure-Python LLL + Babai CVP with a small perturbation search to find a valid length-24 preimage, verifies it against the reference class, and fetches the flag from the live service (`--remote`).

## 2. TL;DR — vulnerability & solution
The custom `word` class is the ring Z/29^16: `+` and `*` are add/multiply mod 29^16. Each round does `h=(h+c)*f` then xors in `'a'*14+chunk`, so the xor only overwrites the two lowest base-29 digits. Overwriting those low digits equals a carry-free add of a bounded integer `m_k`, making the whole hash affine: `h_12 = K_add + Σ f^{11-k} m_k (mod N)`. This is a bounded modular linear congruence in 12 small unknowns — solved via LLL + Babai nearest-plane CVP, then perturbed until a carry-free, alphabet-valid preimage appears. Length-24 is the global minimum.

## 3. Model & time
Solved with **Claude Opus** — roughly **1.5–3 hours** (the solver itself is deterministic and runs in seconds).

## 4. Steering / prompts (chain-of-thought)
- "This `word` class with carry propagation and a dropped top carry — that's just base-29 positional arithmetic. Treat `+`/`*` as operations in Z/29^16 and verify the integer model against the reference class on random inputs."
- "The message is always `'a'*14 + chunk`. Since `'a'=0` and `(x^0)%29=x`, the xor only touches the two lowest digits. Figure out exactly which digits each op changes before calling this nonlinear."
- "Overwriting the low 2 digits = adding a bounded integer with no carry escaping upward. Unroll all 12 rounds and you should get an affine form in the `m_k`."
- "Now it's a bounded linear congruence mod N with 12 small unknowns — standard lattice CVP. Build the basis, LLL-reduce, Babai nearest-plane for a particular solution."
- "If the CVP point fails the carry-free / alphabet (no `{|}`) / first-char-not-`a` checks, perturb with small random combinations of the reduced basis and retry until one is valid."
