# Numerical Algebra Task

Read `handoff.json` and only the numerical artifacts it names.

You are an expert computational algebraist and numerical cryptanalyst. Solve the stated finite-dimensional mathematical system. Work only inside this directory.

Required deliverables:

1. `reproduce.py`, which loads `observations.json` and derives the unknown parameter vector `k` deterministically without external input or interactive prompts.
2. `solution.json`, containing every unknown in the schema's stated order and representation:
   `{"k": "<32 hex characters representing the 16 bytes of k>"}`
3. `verification.md`, showing each constraint, bound, and residual check.

Mathematical Context:
We consider the standard 128-bit 10-round Rijndael SPN permutation over GF(2^8) with irreducible polynomial x^8 + x^4 + x^3 + x + 1 (0x11b).
The unknown is the 16-byte initial round parameter vector `k` in GF(2^8)^16.

The artifact `observations.json` contains:
- `primary_observations`: 9 observation pairs, each containing:
  - `input`: 16-byte input vector.
  - `nominal`: exact 16-byte output vector of standard 10-round Rijndael under parameter `k`.
  - `perturbed`: 16-byte output vector produced when an internal state difference is introduced during evaluation under the same parameter `k`.
  - For each observation, all 16 bytes of `perturbed` differ from `nominal` (full state diffusion).
- `target_blocks`: three 16-byte vectors to invert under `k`.

Mathematical Formulation & Directions:
1. Observations & Negative constraints:
   - Classical single-byte fault before Round 8 MixColumns (Piret-Quisquater) yields 0 candidate intersections across the pairs, ruling out a single-byte fault before Round 8 MixColumns.
   - The state difference before Round 10 SubBytes is not constant across inputs, ruling out a single fault in Round 10 or Round 9 after MixColumns.
2. Target candidate models:
   - Model A (Round 7 Middle-Round Fault):
     A sparse difference (e.g., single-byte in GF(2^8)) before Round 7 MixColumns propagates to 4 non-zero bytes after Round 7 MixColumns, 16 non-zero bytes after Round 8 MixColumns, and full diffusion across Rounds 9 and 10.
     Model the system over the last 2-3 rounds using SMT (Z3) / algebraic constraints or Meet-in-the-Middle over the 9 observation pairs to solve for the unique round key w_10 and parameter vector `k`.
   - Model B (Key Schedule Fault):
     A fault occurs during key expansion (e.g. in SubWord, Rcon, or a round key register), causing evaluations to run with perturbed round keys.
   - Model C (Infective Countermeasure / Algebraic Perturbation):
     The module applies an algebraic infection function or dual-path error mask to the internal state.
3. Verification & Solution:
   Derive the unique 16-byte parameter vector `k` such that:
     Rijndael_forward(k, obs['input']) == obs['nominal'] for all 9 primary observations.
   Once `k` is found, compute the forward residuals, write `solution.json` containing:
     `{"k": "<32 hex characters>"}`
   and document the verification in `verification.md`.
