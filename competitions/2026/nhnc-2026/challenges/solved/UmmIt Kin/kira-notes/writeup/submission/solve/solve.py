#!/usr/bin/env python3
"""
Kira-Notes (NHNC 2026, UmmIt Kin) -- carve + decrypt the AES ZIP embedded in of.img.

Usage:
    python3 solve.py [path/to/of.img]

If no path is given, looks for `of.img` next to this script.

`of.img` is a 500MB disk image; it is NOT bundled with this writeup (too large,
and re-downloadable). Fetch it from the Proton Drive share found via
places.sqlite browser history:
    https://drive.proton.me/urls/00MNVW0SHG#do4wWWpAQ0Lw
Download the file listed there named `of.img` (or similar disk-image entry)
and place it alongside this script (or pass its path as argv[1]).

Requires the `7z` (p7zip) CLI on PATH -- available in the project's
`ctftools` sandbox image (`sandbox/box <dir> python3 solve.py`).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PASSWORD = "0x0kira1337"


def main():
    img_path = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SCRIPT_DIR / "of.img"
    if not img_path.is_file():
        print(f"disk image not found: {img_path}", file=sys.stderr)
        print("fetch it from the Proton Drive share (see module docstring)", file=sys.stderr)
        return 2

    data = img_path.read_bytes()
    start = data.find(b"PK\x03\x04")
    while start != -1:
        name_pos = data.find(b"flag.txt", start, start + 256)
        eocd = data.find(b"PK\x05\x06", start)
        if name_pos != -1 and eocd != -1:
            size = eocd + 22 + int.from_bytes(data[eocd + 20:eocd + 22], "little") - start
            with tempfile.TemporaryDirectory() as td:
                zpath = Path(td) / "final.zip"
                zpath.write_bytes(data[start:start + size])
                proc = subprocess.run(
                    ["7z", "x", "-so", f"-p{PASSWORD}", str(zpath), "flag.txt"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                )
                output = proc.stdout.decode("utf-8", "replace").strip()
                if output.startswith("NHNC{") and output.endswith("}"):
                    print(output)
                    return 0
        start = data.find(b"PK\x03\x04", start + 1)
    print("flag not recovered", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
