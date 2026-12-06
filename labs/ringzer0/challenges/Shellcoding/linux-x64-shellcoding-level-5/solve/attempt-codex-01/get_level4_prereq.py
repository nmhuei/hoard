#!/usr/bin/env python3
import sys

sys.path.insert(0, "/work/../work")
sys.path.insert(0, "/work")

import importlib.util

spec = importlib.util.spec_from_file_location(
    "l4",
    "/work/linux-x64-shellcoding-level-4/solve/attempt-codex-01/solve_chain_to_level4.py",
)
l4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(l4)

level3 = "FLAG-GSqrWoJEFRCbfNKUMNiTs3sYiM"
payload, stage2 = l4.payload_level4()
out = l4.run_shellcode("level4", level3, payload, stage2)
print(out.decode("latin-1", errors="replace"))
flag = l4.extract_flag("level4", out)
print(f"LEVEL4_FLAG={flag}")
