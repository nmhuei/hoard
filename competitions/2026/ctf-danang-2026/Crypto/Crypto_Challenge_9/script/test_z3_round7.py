#!/usr/bin/env python3
"""Z3 SMT solver for AES Round 7 Differential Fault Analysis.
Tests on simulated data first to verify timing and soundness.
"""

import os, time
import z3
from test_fault_harness import key_expansion, aes_encrypt, SBOX

print("[*] Testing Z3 model on simulated Round 7 fault...")

# Build S-box LUT as Z3 function
sbox_z3 = z3.Array('sbox', z3.BitVecSort(8), z3.BitVecSort(8))
inv_sbox_z3 = z3.Array('inv_sbox', z3.BitVecSort(8), z3.BitVecSort(8))

solver = z3.Solver()
for x in range(256):
    solver.add(z3.Select(sbox_z3, z3.BitVecVal(x, 8)) == z3.BitVecVal(SBOX[x], 8))
    inv_s = SBOX.index(x)
    solver.add(z3.Select(inv_sbox_z3, z3.BitVecVal(x, 8)) == z3.BitVecVal(inv_s, 8))

print("[+] S-box arrays configured.")
