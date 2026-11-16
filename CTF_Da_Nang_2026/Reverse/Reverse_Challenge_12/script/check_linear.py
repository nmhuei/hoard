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

    # If ReLU is active (h = W1 x + b1 > 0):
    # y = (W1 x + b1) W2.T + b2
    # y = x W1.T W2.T + b1 W2.T + b2
    # Let's look at y[1] - y[0]:
    # diff_W = (W2[1] - W2[0]) @ W1  (shape (16,))
    # diff_b = (W2[1] - W2[0]) @ b1 + (b2[1] - b2[0])

    diff_W2 = W2[1] - W2[0] # shape (8,)
    print("W2[1] - W2[0]:", diff_W2)
    diff_W = diff_W2 @ W1
    diff_b = float(diff_W2 @ b1 + (b2[1] - b2[0]))
    print("diff_W (coefficients for x_0 .. x_15):")
    for j in range(16):
        print(f"  x[{j:2d}]: {diff_W[j]:12.6f}")
    print(f"diff_b: {diff_b:12.6f}")
