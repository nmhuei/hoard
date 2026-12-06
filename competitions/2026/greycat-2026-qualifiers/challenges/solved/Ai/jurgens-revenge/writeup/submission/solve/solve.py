#!/usr/bin/env python3
"""Recover the Jurgen's Revenge payload one character at a time.

The terminal verifier ultimately requires five binary state bits (76, 77, 78,
80, 82) to be positive.  In this architecture those five bits behave like
*prefix latches*: starting from a valid prefix, exactly one next character keeps
all five bits positive after the next `_advance()`.  So we greedily extend the
prefix step by step instead of brute-forcing 37**55.

Run:  OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python solve.py
"""
import json
import sys
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parent


def _find_handout() -> Path:
    """Locate the handout dir whether this script lives in the challenge folder
    (``../handout``) or the writeup folder (``writeup/<slug>/solve``)."""
    candidates = [
        ROOT.parent / "handout",  # challenge-folder layout: <chal>/solve -> <chal>/handout
        ROOT.parents[2] / "challenges/solved/teammate/jurgens-revenge/handout",  # writeup-folder layout
    ]
    for c in candidates:
        if (c / "model.pt").exists():
            return c
    raise FileNotFoundError("could not locate jurgens-revenge handout (model.pt)")


HANDOUT = _find_handout()

# Import the challenge's own model.py from the handout directory.
sys.path.insert(0, str(HANDOUT))
from model import RevengeModel  # noqa: E402

model = RevengeModel.from_paths(HANDOUT / "model.pt", HANDOUT / "alphabet.json")
info = json.loads((HANDOUT / "alphabet.json").read_text())
alphabet = info["alphabet"]

# Recovered from the terminal classifier (see dump_constraints.py).
GUARD_BITS = [76, 77, 78, 80, 82]

cell = model.state.initial.detach().clone().to(torch.float64)
payload = []

for step in range(model.n):
    survivors = []
    for ch in alphabet:
        idx = model._char_to_index[ch]
        nxt = model._advance(step, cell, idx)
        packed = model._unpack(step + 1, nxt)
        if all(packed[b].item() > 0 for b in GUARD_BITS):
            survivors.append((ch, nxt))
    if len(survivors) != 1:
        raise RuntimeError(f"step {step}: expected 1 candidate, got {[s[0] for s in survivors]}")
    ch, cell = survivors[0]
    payload.append(ch)

payload = "".join(payload)
flag = f"grey{{{payload}}}"
print(flag)
print("self-check:", model.run_payload(payload))
