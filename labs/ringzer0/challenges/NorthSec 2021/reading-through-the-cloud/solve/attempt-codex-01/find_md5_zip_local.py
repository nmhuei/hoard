#!/usr/bin/env python3
"""Search likely local trees for any file whose MD5 matches the missing handout ZIP."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path


TARGET = "c37ae76a4680ae603133e403db58f082"
ROOTS = [
    Path("/Users/jeromequeck/Downloads"),
    Path("/Users/jeromequeck/CTF"),
    Path("/Users/jeromequeck/Desktop"),
]
MAX_SIZE = 300 * 1024 * 1024
EXTS = {".zip", ".bin", ".dat", ".png", ".jpg", ".jpeg", ".pdf", ""}
SKIP_PARTS = {".git", ".venv", "node_modules", "__pycache__", ".mypy_cache", ".pytest_cache"}


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


checked = 0
errors = 0
matches: list[Path] = []

for root in ROOTS:
    if not root.exists():
        continue
    print(f"ROOT {root}")
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_PARTS]
        for name in filenames:
            path = Path(dirpath) / name
            if path.suffix.lower() not in EXTS and TARGET not in name:
                continue
            try:
                st = path.stat()
                if st.st_size <= 0 or st.st_size > MAX_SIZE:
                    continue
                checked += 1
                digest = md5_file(path)
            except Exception as exc:  # noqa: BLE001
                errors += 1
                print(f"ERROR {path}: {exc}")
                continue
            if digest == TARGET:
                matches.append(path)
                print(f"MATCH {path}")

print(f"CHECKED {checked}")
print(f"ERRORS {errors}")
print("MATCHES")
for match in matches:
    print(match)
