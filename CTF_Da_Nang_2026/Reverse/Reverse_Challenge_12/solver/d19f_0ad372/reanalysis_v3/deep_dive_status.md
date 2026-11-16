# Rev12 deep-dive status

## What was newly ruled out
- Simple wrapper variants are not enough. Exhaustive/near-exhaustive pair-wise analysis over printable ASCII showed no survivor for affine preprocessors of the form `(ord-K)/S` or `(K-ord)/S` across tested K/S grids when constrained by known server-false probes.
- Candidate generation based on zero-hidden / max-diff gives strings such as `pztyzx1iveuzwrul` and `PPPPPPPPPPPPPPPP`; the first few checked candidates were false, and further live probing was stopped to avoid rate/safety issues.
- ONNX conversion and schema dump agree: graph is only `Gemm -> Relu -> Gemm`; no extra operator/preprocess is inside the FlatBuffer graph.
- TFLite metadata/buffers contain only runtime metadata and weights; no clear ASCII flag/password string appears in metadata.

## Interesting but unproven lead
- Nonzero-float transform `round(abs(float)*100) % 256` on d19f starts with printable bytes:
  `dyHAR>T8#4~_:,E]...`
- This may be coincidence, but it is one of the few 16-byte password-like strings extracted directly from weights. Saved in `stego_candidates.txt`.

## Current best hypothesis
The password is encoded by a generator convention in the numeric weights, not by the classifier decision boundary under common preprocessing. Need reverse the generator mapping from weights to secret bytes, likely using b1/W1 ratios and/or scaled float values.

## Files generated in this pass
- `wrapper_hypothesis_search.py`, `wrapper_hypothesis_search_output.txt`
- `beam_wrapper_candidate_gen.py`, `beam_candidates_top300.txt`
- `exact_pair_extrema.py`, `exact_pair_extrema.csv`, `exact_pair_extrema_top.txt`
- `affine_wrapper_grid_fast.py`, `affine_wrapper_survivors_fast.csv`
- `dump_tflite_buffers.py`, `tflite_buffers_dump.txt`
- `float_stego_decode.py`, `float_stego_decode_output.txt`
- `printable_mod_float_decodes.txt`
- `stego_candidates.txt`
