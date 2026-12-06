#!/usr/bin/env python3
import hashlib
import os
import subprocess
import zipfile
from pathlib import Path

ROOT = Path("/work")
HANDOUT = ROOT / "handout" / "c32769969ef586f7e7c49b20bc5753fb.zip"
OUT = ROOT / "solve" / "attempt-codex-01" / "extract"


def run(cmd, check=False):
    print(f"\n$ {' '.join(map(str, cmd))}")
    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(proc.stdout)
    if check and proc.returncode:
        raise SystemExit(proc.returncode)
    return proc.stdout


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    print(f"zip={HANDOUT}")
    print(f"zip size={HANDOUT.stat().st_size}")
    print(f"zip sha256={sha256(HANDOUT)}")
    with zipfile.ZipFile(HANDOUT) as z:
        print("\nZIP members:")
        for info in z.infolist():
            print(f"{info.filename}\tsize={info.file_size}\tcompressed={info.compress_size}")
        z.extractall(OUT)

    print("\nExtracted tree:")
    for path in sorted(OUT.rglob("*")):
        if path.is_file():
            print(f"{path.relative_to(ROOT)}\tsize={path.stat().st_size}\tsha256={sha256(path)}")

    for path in sorted(p for p in OUT.rglob("*") if p.is_file()):
        rel = path.relative_to(ROOT)
        run(["file", str(path)])
        run(["strings", "-a", "-n", "4", str(path)])
        run(["binwalk", str(path)])
        run(["fdisk", "-l", str(path)])
        run(["mmls", str(path)])
        run(["fls", "-rp", str(path)])


if __name__ == "__main__":
    main()
