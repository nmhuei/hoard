#!/usr/bin/env python3
import os
import struct
import sys
import zipfile
from pathlib import Path


ZIP_NAME = "dbbaf2eedcd6b27bbc205fb3a2b97ecf.zip"


def find_zip() -> Path:
    here = Path(__file__).resolve()
    for base in [here.parent, *here.parents]:
        candidate = base / "handout" / ZIP_NAME
        if candidate.exists():
            return candidate
    raise SystemExit(f"could not locate handout/{ZIP_NAME}")


def mips_i_type_imm(word: bytes) -> int:
    return struct.unpack("<H", word[:2])[0]


def main() -> int:
    nonce = os.environ.get("VERIFY_NONCE")
    with zipfile.ZipFile(find_zip()) as zf:
        names = [name for name in zf.namelist() if not name.endswith("/")]
        if len(names) != 1:
            raise SystemExit(f"expected one file in zip, got {names!r}")
        blob = zf.read(names[0])

    start = blob.find(b"FLAG-")
    end = blob.find(b"%s", start)
    if start < 0 or end < 0:
        raise SystemExit("flag format string not found")
    flag_prefix = blob[start:end].decode()

    # main stores 1337, then adds the immediate loaded by lui/ori:
    #   addiu v0, zero, 1337
    #   lui   v0, 44
    #   ori   v0, v0, 7648
    seed_pat = bytes.fromhex("39 05 02 24")
    seed_off = blob.find(seed_pat)
    if seed_off < 0:
        raise SystemExit("seed addiu not found")
    seed = mips_i_type_imm(blob[seed_off : seed_off + 4])

    nearby = blob[seed_off : seed_off + 64]
    hi_pat = bytes.fromhex("2c 00 02 3c")
    hi_off = nearby.find(hi_pat)
    if hi_off < 0:
        raise SystemExit("lui constant not found")
    hi = mips_i_type_imm(nearby[hi_off : hi_off + 4])
    ori = nearby[hi_off + 4 : hi_off + 8]
    if len(ori) != 4 or ori[2:] != bytes.fromhex("42 34"):
        raise SystemExit(f"unexpected ori after lui: {ori.hex()}")
    lo = mips_i_type_imm(ori)

    password = seed + ((hi << 16) | lo)
    flag = f"{flag_prefix}{password}"

    if nonce:
        print(f"NONCE={nonce}")
    print(flag)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
