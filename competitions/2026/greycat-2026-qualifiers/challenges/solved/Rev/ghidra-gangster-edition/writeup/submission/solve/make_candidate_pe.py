#!/usr/bin/env python3
"""
Create a small PE64 with the recovered winning function name.

The static solver does not need this file, but it is useful for the intended
Windows/Ghidra path: load the produced PE, decompile the exported function
`angel_fulla_love`, and keep the function body at 0x400 bytes / 49 simple CFG
blocks.
"""

from __future__ import annotations

import struct
import sys
from pathlib import Path


def align(x: int, a: int) -> int:
    return (x + a - 1) & ~(a - 1)


def put(buf: bytearray, off: int, fmt: str, *values: int) -> None:
    struct.pack_into(fmt, buf, off, *values)


def build_pe() -> bytes:
    file_align = 0x200
    section_align = 0x1000
    image_base = 0x140000000

    headers_size = 0x200
    text_rva, text_raw, text_vsize = 0x1000, headers_size, 0x400
    text_raw_size = align(text_vsize, file_align)
    rdata_rva, rdata_raw, rdata_vsize = 0x2000, text_raw + text_raw_size, 0x200
    rdata_raw_size = align(rdata_vsize, file_align)
    size_of_image = align(rdata_rva + rdata_vsize, section_align)

    # 48 single-jump blocks plus one terminal block.  The terminal block owns
    # the remaining padding and ends at offset 0x3ff, giving a 0x400-byte body.
    code = bytearray(b"\xEB\x00" * 48)
    code += b"\x90" * (text_vsize - len(code) - 1)
    code += b"\xC3"

    rdata = bytearray(rdata_raw_size)
    export_rva = rdata_rva
    funcs_rva = rdata_rva + 0x28
    names_rva = rdata_rva + 0x2C
    ords_rva = rdata_rva + 0x30
    dll_name_rva = rdata_rva + 0x32
    dll_name = b"winning_input.dll\0"
    func_name_rva = dll_name_rva + len(dll_name)
    func_name = b"angel_fulla_love\0"

    rdata[0:40] = struct.pack(
        "<IIHHIIIIIII",
        0, 0, 0, 0,
        dll_name_rva,
        1,
        1,
        1,
        funcs_rva,
        names_rva,
        ords_rva,
    )
    put(rdata, funcs_rva - rdata_rva, "<I", text_rva)
    put(rdata, names_rva - rdata_rva, "<I", func_name_rva)
    put(rdata, ords_rva - rdata_rva, "<H", 0)
    rdata[dll_name_rva - rdata_rva:dll_name_rva - rdata_rva + len(dll_name)] = dll_name
    rdata[func_name_rva - rdata_rva:func_name_rva - rdata_rva + len(func_name)] = func_name

    headers = bytearray(headers_size)
    headers[0:2] = b"MZ"
    put(headers, 0x3C, "<I", 0x80)
    headers[0x80:0x84] = b"PE\0\0"

    coff = 0x84
    put(headers, coff, "<HHIIIHH", 0x8664, 2, 0, 0, 0, 0xF0, 0x0022)

    opt = coff + 20
    put(headers, opt + 0x00, "<HBB", 0x20B, 14, 0)
    put(headers, opt + 0x04, "<III", text_raw_size, rdata_raw_size, 0)
    put(headers, opt + 0x10, "<II", text_rva, text_rva)
    put(headers, opt + 0x18, "<Q", image_base)
    put(headers, opt + 0x20, "<II", section_align, file_align)
    put(headers, opt + 0x28, "<HHHHHH", 6, 0, 0, 0, 6, 0)
    put(headers, opt + 0x34, "<I", 0)
    put(headers, opt + 0x38, "<II", size_of_image, headers_size)
    put(headers, opt + 0x40, "<IHH", 0, 3, 0x8160)
    put(headers, opt + 0x48, "<QQQQII", 0x100000, 0x1000, 0x100000, 0x1000, 0, 16)
    put(headers, opt + 0x70, "<II", export_rva, 0x80)

    sec = opt + 0xF0
    headers[sec:sec + 8] = b".text\0\0\0"
    put(headers, sec + 8, "<IIIIIIHHI", text_vsize, text_rva, text_raw_size, text_raw, 0, 0, 0, 0, 0x60000020)
    sec += 40
    headers[sec:sec + 8] = b".rdata\0\0"
    put(headers, sec + 8, "<IIIIIIHHI", rdata_vsize, rdata_rva, rdata_raw_size, rdata_raw, 0, 0, 0, 0, 0x40000040)

    image = headers + code + rdata
    return bytes(image)


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("winning_input.exe")
    out.write_bytes(build_pe())
    print(f"wrote {out}")
    print("exported function: angel_fulla_love")
    print("intended size/basic-block facts: 0x400 bytes, 49 blocks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
