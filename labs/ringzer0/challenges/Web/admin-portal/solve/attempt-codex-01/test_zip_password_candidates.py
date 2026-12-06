#!/usr/bin/env python3
import os
import re
import subprocess
import sys

ROOT = "/work"
ZIP = "/work/competitions/ringzer0/challenges/Web/admin-portal/solve/attempt-codex-01/garigouster_l104/RZTOC-l104.zip"
TOKEN_RE = re.compile(r"FLAG-[A-Za-z0-9_-]+")

skip_parts = {".git", ".venv", "node_modules", "__pycache__", ".sweep"}
tokens = []
seen = set()

scan_root = os.path.join(ROOT, "competitions", "ringzer0")
print(f"SCAN_ROOT={scan_root} exists={os.path.exists(scan_root)}")

for seed in ("SUBMIT-QUEUE.md", "STATUS.md"):
    path = os.path.join(scan_root, seed)
    if os.path.exists(path):
        data = open(path, "rb").read().decode("utf-8", "ignore")
        for m in TOKEN_RE.finditer(data):
            token = m.group(0).strip("`'\".,;:)")
            if token not in seen:
                seen.add(token)
                tokens.append(token)

for dirpath, dirnames, filenames in os.walk(scan_root):
    dirnames[:] = [d for d in dirnames if d not in skip_parts]
    for fn in filenames:
        path = os.path.join(dirpath, fn)
        if os.path.getsize(path) > 2_000_000:
            continue
        try:
            data = open(path, "rb").read().decode("utf-8", "ignore")
        except Exception:
            continue
        for m in TOKEN_RE.finditer(data):
            token = m.group(0).strip("`'\".,;:)")
            if token not in seen:
                seen.add(token)
                tokens.append(token)

print(f"CANDIDATES={len(tokens)}")
if not os.path.exists(ZIP):
    print(f"missing zip: {ZIP}")
    sys.exit(2)

for idx, pw in enumerate(tokens, 1):
    # 7z supports AES-encrypted zip entries; -p takes the password without exposing it in output.
    proc = subprocess.run(
        ["7z", "t", f"-p{pw}", ZIP],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=15,
    )
    ok = proc.returncode == 0 and "Everything is Ok" in proc.stdout
    if ok:
        print(f"FOUND_PASSWORD={pw}")
        print(proc.stdout)
        sys.exit(0)
    if idx <= 5 or idx % 25 == 0:
        print(f"tried={idx} last={pw[:12]}... rc={proc.returncode}")

print("NO_MATCH")
sys.exit(1)
