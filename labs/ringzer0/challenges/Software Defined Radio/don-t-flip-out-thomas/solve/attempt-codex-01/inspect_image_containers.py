#!/usr/bin/env python3
import os
import re
import subprocess

BASE = os.path.dirname(__file__)
ASSETS = os.path.join(BASE, "public_assets")
OUT = os.path.join(BASE, "container_inspect")


def run(cmd):
    try:
        return subprocess.check_output(cmd, stderr=subprocess.STDOUT, timeout=20)
    except Exception as exc:
        return f"ERR {exc}\n".encode()


def printable(data):
    return re.findall(rb"[ -~]{5,}", data)


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in sorted(os.listdir(ASSETS)):
        path = os.path.join(ASSETS, name)
        if not os.path.isfile(path):
            continue
        data = open(path, "rb").read()
        print(f"=== {name} size={len(data)}")
        strings = printable(data)
        interesting = [s.decode("latin1", "replace") for s in strings if re.search(rb"FLAG|flag|sdr|challenge|Thomas|Manchester|RIFF|WEBP|EXIF|XMP|http", s, re.I)]
        for s in interesting[:40]:
            print("STRING", s[:300])
        file_out = run(["file", path]).decode("utf-8", "replace").strip()
        print("FILE", file_out)
        if name.lower().endswith(".webp"):
            print("WEBPINFO", run(["webpinfo", path]).decode("utf-8", "replace")[:1000].strip())
        if name.lower().endswith(".svg"):
            text = data.decode("utf-8", "replace")
            for m in re.finditer(r".{0,80}(?:FLAG|flag|sdr|challenge|Thomas|Manchester).{0,80}", text, re.I | re.S):
                print("SVGCTX", re.sub(r"\s+", " ", m.group(0))[:300])


if __name__ == "__main__":
    main()
