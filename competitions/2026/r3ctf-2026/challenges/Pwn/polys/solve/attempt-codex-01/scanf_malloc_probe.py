#!/usr/bin/env python3
from pathlib import Path

ATT = Path("/work/solve/attempt-codex-01")

def make_case(n):
    # Create a valid polynomial at 0, then call show. scanf("%u") receives n digits.
    data = []
    data += ["1", "0", "0", "1"]
    data += ["4", "9" * n]
    data += ["5"]
    path = ATT / f"scanf_digits_{n}.in"
    path.write_text("\n".join(data) + "\n")
    return path

for n in [32, 128, 512, 2048, 8192, 32768, 131072]:
    print(make_case(n))
