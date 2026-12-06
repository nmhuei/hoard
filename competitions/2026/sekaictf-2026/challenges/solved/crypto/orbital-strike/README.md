# orbital-strike  ·  crypto · 500 pts

## Challenge

An orbital strike is an attack directed at a planetary surface from a weapon system stationed in space (orbit).

## Handout

- `crypto_orbital-strike.tar.gz`

## Analysis

- The printed `orbit` is produced by an outer affine recurrence modulo a 256-bit prime `P`, but the additive term at each step is the state of a second affine LCG modulo a 311-bit prime `p`.
- Since `p/P` is roughly `2^55`, each hidden inner state can be expressed as `m_i = e_i + h_i P` with a ~55-bit quotient `h_i`; however the low residue `e_i = y_i - A y_{i-1} (mod P)` is masked by the unknown outer multiplier and modulus.
- A potentially useful linear reduction: for samples `i=2..14`, any integer vector `c` satisfying `sum c_i y_{i-1}=0` gives `sum c_i m_i = sum c_i y_i + P n_c`.  Short integer relations among the known previous outputs may reduce the outer carry variables and could be useful in a future lattice attack.
- Taking first differences gives a cleaner reduction: with `delta_i = m_{i+1}-m_i`, `g_i = y_i-y_{i-1}`, and `d_i = y_{i+1}-y_i`, we have `delta_i = d_i - A*g_i + K_i P` and `delta_{i+1}=a*delta_i (mod p)`. Short exact relations among the known `g_i` eliminate `A`; `solve/attempt-gpt-02/relation_reduction.py` finds 11 such relations with 23-24 bit coefficients, yielding transformed values `Z_j+n_j P` where the hidden `n_j` should be only about 80 bits.
- A stronger relation lattice using both known rows `(g_i)` and `(d_i)` gives 10 exact relations with 51-52 bit coefficients. For these, the hidden moon-difference combinations are exact multiples `n_j P` with `n_j` expected around 106 bits; this removes the known term entirely but leaves a small-residue modular-polynomial problem over the hidden inner prime `p`.
- Solved path: use the extended orbit-difference list `G_0..G_12`. Short length-11 relations annihilating `G[0:11]`, `G[1:12]`, and `G[2:13]` produce consecutive transformed moon-difference sums that are exact `P`-multiples; the small quotients force a subspace of relation polynomials `C(x)` with `C(a)=0 (mod p)`.
- Pairwise resultants of those short root-polynomials share the hidden 311-bit inner prime `p`; taking a polynomial gcd over `GF(p)` recovers the inner multiplier `a`.
- After `p,a` are known, root relations in the original 12-entry `g` kernel give equations `z_i+n_i P = q_i p` with `n_i < sqrt(p)`. Rational reconstruction of `z_i/z_0 (mod p)` recovers the `n_i` ratios and therefore the outer prime `P`.
- The remaining unknown first moon difference `D` is a standard small-error HNP: `(D*C_i(a)-z_i)*P^{-1} (mod p)` must be an ~80-bit signed integer for every short relation. A small CVP/Babai step recovers `D`, after which the signs of `D*a^i mod p` identify the unique outer multiplier `A` and AES key `X`.
- Final verified flag from `solve/attempt-gpt-03/solve.py`: `SEKAI{orbital_strike_like_miku_miku_beam!!!}`.

## Dead ends

- Treating the printed `orbit` as a plain LCG fails: the standard determinant gcd of consecutive differences is `1`.
- Consecutive Hankel determinant gcds for low-order linear recurrences on `orbit` also do not reveal a large modulus; orders 2 through 6 only produced tiny gcds (`1, 1, 8, 16, 40`).
- Testing the printed orbit values themselves as AES-256 keys produced no printable plaintext with valid PKCS#7 padding.
- Directly applying gcd/geometric-LCG determinant tests to the transformed known sums `Z_j` from the first-difference relation basis still gives gcd `1`; the hidden `n_j P` corrections are essential.
- The reduced system from the short relation lattices was not solved in this attempt; it appears to need a multivariate Coppersmith/approximate-common-divisor step to recover the small `n_j` corrections together with `P`, `p`, and the inner multiplier.
- Full-strength LLL for the final multi-window relation bases can be slow or unstable in this environment. The working solve uses precomputed short relation bases from the public orbit differences and verifies them before use, then performs only the fast resultant/rational-reconstruction/HNP stages.
