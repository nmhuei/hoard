#!/usr/bin/env python3
import numpy as np
from dump_all_models import extract_from_bytes
from pathlib import Path

p = Path("solver/validator.tflite")
infos = extract_from_bytes(p.read_bytes())
tensors = {name: vals for idx, name, shape, buf, vals in infos if vals.size > 0}
b1 = [v for k, v in tensors.items() if v.shape == (8,)][0]
W1 = [v for k, v in tensors.items() if v.shape == (8, 16)][0]
b2 = [v for k, v in tensors.items() if v.shape == (2,)][0]
W2 = [v for k, v in tensors.items() if v.shape == (2, 8)][0]

def test_s(s):
    arr = np.array([ord(c) for c in s], dtype=np.float32).reshape(1, 16)
    # let's try raw
    h = np.maximum(arr @ W1.T + b1, 0)
    out = h @ W2.T + b2
    print(f"{s!r}: raw out={out} diff={out[0,1]-out[0,0]}")

test_s("Whatever It Says")
test_s("whatever it says")
test_s("WhateverItSaysIt")
test_s("whateveritsaysit")
test_s("Whatever It Says.")[:16]
