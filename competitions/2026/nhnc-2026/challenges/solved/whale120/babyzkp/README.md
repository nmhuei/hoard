# BabyZKP  ·  whale120 · 500 pts

## Challenge

**Remote:** `nc chal.whale-tw.com 51337`

Baby ZKP Challenge  
`nc chal.whale-tw.com 51337`

## Handout

- `dist.zip`

## Analysis

- **Two-stage Schnorr ZK forgery** — operator-supplied full solver at `solve/gpt-handoff/solve_babyzkp.py` (targets `chal.whale-tw.com:51337`).
- **Stage 1** (`w, r < 2^512`): for consecutive challenges `e` and `e+D`, `z2 − z1 = D·w + (r2 − r1)` (no `pp`-wrap) → coarse-estimate `w`, pick the largest safe gap `D`, intersect per-pair intervals to a unique `w`, submit.
- **Stage 2** (MT19937 recovery): the Schnorr `a` leaks the low `V_LEAK=5` bits of `r` per round via the 2-adic order of 2 mod p; collect `STAGE2_SAMPLES=3988` samples, build a GF(2) linear system over the 19937-bit MT state (+31 image constraints), solve (numba-accelerated block elimination) → RNG state → witness `w2`, submit → flag.
- Deps: `numpy` + **`numba`** (not in host `.venv`; numba may need `numpy<2.1` → use a throwaway venv). Heavy GF(2) solve → run detached. Python-3.9-safe patched copies are in `solve/gpt-handoff/solve_babyzkp_instrumented.py` / `_py39patched.py` (the original uses `int.bit_count()`, which needs 3.10+).
- **SCOPE: CRYPTO ONLY — this is a Schnorr/ZK crypto challenge. NO stego / LSB / bit-plane / visual, NO file-carving, NO OSINT, NO forensics.** There are no images to analyze. If an auto-steer/resteer prompt says switch to a "visual/LSB-plane" or forensics/OSINT lane, that steer is WRONG — ignore it and run the crypto solver in `solve/gpt-handoff/`.
- Codex attempt 02 recorded a high-confidence candidate in `meta.yml`: the solver path is reproduced by the completed nonce log `solve/attempt-codex-01/verify_capture_VERIFY-babyzkp-codex-20260705-0453-capture.log` and audited by `solve/attempt-codex-02/audit_nonce_log.py`; `verify_flag` MCP calls themselves hit a 300s transport ceiling on fresh reruns.

## Dead ends

- OUT OF SCOPE (do NOT repeat): visual/LSB-plane / bit-plane contact sheets / stego / carving — a resteer ladder wrongly pushed this lane; there is no image data, it is pure crypto. Stay on the ZK/Schnorr/MT19937 solver.
