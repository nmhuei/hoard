# Verification report

Status: **unresolved; no parameter vector k recovered**. This report is an
artifact audit, not a proof that the nominal AES equations are unsatisfiable.
`reproduce.py` reproduces this audit and exits 2 to signal incomplete recovery.
No `solution.json` is generated because no verified value can be supplied.

Input SHA-256: `07e792a22a3f72d7566fa2d6945d5a3d05b8e21eb50ee3e5ce72f947f15ad542`.

## Representation and bounds

PASS: nine primary observations and three target blocks are present.
PASS: all 30 supplied vectors are exactly 16 bytes (32 hexadecimal characters).
PASS: every supplied byte satisfies 0 <= value < 256.
NOT CHECKED: the 16 unknown bytes k_i and their bounds 0 <= k_i < 256,
because no candidate k has been derived. The key domain contains 2^128 vectors.

## Output difference check

The following deltas are nominal XOR perturbed, not forward-encryption residuals.
Byte positions are zero-based in the serialized vectors.

| Observation | Output XOR delta | Changed bytes | Equal positions |
| --- | --- | ---: | --- |
| 1 | `ec058373037491ae1cce97e3c6cd39de` | 16 | none |
| 2 | `e79ff81cc4b615f5080da831ae869f43` | 16 | none |
| 3 | `dfb2b0c8ffb1bcaaf0f7c4c135002595` | 15 | 13 |
| 4 | `3301ccf9020f5ebbfe82bd36bb20cba1` | 16 | none |
| 5 | `85f79fbe60d1e12e8af2227fd2d5b5e8` | 16 | none |
| 6 | `6e51e98d3e4b600f9e4e97a8ae7491fe` | 16 | none |
| 7 | `de4ea7f73332315c54c2e01615305ae6` | 16 | none |
| 8 | `182949432871b029b8b497e0d0d5c9a9` | 16 | none |
| 9 | `7183dffb5ba826521828a8b5fc65af3a` | 16 | none |

FAIL: the stated premise that all 16 bytes differ in every observation.
Observation 3, byte 13: nominal = perturbed = `dd`.

A zero output difference byte does not itself disprove an earlier-round fault:
diffusion does not guarantee that every final difference byte is nonzero.
If the all-bytes-differ premise is treated as a mandatory constraint, the
supplied instance violates it independently of k. This does not establish
inconsistency of the nine nominal encryption equations.

## Remaining constraints and residuals

For observations 1 through 9, the required residual is
R_i(k) = AES-128_k(input_i) XOR nominal_i. Each must be 16 zero bytes.
NOT CHECKED (all nine): no candidate k is available for substitution.
No forward-encryption success or key uniqueness is claimed.

NOT CHECKED: each perturbed output results from the stated internal corruption
under the same k. The artifacts provide no precise corruption map, location,
magnitude, or rule linking corruption across observations. Models A, B, and C
are alternative hypotheses; none is selected and specified as an exact model.
In particular, unspecified infection masks cannot supply testable equations.
The two negative-model conclusions in TASK.md are assertions, not reproduced
checks in this audit. They neither provide a candidate k nor specify the
remaining perturbation model.

NOT CHECKED: inverse images of the three target blocks; these require k.
The target blocks have no supplied inverse values and add no known-pair constraints.

## What remains necessary

Correct the all-bytes-differ premise or the corresponding observation, and
supply a precise perturbation model if perturbations are intended to support
recovery. The nominal equations already define a finite candidate search, but
this audit supplies neither an efficient recovery method nor a uniqueness proof.
An exact perturbation model would permit further analysis; its availability
alone would not guarantee tractable recovery.

Run: `python3 reproduce.py`. Expected exit status: 2 (unresolved).
