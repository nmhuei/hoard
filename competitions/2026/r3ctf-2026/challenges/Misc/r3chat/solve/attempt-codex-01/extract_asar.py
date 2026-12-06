#!/usr/bin/env python3
import json
import os
import struct
import sys


def walk(files, prefix=""):
    for name, meta in files.items():
        path = f"{prefix}/{name}" if prefix else name
        if "files" in meta:
            yield from walk(meta["files"], path)
        else:
            yield path, meta


def main():
    if len(sys.argv) != 3:
        raise SystemExit(f"usage: {sys.argv[0]} app.asar outdir")
    src, outdir = sys.argv[1], sys.argv[2]
    with open(src, "rb") as f:
        _, header_size, _, header_json_size = struct.unpack("<IIII", f.read(16))
        header_raw = f.read(header_json_size)
        header = json.loads(header_raw)
        data_base = 8 + header_size
        for rel, meta in walk(header["files"]):
            size = int(meta.get("size", 0))
            offset = int(meta.get("offset", 0))
            dst = os.path.join(outdir, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            f.seek(data_base + offset)
            with open(dst, "wb") as g:
                g.write(f.read(size))
            print(f"{rel}\t{size}")


if __name__ == "__main__":
    main()
