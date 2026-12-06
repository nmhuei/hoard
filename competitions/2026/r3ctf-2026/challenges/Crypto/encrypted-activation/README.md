# Encrypted Activation  ·  Crypto

## Challenge

_ret2shell challenge id `22` · game 1 · score 1000 (initial 1000, decay 30, min 100)_
_Category inferred (R3CTF does not disclose categories) — organiser label unknown; discipline set at solve time._

### Encrypted Activation

The remote server uses a fixed key. The evaluation keys are provided in the attachments.

## Handout

`attachment.zip` (33MB — FHE evaluation keys). Remote server uses a fixed key.

**Remote:** spin up via `POST /api/game/1/challenge/22/instance`, then `GET /api/game/1/instance` → `exposed_ports[].address`. See comp README 'ret2shell API map'.

## Analysis

- Codex attempt 01: handout is a custom TFHE-like evaluator. The service sends 5 seeded level-1 LWE ciphertexts encrypting base-4 digits and expects 5 LWE ciphertexts decrypting to the base-4 digits of `lut[x]`.
- `lut` is a full random-looking permutation over 0..1023; each output digit depends on all five input digits, so digit-local shortcuts do not apply.
- Implemented local parsers/key switching in `solve/attempt-codex-01/eval_core.py`; sandboxed self-test confirms level-1→level-0 key switching for normal digit ciphertexts.
- Codex attempt 03 resume: output ciphertext validation is bypassable once `lut[x]` is known: a submitted LWE with mask `[0]*16 + [1]*(N-16)` and body `Δ*digit` passes the nondegenerate-mask filter and decrypts to `digit` for every binary secret. Remaining blocker is input digit recovery from the seeded level-1 ciphertexts.

## Dead ends

- Codex attempt 01: naive unary PBS/blind rotation is still incorrect/slow; external product validates, but full blind rotation needs further correction/optimization.
- Codex attempt 01: scaled-index LUT lookup using `5*DELTA == 2^64-1` is mathematically tempting, but scaling also amplifies ciphertext noise, causing slot drift on local tests.
- Codex attempt 01: Z3 high-bit recovery on cancellable KSK samples (`4096*ksk[i][1]-ksk[i][0]`) timed out/terminated without a model.
- Codex attempt 02: visual/LSB-plane scan of `lut`, `bsk.bin.original`, and `ksk.bin.original` across raw byte planes, u32/u64 planes, layout-aware KSK/BSK fields, and TFHE-width renders found only random/serialization structure and no flag-shaped text or hidden image.
- Codex attempt 02 resume: plaintext-domain affine/degree-5-over-F5 LUT bypass failed for every output digit; no pure LWE-addition/scalar route.
- Codex attempt 02 resume: q-ary lattice/Babai probes on cancelled zero-message KSK samples produced random-scale residuals (`heldout_ok 0/1024`), so that formulation did not recover lvl0.
- Codex attempt 02 resume: sandboxed reduced PBS sign/test-vector search with fast NumPy polynomial multiplication tested all 16 no-BSK-valid sign/order variants on exact lvl0 ciphertexts; none evaluated identity exactly (best 2/5).
- Codex attempt 03: file-carving/container sweep of the ZIP, central metadata/NTFS extras, slack/trailing bytes, nested gzip/bzip/JPEG candidates, binwalk signatures, and the apparent QCOW hit in `ksk.bin.original` found only false positives and no flag/payload.
