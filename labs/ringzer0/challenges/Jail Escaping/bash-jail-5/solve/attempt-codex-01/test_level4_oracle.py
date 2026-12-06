#!/usr/bin/env python3
import solve_level4_timing_oracle as o

for pat in ["FLAG-[A-Z0-9]", "ZZZ-[A-Z0-9]"]:
    ok, text, payload = o.query(pat, ignore_case=True, timeout=1.2)
    print(payload, ok, repr(text[-200:]))
