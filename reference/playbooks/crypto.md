# crypto — playbook (tool invocations + attack catalog)

> `source sandbox/env.sh` first. Untrusted code → MCP `run_in_sandbox` / `sandbox/box`. Self-verify
> every flag via MCP `verify_flag(challenge_dir, solve_cmd, candidate, nonce)`. Flag: `SEKAI{...}`.

## Toolchain
- **Host `.venv`** (native arm64, trusted scripts): `pycryptodome(x)`, `sympy`, `z3`, `cvc5`, `gmpy2`,
  `primefac`, `factordb`, `pwntools` (oracle scripting). Run with `.venv/bin/python solve.py`.
- **SageMath 10.9**: `~/miniforge3/envs/sage/bin/sage solve.sage` — number theory, ECC, DLP, `fpylll` LLL/BKZ.
- **Coppersmith**: `toolkit/coppersmith-defund` (defund/coppersmith, multivariate `small_roots`). For
  univariate partial-`p`/known-bits use Sage's `small_roots`. flatter/cuso = on-demand (sandbox image).
- **SMT/CP** for relation-solving: `z3`, `cvc5`, OR-Tools CP-SAT (race N processes — no internal threads).

## Attack catalog (map primitive → attack)
- **RSA**: small `e`/stereotyped → Coppersmith; common modulus; Wiener (small `d`); Fermat (close `p,q`);
  LSB/parity oracle; Håstad; partial-key → Coppersmith; factordb for known `n`.
- **AES**: ECB cut-and-paste; CBC bit-flip / padding oracle; CTR/GCM nonce reuse (keystream/`H` recovery).
- **ECC**: smooth order (Pohlig–Hellman), invalid-curve, singular curve, anomalous (Smart), nonce-reuse ECDSA / lattice (HNP via fpylll).
- **PRNG**: LCG recovery; Mersenne untempering (623 outputs); truncated-LCG via lattice.
- **Hash**: length-extension (hashpump); fixed-point / collision misuse.
- **Lattice**: knapsack, HNP, hidden-number, Coppersmith — model as CVP/SVP, reduce with fpylll/flatter.
  BKZ β is time-walled `2^β`; gain dimension via flatter, never raise β blindly.

Interactive oracle → script queries with pwntools `remote()`, mind query limits.
