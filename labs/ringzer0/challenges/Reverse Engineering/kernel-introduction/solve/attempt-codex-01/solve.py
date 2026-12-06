#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
KO = ROOT / "solve" / "attempt-codex-01" / "unpacked" / "87d792e35d83d9ce023c44c8fd6f5806.ko"
ZIP = ROOT / "handout" / "866b7dce427d6bdc929dad0b886c12a2.zip"


def ensure_unpacked() -> None:
    if KO.exists():
        return
    KO.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["unzip", "-o", str(ZIP), "-d", str(KO.parent)], check=True, stdout=subprocess.DEVNULL)


def section_bytes(name: str) -> bytes:
    out = subprocess.check_output(["readelf", "-x", name, str(KO)], text=True)
    chunks: list[str] = []
    for line in out.splitlines():
        m = re.match(r"\s*0x[0-9a-fA-F]+\s+((?:[0-9a-fA-F]{8}\s+){1,4})", line)
        if m:
            chunks.extend(m.group(1).split())
    return bytes.fromhex("".join(chunks))


def c_string(data: bytes, offset: int) -> bytes:
    end = data.index(0, offset)
    return data[offset:end]


def c_toint(buf: bytes) -> int:
    sign = 1
    i = 0
    if buf[:1] == b"-":
        sign = -1
        i = 1
    elif buf[:1] == b"+":
        i = 1
    value = 0
    while i < len(buf) and 48 <= buf[i] <= 57:
        value = value * 10 + (buf[i] - 48)
        i += 1
    return sign * value


def decode_flag() -> str:
    ensure_unpacked()
    rodata = section_bytes(".rodata.str1.1")
    long_prefix = c_string(rodata, 0)
    encoded = c_string(rodata, 0xBE)
    key = f"0x{c_toint(long_prefix) & 0xffffffff:08x}".encode()
    decoded = bytes(b ^ key[i % len(key)] for i, b in enumerate(encoded))
    return decoded.decode("ascii")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonce", default="")
    args = parser.parse_args()
    flag = decode_flag()
    if args.nonce:
        print(f"NONCE={args.nonce}")
    print(flag)


if __name__ == "__main__":
    main()
