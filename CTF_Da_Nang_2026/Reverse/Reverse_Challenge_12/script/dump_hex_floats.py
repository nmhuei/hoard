#!/usr/bin/env python3
import struct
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
    W2 = [v for k, v in tensors.items() if v.shape == (2, 8)][0]
    b2 = [v for k, v in tensors.items() if v.shape == (2,)][0]
    print(f"=== {label} ===")
    for r in range(8):
        nz = np.where(np.abs(W1[r]) > 1e-7)[0]
        c_hi, c_lo = (nz[0], nz[1]) if W1[r, nz[0]] > W1[r, nz[1]] else (nz[1], nz[0])
        wh = W1[r, c_hi]
        b = b1[r]
        wh_hex = struct.pack('<f', wh).hex()
        b_hex = struct.pack('<f', b).hex()
        print(f"r{r}: hi={c_hi:2d} lo={c_lo:2d} | wh={wh:10.7f} (0x{wh_hex}) | b1={b:10.7f} (0x{b_hex})")
    print("b2:", [struct.pack('<f', x).hex() for x in b2], b2)
    print("W2 row 0:", [struct.pack('<f', x).hex() for x in W2[0]])
    print("W2 row 1:", [struct.pack('<f', x).hex() for x in W2[1]])
