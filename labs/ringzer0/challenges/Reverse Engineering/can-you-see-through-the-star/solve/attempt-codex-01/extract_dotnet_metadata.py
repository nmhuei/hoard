#!/usr/bin/env python3
import struct
import sys
from pathlib import Path

import pefile


def u16(data, off):
    return struct.unpack_from("<H", data, off)[0]


def u32(data, off):
    return struct.unpack_from("<I", data, off)[0]


def read_compressed_uint(data, off):
    b0 = data[off]
    if b0 & 0x80 == 0:
        return b0, 1
    if b0 & 0xC0 == 0x80:
        return ((b0 & 0x3F) << 8) | data[off + 1], 2
    return ((b0 & 0x1F) << 24) | (data[off + 1] << 16) | (data[off + 2] << 8) | data[off + 3], 4


def decode_user_string(blob):
    if not blob:
        return ""
    # Final byte is the "special" flag in ECMA-335 user strings.
    body = blob[:-1] if len(blob) % 2 else blob
    try:
        return body.decode("utf-16le", errors="replace")
    except Exception:
        return repr(blob)


def align4(x):
    return (x + 3) & ~3


def main():
    exe = Path(sys.argv[1])
    data = exe.read_bytes()
    pe = pefile.PE(data=data, fast_load=False)
    dd = pe.OPTIONAL_HEADER.DATA_DIRECTORY[14]
    cli_off = pe.get_offset_from_rva(dd.VirtualAddress)
    md_rva = u32(data, cli_off + 8)
    md_off = pe.get_offset_from_rva(md_rva)
    if data[md_off:md_off + 4] != b"BSJB":
        raise SystemExit("missing CLR metadata signature")
    version_len = u32(data, md_off + 12)
    pos = align4(md_off + 16 + version_len)
    flags = u16(data, pos)
    streams = u16(data, pos + 2)
    pos += 4
    print(f"metadata_rva=0x{md_rva:x} metadata_off=0x{md_off:x} streams={streams} flags=0x{flags:x}")
    stream_map = {}
    for _ in range(streams):
        offs = u32(data, pos)
        size = u32(data, pos + 4)
        pos += 8
        name_start = pos
        while data[pos] != 0:
            pos += 1
        name = data[name_start:pos].decode("ascii", errors="replace")
        pos = align4(pos + 1)
        stream_map[name] = (md_off + offs, size)
        print(f"stream {name}: off=0x{md_off + offs:x} size=0x{size:x}")

    for name in ("#Strings", "#US", "#Blob", "#GUID"):
        if name not in stream_map:
            continue
        off, size = stream_map[name]
        blob = data[off:off + size]
        out = Path("solve/attempt-codex-01/dotnet") / (name.replace("#", "stream_") + ".txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", encoding="utf-8", errors="replace") as f:
            if name == "#US":
                i = 1
                while i < len(blob):
                    try:
                        ln, used = read_compressed_uint(blob, i)
                    except Exception:
                        break
                    i += used
                    raw = blob[i:i + ln]
                    i += ln
                    if ln:
                        s = decode_user_string(raw)
                        f.write(f"0x{i - ln - used:x}: {s!r}\n")
                        print(f"US 0x{i - ln - used:x}: {s!r}")
            elif name == "#Strings":
                i = 1
                while i < len(blob):
                    j = blob.find(b"\x00", i)
                    if j < 0:
                        break
                    if j > i:
                        s = blob[i:j].decode("utf-8", errors="replace")
                        f.write(f"0x{i:x}: {s}\n")
                    i = j + 1
            else:
                f.write(blob.hex())


if __name__ == "__main__":
    main()
