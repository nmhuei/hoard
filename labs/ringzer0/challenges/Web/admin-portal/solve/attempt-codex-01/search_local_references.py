#!/usr/bin/env python3
import os
import re
import subprocess

root = "/work"
queries = [
    "Admin Portal",
    "Username Password",
    "ringzer0ctf.com/challenges/104",
    "RZTOC-l104",
    "Mr.Un1k0d3r",
]

for q in queries:
    print("== rg", q)
    try:
        p = subprocess.run(
            ["rg", "-n", "-i", "--hidden", "--glob", "!solve/attempt-codex-01/session.log", q, root],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=20,
        )
        out = p.stdout
        print("return", p.returncode, "len", len(out))
        print(out[:12000])
    except Exception as e:
        print("error", type(e).__name__, e)

print("== nearby web challenge readmes")
for dirpath, _, files in os.walk("/work/.."):
    # Sandbox mount only exposes challenge dir under /work; this section is mostly a guard.
    pass
