#!/usr/bin/env python3
import numpy as np
from dump_all_models import extract_from_bytes
from pathlib import Path

for label, p in [
    ("0f33", Path("solver/validator.tflite")),
    ("e035", Path("solver/validator_e035f798.tflite")),
    ("d19f", Path("solver/d19f_0ad372/validator_d19f.tflite")),
]:
    infos = extract_from_bytes(p.read_bytes())
    tensors = {name: vals for idx, name, shape, buf, vals in infos if vals.size > 0}
    W1 = [v for k, v in tensors.items() if v.shape == (8, 16)][0]
    print(f"=== {label} ===")
    for r in range(8):
        nz = np.where(np.abs(W1[r]) > 1e-7)[0]
        c_hi, c_lo = (nz[0], nz[1]) if W1[r, nz[0]] > W1[r, nz[1]] else (nz[1], nz[0])
        wh = W1[r, c_hi]
        wl = W1[r, c_lo]
        ratio = wh / wl
        diff_256 = ratio - 256.0
        print(f"r{r}: ratio = {ratio:.10f}, ratio - 256 = {diff_256:.2e}, wh={wh:.8f}, wl={wl:.8f}")
