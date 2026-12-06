#!/usr/bin/env python3
from __future__ import annotations

import json
import struct
import zipfile
from pathlib import Path


ROOT = Path("/work/solve/attempt-codex-08") if Path("/work").exists() else Path(__file__).resolve().parent
CHAL_ROOT = Path("/work") if Path("/work").exists() else ROOT.parents[2]
DIST = CHAL_ROOT / "handout" / "dist.zip"
SO_IN_ZIP = "dist/app/ext/folio/prebuilt/folio.so"
JSON_OUT = ROOT / "62_static_transform_table.json"
TEXT_OUT = ROOT / "62_static_transform_table.out"


def read_so() -> bytes:
    local = ROOT / "work" / "53_folio.so"
    if local.exists():
        return local.read_bytes()
    with zipfile.ZipFile(DIST) as zf:
        return zf.read(SO_IN_ZIP)


def elf_sections(data: bytes) -> dict[str, tuple[int, int, int]]:
    if data[:4] != b"\x7fELF" or data[4] != 2:
        raise ValueError("not ELF64")
    endian = "<" if data[5] == 1 else ">"
    e_shoff = struct.unpack_from(endian + "Q", data, 0x28)[0]
    e_shentsize = struct.unpack_from(endian + "H", data, 0x3A)[0]
    e_shnum = struct.unpack_from(endian + "H", data, 0x3C)[0]
    e_shstrndx = struct.unpack_from(endian + "H", data, 0x3E)[0]
    shstr = e_shoff + e_shstrndx * e_shentsize
    shstr_off = struct.unpack_from(endian + "Q", data, shstr + 0x18)[0]
    shstr_size = struct.unpack_from(endian + "Q", data, shstr + 0x20)[0]
    names = data[shstr_off : shstr_off + shstr_size]

    out: dict[str, tuple[int, int, int]] = {}
    for i in range(e_shnum):
        off = e_shoff + i * e_shentsize
        name_off = struct.unpack_from(endian + "I", data, off)[0]
        end = names.find(b"\0", name_off)
        name = names[name_off:end].decode("ascii", "replace")
        addr = struct.unpack_from(endian + "Q", data, off + 0x10)[0]
        file_off = struct.unpack_from(endian + "Q", data, off + 0x18)[0]
        size = struct.unpack_from(endian + "Q", data, off + 0x20)[0]
        out[name] = (addr, file_off, size)
    return out


def vread(data: bytes, sections: dict[str, tuple[int, int, int]], vaddr: int, size: int) -> bytes:
    for _name, (addr, off, sec_size) in sections.items():
        if addr <= vaddr and vaddr + size <= addr + sec_size:
            return data[off + (vaddr - addr) : off + (vaddr - addr) + size]
    raise ValueError(f"vaddr 0x{vaddr:x} not in file-backed section")


def cstr(buf: bytes) -> str:
    end = buf.find(b"\0")
    if end >= 0:
        buf = buf[:end]
    return buf.decode("latin1", "replace")


def main() -> int:
    data = read_so()
    sections = elf_sections(data)
    # Recreate the global replacement table built by the 0x1280 init routine.
    repl = bytearray(b"\0" * 0x30)
    repl[0:5] = bytes(b ^ 0x5A for b in vread(data, sections, 0x2089, 5))
    repl[8:12] = vread(data, sections, 0x2090, 4)
    repl[16:20] = vread(data, sections, 0x2094, 4)
    repl[24:30] = bytes(b ^ 0x5A for b in vread(data, sections, 0x2083, 6))
    repl[32:38] = bytes(b ^ 0x5A for b in vread(data, sections, 0x207D, 6))
    replacements = {i: cstr(bytes(repl[i * 8 : i * 8 + 8])) for i in range(5)}
    lengths = list(vread(data, sections, 0x2078, 5))

    entries = []
    raw = vread(data, sections, 0x2060, 0x40)
    for idx in range(0, len(raw), 4):
        a, b, c, repl_idx = raw[idx : idx + 4]
        if a == 0xEF:
            entries.append({"entry": idx // 4, "kind": "literal_fallback", "raw": raw[idx : idx + 4].hex()})
            break
        if a == 0x71:
            ch = b ^ c ^ 0x37
            entries.append(
                {
                    "entry": idx // 4,
                    "kind": "replace",
                    "char": chr(ch) if 32 <= ch <= 126 else f"\\x{ch:02x}",
                    "byte": ch,
                    "replacement_index": repl_idx,
                    "replacement": replacements.get(repl_idx, ""),
                    "length": lengths[repl_idx] if repl_idx < len(lengths) else None,
                    "raw": raw[idx : idx + 4].hex(),
                }
            )
        else:
            entries.append({"entry": idx // 4, "kind": "unknown", "raw": raw[idx : idx + 4].hex()})

    max_entry = max((e for e in entries if e.get("kind") == "replace"), key=lambda e: e.get("length") or 0)
    summary = {
        "sections_used": {k: sections[k] for k in [".rodata", ".text"] if k in sections},
        "length_table": lengths,
        "replacements": replacements,
        "entries": entries,
        "max_replace_entry": max_entry,
    }
    JSON_OUT.write_text(json.dumps(summary, indent=2, sort_keys=True))
    lines = [
        "# static transform table",
        "replacements=" + json.dumps(replacements, sort_keys=True),
        "length_table=" + json.dumps(lengths),
        "entries="
        + json.dumps(
            [
                {k: e[k] for k in ["char", "byte", "replacement", "length"] if k in e}
                for e in entries
                if e.get("kind") == "replace"
            ],
            sort_keys=True,
        ),
        "max_replace_entry=" + json.dumps(max_entry, sort_keys=True),
    ]
    TEXT_OUT.write_text("\n".join(lines) + "\n")
    print(TEXT_OUT.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
