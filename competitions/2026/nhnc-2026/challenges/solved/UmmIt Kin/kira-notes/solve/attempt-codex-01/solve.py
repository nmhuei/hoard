#!/usr/bin/env python3
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
IMG = ATTEMPT / "proton_files" / "of.img"
PASSWORD = "0x0kira1337"

def main():
    data = IMG.read_bytes()
    start = data.find(b"PK\x03\x04")
    while start != -1:
        name_pos = data.find(b"flag.txt", start, start + 256)
        eocd = data.find(b"PK\x05\x06", start)
        if name_pos != -1 and eocd != -1:
            size = eocd + 22 + int.from_bytes(data[eocd + 20:eocd + 22], "little") - start
            with tempfile.TemporaryDirectory(dir=ATTEMPT) as td:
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
