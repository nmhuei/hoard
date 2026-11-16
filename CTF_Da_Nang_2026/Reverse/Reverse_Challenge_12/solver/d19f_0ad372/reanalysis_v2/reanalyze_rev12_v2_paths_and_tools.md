# Rev12 LatticeAuth re-analysis v2: wrong paths, alternate paths, added tools

## 0. Crux
The model parse is no longer the main uncertainty. Independent checks now agree on the graph:

`float32[1,16] -> Gemm/FullyConnected -> ReLU -> Gemm/FullyConnected -> float32[1,2]`.

So the solve should focus on one of these:

1. **Server wrapper/preprocessing mismatch**: `/api/verify` may transform the submitted password before feeding the model.
2. **Accept condition mismatch**: class order, threshold, or postprocessing may not be simple `argmax(output)`.
3. **Decoy/incomplete model**: `validator.tflite` may be intentionally insufficient or only part of the verifier.
4. **Hidden source/config route**: the real verifier logic may be recoverable from app/source/static/config rather than weights alone.

## 1. Verified facts
- Challenge text: `LatticeAuth Downloaded The Whole Auth Model And It Turns Out The Password Is Whatever It Says It Is.`
- Current model: `validator_d19f.tflite`, SHA256 `0ad372171fcc693dffd0edfbcb4e8f9fb4d8fdda80545bcf71995d86bf768aec`.
- Tensor suffix: `3ba30d527d`.
- Input tensor is `float32 [1,16]`.
- Graph has only two FC/Gemm layers and one ReLU.
- W1 is sparse: each hidden neuron combines two password byte positions with a near-exact `256:1` ratio.
- `/robots.txt` exposes `/validator.tflite` and `/api/`.
- `/api/verify` accepts 16 printable chars and also list-of-16 printable ints, but rejects wrong length/nonprintables/floats.
- Common source leak paths were checked: `/app.py`, `/main.py`, `/server.py`, `/source`, `/src`, `/.env`, `/.git/HEAD`, `/openapi.json`, `/docs`, `/static/app.js`; no useful leak.

## 2. Mistakes / assumptions to stop relying on

### A. `password = tensor suffix/hash`
Tested false for `FLAG{3ba30d527d}`, `flag{3ba30d527d}`, padded suffix/hash substrings, tensor-name substrings.

### B. `accept = argmax(output)` with raw ASCII
Contradicted by exact runtime and server false probes. Raw printable bytes produce huge hidden values; simple class-order interpretations do not match observed false results.

### C. `accept = output[1] > output[0]` under common normalizations
Over-tested and contradicted. Modes like `/255`, printable `[0,1]`, centered `[-1,1]`, `ord-95`, negated variants all accept at least one known server-false probe under simple conditions.

### D. Manual TFLite parser bug
Ruled out by three independent views:
- manual parser,
- exact TFLite runtime,
- tflite schema helper / ONNX conversion.

### E. Bulk candidate testing
Bad route. It caused blocks/503 and does not reduce the main uncertainty. Do offline filtering, then verify only final 1-3 candidates.

## 3. New external tools added
Installed into workspace venv:

```bash
/home/light/Downloads/bqa-workspaces/cw-20260919-rev12-afcb24c8-f3fae673/.venv_ext
```

Packages:
- `ortools`: CP-SAT/MIP modeling if scipy/z3 becomes awkward.
- `onnx`: graph inspection after conversion.
- `tflite2onnx`: independent graph conversion check.
- `netron`: visual model viewer/server.

Generated external artifacts:

```text
external_tools/validator_d19f.onnx
external_tools/onnx_graph_summary.txt
external_tools/pip_list_venv_ext.txt
external_tools/external_tool_inventory.txt
```

ONNX confirms the graph is only:

```text
Gemm -> Relu -> Gemm
```

No hidden custom op, no quantization, no metadata trick seen in the graph.

## 4. Hypothesis filter result
Created:

```text
reanalysis_v2/hypothesis_filter.py
reanalysis_v2/hypothesis_filter_output.txt
```

The filter checks known server-false probes against preprocessing/condition hypotheses. Important takeaway:

- Most `argmax`/threshold hypotheses accept at least one known false probe.
- Therefore a valid solve likely needs **more precise wrapper recovery**, not more random candidate search.

Examples from the filter:

```text
center255 + argmax1 accepts all 9 known-false probes -> impossible
raw + argmax0 accepts all 9 known-false probes -> impossible
div255 + argmax1 accepts A16/space16/zero16/candidate2/suffix variants -> impossible
printable01 + argmax1 accepts A16/space16/zero16/candidate2 -> impossible
```

## 5. Different solve routes still plausible

### Route 1: Wrapper/preprocessing recovery
Most likely. The web page says the password is fed to the same TFLite model, but it does not say how bytes are transformed. Need recover whether wrapper does one of:

- reverse order before inference,
- sort/pair permutation,
- encode as signed int8/uint8 differently,
- normalize per-character using per-instance constants,
- hash/seed expansion into 16 floats,
- compare model output to a hidden target vector instead of class argmax,
- use only selected hidden activations rather than final class output.

Next offline step: build a small enumerator over permutation/reversal + preprocess family and eliminate using known false probes before testing live.

### Route 2: Source/config leak, but targeted only
Generic paths failed. Next route search should be based on Flask/Werkzeug conventions and deployment quirks, not random brute force:

- `/static/<known file from HTML>` only if HTML references it.
- `/validator.tflite?download=1`, `/validator.tflite/`, unusual caching variants.
- Werkzeug debug/static paths only if headers/body show debug mode.
- CTFd/container-level metadata is unlikely to expose app source directly.

### Route 3: Recover generator from multiple instances
Models are per-instance. Compare old `0f33`, `e035`, `0ad372` weights to infer generator. The `256:1` packed-pair structure is stable, but row pair positions and biases change. This suggests password may be encoded indirectly through chosen pair constraints/thresholds rather than directly in model strings.

Next offline step: normalize rows across instances and search for deterministic relationship between:

- tensor suffix / hash,
- row pair permutation,
- W1 scales,
- b1 thresholds,
- W2/b2 margin.

### Route 4: Constraint solve with unknown postcondition
Use OR-Tools/Z3 not to find argmax candidates, but to enumerate strings that force chosen hidden activation patterns. Then compare patterns against server false probes. The password likely corresponds to a rare activation pattern, not just high accept logit.

### Route 5: Side-channel probe, low volume only
Only if fresh instance is stable. Send a few carefully chosen probes and compare:

- status code,
- response length,
- time,
- headers,
- JSON shape.

Do not brute force. Probe by hypothesis, not by candidate list.

## 6. Recommended next concrete step
Do not continue with candidate spam. Build `wrapper_hypothesis_search.py` that enumerates:

1. char order: normal, reverse, W1-pair order, inverse-pair order;
2. preprocessing: raw, `/255`, `/127.5-1`, `(x-32)/94`, `95-x`, pair-packed variants;
3. accept condition: hidden pattern constraints, final logits thresholds, exact target region;
4. reject any hypothesis that accepts known server-false probes;
5. only then generate 1-3 final candidates for live test.

The current best classification of the unknown: **server wrapper/preprocessing/postcondition mismatch**, not TFLite parsing and not missing visual tooling.
