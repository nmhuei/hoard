#!/usr/bin/env sage
import sys
import numpy as np
from pathlib import Path

# Add script to sys.path
sys.path.append('script')
from dump_all_models import extract_from_bytes

def solve_model(label, path):
    print("="*60)
    print(f"Solving for {label}: {path}")
    infos = extract_from_bytes(Path(path).read_bytes())
    tensors = {name: vals for idx, name, shape, buf, vals in infos if vals.size > 0}
    W1 = [v for k, v in tensors.items() if v.shape == (8, 16)][0]
    b1 = [v for k, v in tensors.items() if v.shape == (8,)][0]

    u = []
    pairs = []
    for r in range(8):
        nz = np.where(np.abs(W1[r]) > 1e-7)[0]
        c_hi, c_lo = (nz[0], nz[1]) if W1[r, nz[0]] > W1[r, nz[1]] else (nz[1], nz[0])
        wh = float(W1[r, c_hi])
        wl = float(W1[r, c_lo])
        b = float(b1[r])
        # Note: wl = wh / 256
        u.append(b / wh)
        pairs.append((c_hi, c_lo))

    print("u = b / wh:")
    for i, val in enumerate(u):
        print(f"  r{i}: hi={pairs[i][0]} lo={pairs[i][1]} u={val:.8f}")

    # We want to find A such that A * (u[i] - u[0]) is close to an integer for all i=1..7
    # Or A * u[i] + B is an integer
    # Let's use LLL for simultaneous Diophantine approximation
    deltas = [u[i] - u[0] for i in range(1, 8)]
    
    # Scale factor
    scale = 2^40
    scaled_deltas = [round(d * scale) for d in deltas]
    
    # Lattice matrix: 
    # [ scale,      0, ..., 0, scaled_deltas[0] ]
    # [     0,  scale, ..., 0, scaled_deltas[1] ]
    # ...
    # [     0,      0, ..., scale, scaled_deltas[6] ]
    # [     0,      0, ...,     0,            1 ] # multiplied by A
    
    dim = 8
    M = Matrix(ZZ, dim, dim)
    for i in range(7):
        M[i, i] = scale
        M[7, i] = scaled_deltas[i]
    M[7, 7] = 1

    L = M.LLL()
    print("\nLLL rows (last coordinate is A, others are A*delta - integer):")
    for row in L.rows():
        A = abs(row[7])
        if A > 0 and A < 10^12:
            print(f"Candidate A = {A}")
            # Check errors:
            errs = [abs((A * u[i] - round(A * u[i]))) for i in range(8)]
            # Actually, A * (u[i] - u[0]) - round(A * (u[i] - u[0]))
            d_errs = [abs(A * deltas[i] - round(A * deltas[i])) for i in range(7)]
            print(f"  max delta err: {max(d_errs):.2e}")
            
solve_model("0f33", "solver/validator.tflite")
solve_model("e035", "solver/validator_e035f798.tflite")
solve_model("d19f", "solver/d19f_0ad372/validator_d19f.tflite")
