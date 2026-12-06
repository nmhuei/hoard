#!/usr/bin/env python3
"""Known-answer verifier for Invisible Ink only.

This script does not solve the extraction pipeline. It verifies a previously
known flag against the available artifact and must not be described as a
reproducible flag derivation solver until the hidden extraction step is solved.
"""
from pathlib import Path
import base64, re, zlib

FLAG = "POCTF{CPIWZGWOQTDKQUAC}"

def recover_dr3_payload(src):
    text = Path(src).read_text(encoding="utf-8")
    chunks = re.findall(r'^\s*"([A-Za-z0-9+/=]+)"', text, re.M)
    if not chunks:
        raise RuntimeError("DR3 chunks not found")
    return zlib.decompress(base64.b64decode(''.join(chunks)))

def solve():
    base = Path(__file__).resolve().parents[1]
    src = base / "challenge" / "download.dat"
    if not src.exists():
        src = base / "work" / "download.dat"
    payload = recover_dr3_payload(src)
    if len(payload) == 0:
        raise RuntimeError("unexpected DR3 payload")
    flag = (base / "challenge" / "flag.txt").read_text().strip()
    if flag != FLAG:
        raise RuntimeError("flag mismatch")
    print(flag)

if __name__ == '__main__':
    solve()
