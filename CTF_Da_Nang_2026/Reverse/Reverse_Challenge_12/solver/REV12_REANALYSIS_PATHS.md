# Rev12 LatticeAuth re-analysis: alternate paths and wrong assumptions

## Core statement from challenge

> LatticeAuth Downloaded The Whole Auth Model And It Turns Out The Password Is Whatever It Says It Is.

Important implication: do not assume the solve path is only `run TFLite -> argmax`. The wording suggests the downloadable model itself leaks enough information. Possible interpretations:

1. the password is encoded in weights/biases;
2. the model has metadata/signature/tensor-name leak;
3. server/API performs a different preprocessing than our local raw input;
4. verifier has a web/API bug or type-confusion path;
5. CTF flag submission may wrap the recovered 16-byte password differently.

## Confirmed facts

- Current instance model: `validator_d19f.tflite`, SHA256 `0ad372171fcc693dffd0edfbcb4e8f9fb4d8fdda80545bcf71995d86bf768aec`.
- Tensor suffix: `3ba30d527d`.
- Input tensor: `FLOAT32 [1,16]`.
- Graph: exactly two `FULLY_CONNECTED` ops.
- First op has fused ReLU; second op no activation.
- W1 is sparse: each hidden neuron uses exactly two byte positions with weight ratio `256:1`.
- W2 reject row is positive; W2 accept row is negative; accept bias is positive.
- External parser `tflite` package confirms there is no hidden custom op, no extra metadata beyond `min_runtime_version` and `CONVERSION_METADATA`, and only one signature `serving_default`.
- Web/API bounded probe found only `/`, `/verify`, `/validator.tflite`, `/api/verify`, `/robots.txt`; no openapi/docs/debug/env/source leak.

## Bad / likely wrong assumptions found

### 1. `argmax(output) == accept` under raw ASCII
Wrong. Raw printable ASCII makes hidden activations huge, so reject score dominates locally. Server returns false too.

### 2. `argmax(output) == accept` under common normalizations
Likely wrong or incomplete. Tested common modes including raw, `/255`, `/127`, printable normalization, centered variants, and several affine hypotheses; many local positives still server-false.

### 3. Tensor suffix/hash is directly the password
False for tested forms: suffix, hash chunks, `FLAG{suffix}`, `flag{suffix}`, tensor-name substrings.

### 4. TFLite parser bug / wrong weight layout
Ruled out. Local C TensorFlow Lite runner matches Python parser outputs.

### 5. Hidden FlatBuffer metadata leak
Ruled out by external `tflite` schema parser. Metadata only contains runtime/conversion info.

### 6. Common RNG seed replay from suffix/sha
No match for common Python/numpy seeding/shuffle methods. Seed path is still possible, but not the obvious direct form.

## Alternate paths still worth investigating

### Path A: generator encoding in biases
Most plausible offline path. Because each W1 row packs two byte positions as `hi + lo/256`, the password may be encoded by equations involving `b1 / W1_large`, not by evaluating arbitrary candidates.

Current d19f rows:

```text
row0 hi=7  lo=12  b/wh=0.08066079
row1 hi=5  lo=0   b/wh=0.07517390
row2 hi=3  lo=8   b/wh=0.12237179
row3 hi=14 lo=10  b/wh=0.10827109
row4 hi=9  lo=15  b/wh=0.15122214
row5 hi=6  lo=11  b/wh=0.08008244
row6 hi=4  lo=2   b/wh=0.04522169
row7 hi=13 lo=1   b/wh=0.08896311
```

Tried common scale `packed = S*(b/wh)`, but d19f produced no all-printable exact hit. Need broaden to affine `packed = C + S*(b/wh)` with stronger pruning or infer generator source.

### Path B: exact server preprocessing
The contradiction is: downloadable model locally accepts many low-activation regions under some preprocessing, but server denies our candidates. The unknown may be exact preprocessing: e.g. `x = f(ord(c), index, seed)` rather than simple global affine.

Need infer from model generation or test tiny set of diagnostic probes, not brute force.

### Path C: API type path
Known API behavior:

- string length 16 printable -> accepted as request, usually `ok:false`;
- list of 16 printable ints -> accepted as request;
- floats/nonprintable/wrong length -> `400`.

Remaining to test carefully: JSON duplicate keys, nested `[ [..16..] ]`, `password` plus alternate field names, Unicode byte-length vs char-length edge cases. This should be bounded, not brute force.

### Path D: CTF flag wrapping
The service validates a 16-byte password; CTF expects a flag. Even after finding service password, submission may be `FLAG{password}`, `flag{password}`, or password itself. Do not assume until one service `ok:true` exists or platform response confirms.

### Path E: source reconstruction from challenge family
No source leak from web. But if another local challenge/container has generator code or a public challenge template with same phrase, that would shortcut. Local search so far found no source.

## Tools added

Created workspace-local venv:

```text
.venv_rev12_tools/
```

Installed:

```text
tflite
```

New scripts/reports:

```text
dump_tflite_full.py
tflite_full_dump.txt
extract_arrays_tflitepkg.py
arrays_from_validator_old_0f33d01d.npz
arrays_from_validator_new_e035f798.npz
arrays_from_validator_d19f.npz
reanalyze_rev12_arrays.py
rev12_arrays_reanalysis.txt
bounded_web_probe_d19f.txt
seed_replay_test.txt
decode_common_scale_fast.py
bias_common_scale_fast.txt
```

## Next concrete solving plan

1. Build an optimized affine/bilinear decoder for `packed = C + S*(b/wh)` across all rows, with printable constraints and minimal tolerance.
2. Add index/seed-dependent transforms, e.g. `packed = C_i + S*(b/wh)` where `C_i` comes from row number or pair position.
3. Run only 5-10 live verifier tests from the strongest distinct candidates.
4. If still false, pivot to API edge tests, not more model threshold brute force.
