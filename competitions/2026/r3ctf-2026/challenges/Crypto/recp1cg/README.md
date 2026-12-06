# rECp1cG  ·  Crypto

## Challenge

_ret2shell challenge id `11` · game 1 · score 1000 (initial 1000, decay 30, min 100)_
_Category inferred (R3CTF does not disclose categories) — organiser label unknown; discipline set at solve time._

### rECp1cG

Quiet steps, old notes: 

https://eprint.iacr.org/2007/099.pdf

## Handout

`challenge.py` (crypto source; references eprint 2007/099 — 'Quiet steps, old notes').

## Analysis

- Exact adjacent x-coordinate relation from `P_{i+1}=P_i+G`:
  `F(X,Z)=X^2Z^2 -2X^2Zgx + X^2gx^2 -2XZ^2gx -2XZa -2XZgx^2 -2Xagx -4Xb + Z^2gx^2 -2Zagx -4Zb + a^2 -4bgx = 0 mod p`.
- Stronger x-only recurrence from adding `P_i+G` and `P_i-G`:
  `(x_{i-1}+x_{i+1})(x_i-g)^2 = 2((x_i+g)(x_i*g+a)+2b) mod p`.
  This cancels y and is the likely intended relation for the 21 noisy x-coordinates.
- For each interior state, the recurrence gives a bivariate equation in `(e_i, e_{i-1}+e_{i+1})` with bounds `(Delta, 2*Delta)`. This formulation validates on generated test instances but still needs a stronger known-modulus multivariate Coppersmith implementation to solve at `Delta ~= p^0.44`.

## Dead ends

- Attempt `solve/attempt-codex-01`: naive adjacent-pair/triple generic Coppersmith and sparse recurrence lattices were too weak; heavier bivariate `sumrec` jobs `j0041`/`j0042` stalled and were killed. Next attempt should use Sage+cuso/kionactf or a correct Herrmann-May/Jochemsz-May basis for the 3-term recurrence system, not repeat the generic pure-Python lattice.
- Attempt `solve/attempt-codex-01`: single `(e_i, e_{i-1}+e_{i+1})` bivariate solves appear to be the wrong abstraction; use the recurrence to build a simultaneous sparse monomial-linear modular CVP over all interiors. Prototype `linear_cvp_recurrence.py` needs weight/embedding work; scaled tests timed out or returned the zero vector.
