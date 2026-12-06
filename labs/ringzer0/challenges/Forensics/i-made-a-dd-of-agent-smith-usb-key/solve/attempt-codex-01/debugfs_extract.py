#!/usr/bin/env python3
import subprocess
import zipfile
from pathlib import Path

ROOT = Path("/work")
ATTEMPT = ROOT / "solve" / "attempt-codex-01"
ZIP = ROOT / "handout" / "c32769969ef586f7e7c49b20bc5753fb.zip"
IMG = ATTEMPT / "extract" / "86b265d37d1fc10b721a2accae04a60d"


def run(cmd, input_text=None):
    print(f"\n$ {' '.join(cmd)}")
    p = subprocess.run(cmd, input=input_text, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(p.stdout)
    if p.returncode:
        raise SystemExit(p.returncode)
    return p.stdout


def main():
    IMG.parent.mkdir(parents=True, exist_ok=True)
    if not IMG.exists():
        with zipfile.ZipFile(ZIP) as zf:
            zf.extractall(IMG.parent)
    run(["debugfs", "-R", "ls -l /", str(IMG)])
    run(["debugfs", "-R", "ls -l /to\\ keep", str(IMG)])
    run(["debugfs", "-R", "cat /secret.txt", str(IMG)])
    run(["debugfs", "-R", "cat /to\\ keep/01.txt", str(IMG)])


if __name__ == "__main__":
    main()
