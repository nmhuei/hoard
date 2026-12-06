#!/usr/bin/env python3
import hashlib
import os
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
ZIP_PATH = ROOT / "handout" / "329d7767b42f3d8e9f498e98fbabc83c.zip"


def sh(args):
    return subprocess.run(args, text=True, capture_output=True, timeout=20)


def main():
    data = ZIP_PATH.read_bytes()
    print(f"zip={ZIP_PATH}")
    print(f"size={len(data)}")
    print(f"md5={hashlib.md5(data).hexdigest()}")
    print(f"sha256={hashlib.sha256(data).hexdigest()}")
    print(f"file={sh(['file', str(ZIP_PATH)]).stdout.strip()}")
    z = zipfile.ZipFile(ZIP_PATH)
    for info in z.infolist():
        encrypted = bool(info.flag_bits & 0x1)
        print(
            "entry="
            f"{info.filename!r} size={info.file_size} csize={info.compress_size} "
            f"crc={info.CRC:08x} flags=0x{info.flag_bits:x} encrypted={encrypted}"
        )
    for tool in ("zipinfo", "zip2john", "7z", "unzip"):
        path = sh(["sh", "-lc", f"command -v {tool} || true"]).stdout.strip()
        print(f"tool {tool}: {path or 'missing'}")
    if sh(["sh", "-lc", "command -v zipinfo >/dev/null"]).returncode == 0:
        print("== zipinfo ==")
        print(sh(["zipinfo", "-v", str(ZIP_PATH)]).stdout[:4000])
    if sh(["sh", "-lc", "command -v zip2john >/dev/null"]).returncode == 0:
        print("== zip2john ==")
        out = sh(["zip2john", str(ZIP_PATH)])
        print(out.stdout)
        print(out.stderr)
        (ATTEMPT / "zip_hash.txt").write_text(out.stdout)


if __name__ == "__main__":
    main()
