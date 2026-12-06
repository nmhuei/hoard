#!/usr/bin/env python3
from pathlib import Path
import subprocess

HERE = Path("/work/solve/attempt-codex-01")
script = r'''
from pwn import context, process
context.log_level = "error"
p = process("/work/solve/attempt-codex-01/extracted/polys")
print(repr(p.libs()))
p.close()
'''
proc = subprocess.run(["python3", "-c", script], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=5)
(HERE / "leak_maps.stdout").write_bytes(proc.stdout)
(HERE / "leak_maps.stderr").write_bytes(proc.stderr)
print(proc.stdout.decode("latin-1", errors="replace"))
print(proc.stderr.decode("latin-1", errors="replace"))
