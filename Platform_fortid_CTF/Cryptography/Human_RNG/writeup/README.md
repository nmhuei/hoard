# Human RNG: recovery investigation (not solved)

No flag was recovered or independently verified. Nothing was submitted remotely, and no guessed flag was saved or hoarded.

## Inputs and verified structure

The local task describes a 52-byte `FortID{...}` message with a 44-character body. The supplied encoder uses QR version 6, error correction H, mask 0, and XORs its 1,681 modules with the final 1,681 key bits. The image contains 41 by 41 modules expanded to 410 by 410 pixels.

The QR payload consists of four RS(43,15) blocks over GF(256), polynomial 0x11d, with 28 parity bytes each. I regenerated the module placement and checked every cached ciphertext bit and mask against the image and QR geometry. All four blocks matched. Cached floating-point weights matched `aligned_f.npy` within the header's six-decimal rounding. The supplied RS generator also matched `reedsolo` and the codewords produced by `qrcode`.

The 60 data bytes are interleaved across the four blocks, followed by the 112 parity bytes. A block boundary can split a character across its two nibbles; candidates must agree across these boundaries.

## Search results

The supplied GPU program searched 774,840,978 block-0 candidates, representing six alphabet characters and a seventh-character high nibble of 6 or 7. Its best score was approximately 174.79, with prefix `vrqjig` and high nibble 6. This is a likelihood result, not a recovered flag.

That search omitted high nibble 5, required when the seventh body character is `_`. I added this case in `script/b0_all_nibbles.cu`, increasing the search to 1,162,261,467 candidates. Its best score was approximately 177.15 for `psp_pj` with high nibble 5. The copied program's printed candidate-count and throughput labels still describe the smaller original search; the loop bounds implement the larger search.

The suggested `try_sa` prefix scored about 120.28 with the seventh-character high nibble 6, including 119 hard-decision disagreements among its 224 parity bits. Neither that clue nor the other suggested word beginnings was established by the search. Clipping the weights and adjusting the decision threshold also produced no defensible English prefix.

The known 1,999-bit prefix alternates between consecutive bits approximately 70.17% of the time. I tested this measured bias as a local transition prior on neighboring modules whose key bits are determined by block 0 or fixed QR structure. This also failed to identify a convincing prefix. The modified sources and search logs are in `script/`.

## Observation alignment problem

The cached soft observations can be reproduced exactly from the optical-flow arrays:

```text
frame_feature = standardize(v_top) - standardize(v_bot)
aligned_f[i] = frame_feature[aligned_frame[i]]
```

Matching these values recovered the original frame alignment, from frame 190 through frame 5024. It contains **293 consecutive repeated-frame transitions**, with a longest run of **34 keystrokes assigned to one frame**. Thus those entries are not independent observations of separate keystrokes. The task's description of this vector as log-likelihood ratios does not establish a calibrated likelihood model.

The hard decisions match 522 of 544 known structural/ASCII bits in the diagnostic mask. This does not establish comparable accuracy on unknown parity regions, particularly if known bits influenced the original alignment.

I tested alternative bounded alignments against the available frame features and fixed QR bits. They degraded the tentative message text and did not establish a replacement alignment. Those experimental outputs must not be treated as a recovered keystream.

## Why exact verification is unavailable

`challenge/bitstream.txt` contains 1,999 known bits followed by `<1681-bits-redacted>`. The supplied encoder explicitly rejects that marker. Trying all 319 contiguous 1,681-bit windows of the known prefix did not produce a valid four-block RS decoding.

The audio and video entries in `script/` are symlinks to files outside this workspace. They were not opened, respecting the restriction that operations remain inside this directory.

For every candidate message one can define `key = ciphertext XOR QR(candidate)`. Re-encrypting with that constructed key necessarily reproduces the image. That is a circular consistency check, not independent evidence of the flag. No such check was recorded as a successful solution.

An in-directory original video/audio copy would permit renewed keystroke extraction. An independently obtained unredacted key would permit definitive decoding and zero-pixel-difference verification.

## Reusable local tooling

`solver/solve.py` replaces the original placeholder. It provides QR geometry reconstruction, RS deinterleaving, constrained generalized minimum-distance decoding attempts, observation diagnostics, and independent-key verification. The soft decoder is a heuristic, not a global maximum-likelihood solver. It currently finds no accepted flag.

Run diagnostics:

```bash
python3 solver/solve.py --diagnose
```

Attempt soft recovery with the existing files:

```bash
python3 solver/solve.py --soft-trials 2000
```

Decode and verify once an independent unredacted key is present inside this directory:

```bash
python3 solver/solve.py --key script/unredacted-bitstream.txt
```

The verifier checks all four RS blocks, parses the flag, and runs the original `challenge/encrypt.py` in a temporary directory under `script/`. It compares every output pixel with the preserved challenge image. Only after an exact independent match does it write `challenge/flag.txt` and mark local verification passed.

Synthetic tests in `script/test_solver.py` verified a valid QR/RS roundtrip, successful re-encryption with an independently generated fixture key, rejection of a wrong key, and rejection of a redacted key. Those tests do **not** verify the challenge flag.

No online research was performed. No external dictionary, outside-workspace media, platform API, or submission endpoint was accessed. The local hoard command was not run because there is no verified flag to hoard. `script/worker-report.json` truthfully records the blocked verification status.
