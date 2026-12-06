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
    b1 = [v for k, v in tensors.items() if v.shape == (8,)][0]
    print(f"=== {label} ===")
    v = []
    for r in range(8):
        nz = np.where(np.abs(W1[r]) > 1e-7)[0]
        c_hi, c_lo = (nz[0], nz[1]) if W1[r, nz[0]] > W1[r, nz[1]] else (nz[1], nz[0])
        wh = W1[r, c_hi]
        wl = W1[r, c_lo]
        b = b1[r]
        v.append(b / wl) # which is 256 * b / wh
    v = np.array(v)
    print("v = b / wl:")
    for i, val in enumerate(v):
        print(f"  v[{i}] = {val:12.8f}")
    
    print("\nDifferences v[i] - v[0]:")
    for i in range(1, 8):
        print(f"  v[{i}] - v[0] = {v[i] - v[0]:12.8f}")
