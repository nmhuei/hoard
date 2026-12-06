#!/usr/bin/env python3
import struct
from pathlib import Path


SRC = Path("solve/attempt-codex-03/courier_payload_diag.elf")
DST = Path("solve/attempt-codex-03/courier_payload_stage_diag.elf")

# Redirect each `jne 0x40319c` in the stage-header block to a different
# already-labelled failure block from courier_payload_diag.elf.
PATCHES = {
    0x402FB5: 0x4030DC,  # qword 0x107 mismatch -> symbols unavailable
    0x402FD8: 0x40313C,  # dword 0x10f mismatch -> filter unavailable
    0x402FFB: 0x403281,  # word 0x113 mismatch -> JSON segment
    0x403056: 0x40344B,  # 17-byte vector mismatch -> approval string
}


def off(va):
    return va - 0x400000


def main():
    data = bytearray(SRC.read_bytes())
    for site, target in PATCHES.items():
        pos = off(site)
        if data[pos:pos + 2] != b"\x0f\x85":
            raise SystemExit(f"unexpected branch at {site:#x}: {data[pos:pos+6].hex()}")
        rel = target - (site + 6)
        struct.pack_into("<i", data, pos + 2, rel)
        print(f"{site:#x} -> {target:#x} rel={rel}")
    DST.write_bytes(data)
    DST.chmod(0o755)
    print(DST)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
