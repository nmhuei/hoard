#!/usr/bin/env python3
from pathlib import Path
import hashlib
import zipfile

ROOT = Path("/work")
HANDOUT = ROOT / "handout" / "6a613824f82f8be411884a09e4689e84.zip"
OUT = ROOT / "solve" / "attempt-codex-01" / "extract"
OUT.mkdir(parents=True, exist_ok=True)

print(f"zip={HANDOUT}")
data = HANDOUT.read_bytes()
print(f"size={len(data)} md5={hashlib.md5(data).hexdigest()} sha256={hashlib.sha256(data).hexdigest()}")

with zipfile.ZipFile(HANDOUT) as zf:
    print("members:")
    for info in zf.infolist():
        print(f"  {info.filename!r} size={info.file_size} csize={info.compress_size} date={info.date_time}")
    zf.extractall(OUT)
print(f"extracted_to={OUT}")
for path in sorted(OUT.rglob("*")):
    if path.is_file():
        raw = path.read_bytes()[:32]
        print(f"file={path.relative_to(OUT)} size={path.stat().st_size} head={raw.hex()}")
