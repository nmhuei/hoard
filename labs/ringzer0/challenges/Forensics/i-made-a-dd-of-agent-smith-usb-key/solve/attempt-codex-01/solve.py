#!/usr/bin/env python3
import os
import re
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ZIP = ROOT / "handout" / "c32769969ef586f7e7c49b20bc5753fb.zip"
FLAG_RE = re.compile(rb"FLAG-[A-Za-z0-9]+")


def main() -> int:
    nonce = os.environ.get("VERIFY_NONCE") or (sys.argv[1] if len(sys.argv) > 1 else "")
    with zipfile.ZipFile(ZIP) as zf:
        members = [m for m in zf.namelist() if not m.endswith("/")]
        if len(members) != 1:
            raise SystemExit(f"expected one member, found {members!r}")
        data = zf.read(members[0])

    flags = sorted(set(m.group(0).decode("ascii") for m in FLAG_RE.finditer(data)))
    if not flags:
        raise SystemExit("no FLAG-* string found in extracted disk image")
    for flag in flags:
        print(flag)
    if nonce:
        print(f"NONCE:{nonce}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
