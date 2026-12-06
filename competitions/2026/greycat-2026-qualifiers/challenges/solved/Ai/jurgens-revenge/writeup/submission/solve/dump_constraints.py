#!/usr/bin/env python3
"""Inspect the terminal verifier head to recover which state coordinates the
acceptance test actually depends on.

The classifier output layer (`classifier.output.weight`) is a single row over
`evidence_dim` features.  Almost all features have ~0 output weight; only a
handful carry a large positive weight, and those are the real constraints.  For
each such feature we find the single dominant input coordinate of
`classifier.features.weight` and translate it back to a position in the terminal
vector  `[100 readout bits | 100 binary bits | 2 memory values]`.

Run:  python dump_constraints.py /path/to/model.pt
"""
import sys
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parent
if len(sys.argv) > 1:
    mp = Path(sys.argv[1])
else:
    for cand in (ROOT.parent / "handout/model.pt",
                 ROOT.parents[3] / "challenges/solved/teammate/jurgens-revenge/handout/model.pt"):
        if cand.exists():
            mp = cand
            break
    else:
        raise FileNotFoundError("could not locate model.pt; pass it as argv[1]")

sd = torch.load(mp, map_location="cpu", weights_only=True)

out = sd["classifier.output.weight"].flatten().float()
W = sd["classifier.features.weight"].float()
b = sd["classifier.features.bias"].float()

print(f"evidence features: {W.shape[0]}, terminal width: {W.shape[1]}")
print("--- features with large positive output weight ---")
for i in torch.nonzero(out > 1.0).flatten().tolist():
    j = int(torch.argmax(W[i].abs()).item())
    c = float(W[i, j])
    bias = float(b[i])
    if j < 100:
        where = f"readout bit {j}"
    elif j < 200:
        where = f"binary bit {j - 100}"
    else:
        where = f"memory {j - 200}"
    print(f"feature {i:3d}: output_w={float(out[i]):.4f}, "
          f"terminal[{j}] = {where}, coeff={c:.6g}, bias={bias:.3f}")
