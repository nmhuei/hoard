#!/usr/bin/env python3
import numpy as np
from pathlib import Path
from dump_all_models import extract_from_bytes

models = [
    ("validator_0f33", Path("solver/validator.tflite")),
    ("validator_e035", Path("solver/validator_e035f798.tflite")),
    ("validator_d19f", Path("solver/d19f_0ad372/validator_d19f.tflite")),
]

for label, p in models:
    print("="*70)
    print(label)
    infos = extract_from_bytes(p.read_bytes())
    tensors = {name: vals for idx, name, shape, buf, vals in infos if vals.size > 0}
    b1 = [v for k, v in tensors.items() if v.shape == (8,)][0]
    W1 = [v for k, v in tensors.items() if v.shape == (8, 16)][0]
    b2 = [v for k, v in tensors.items() if v.shape == (2,)][0]
    W2 = [v for k, v in tensors.items() if v.shape == (2, 8)][0]

    for r in range(8):
        nz = np.where(np.abs(W1[r]) > 1e-7)[0]
        c_hi, c_lo = (nz[0], nz[1]) if W1[r, nz[0]] > W1[r, nz[1]] else (nz[1], nz[0])
        wh = W1[r, c_hi]
        wl = W1[r, c_lo]
        b = b1[r]
        ratio = wh / wl
        print(f"Row {r}: col_hi={c_hi:2d} (w={wh:10.6f}), col_lo={c_lo:2d} (w={wl:10.6f}), ratio={ratio:8.4f}, b={b:10.6f}")
        print(f"        b / wh = {b/wh:10.6f}, b / wl = {b/wl:10.6f}")
