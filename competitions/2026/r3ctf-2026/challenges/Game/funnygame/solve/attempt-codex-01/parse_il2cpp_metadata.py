#!/usr/bin/env python3
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parent
META = ROOT / "extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat"
OUT = ROOT / "logs/assembly_csharp_methods.txt"

def u32(data, off):
    return struct.unpack_from("<I", data, off)[0]

def i32(data, off):
    return struct.unpack_from("<i", data, off)[0]

def cstr(data, off):
    end = data.find(b"\0", off)
    if end < 0:
        end = min(len(data), off + 200)
    return data[off:end].decode("utf-8", "replace")

def main():
    data = META.read_bytes()
    magic, version = struct.unpack_from("<II", data, 0)
    print(f"magic=0x{magic:08x} version={version}")
    if magic != 0xFAB11BAF:
        raise SystemExit("not IL2CPP metadata")

    pairs = []
    for idx in range(40):
        off = u32(data, 8 + idx * 8)
        size = u32(data, 12 + idx * 8)
        pairs.append((off, size))
        print(f"pair[{idx:02d}] off=0x{off:x} size=0x{size:x}")

    string_off, string_size = pairs[2]
    methods_off, methods_size = pairs[6]
    fields_off, fields_size = pairs[14]
    types_off, types_size = pairs[24]
    images_off, images_size = pairs[26]

    def s(idx):
        if idx < 0 or idx >= string_size:
            return f"<badstr:{idx}>"
        return cstr(data, string_off + idx)

    method_size = 0x1c
    type_size = 0x58
    image_size_candidates = [0x28, 0x30, 0x38, 0x40]

    types = []
    for off in range(types_off, types_off + types_size, type_size):
        name_idx = i32(data, off)
        ns_idx = i32(data, off + 4)
        method_start = i32(data, off + 0x38)
        method_count = u32(data, off + 0x4c)
        field_start = i32(data, off + 0x34)
        field_count = u32(data, off + 0x54)
        types.append({
            "off": off,
            "name": s(name_idx),
            "ns": s(ns_idx),
            "method_start": method_start,
            "method_count": method_count,
            "field_start": field_start,
            "field_count": field_count,
        })

    def method_name(index):
        off = methods_off + index * method_size
        if off < methods_off or off + method_size > methods_off + methods_size:
            return f"<badmethod:{index}>"
        return s(i32(data, off))

    def field_name(index):
        off = fields_off + index * 0x14
        if off < fields_off or off + 0x14 > fields_off + fields_size:
            return f"<badfield:{index}>"
        return s(i32(data, off))

    image_rows = []
    for image_size in image_size_candidates:
        if images_size % image_size:
            continue
        rows = []
        ok = 0
        for off in range(images_off, images_off + images_size, image_size):
            name_idx = i32(data, off)
            type_start = i32(data, off + 8)
            type_count = u32(data, off + 12)
            name = s(name_idx)
            if name.endswith(".dll") and 0 <= type_start < len(types) and type_count < 10000:
                ok += 1
            rows.append((name, type_start, type_count, image_size))
        image_rows.append((ok, image_size, rows))
    image_rows.sort(reverse=True, key=lambda x: x[0])
    best_ok, image_size, images = image_rows[0]
    print(f"selected image_size=0x{image_size:x} ok={best_ok}")

    lines = []
    for name, type_start, type_count, _ in images:
        if name != "Assembly-CSharp.dll":
            continue
        lines.append(f"IMAGE {name} type_start={type_start} type_count={type_count}")
        for ti in range(type_start, type_start + type_count):
            if ti < 0 or ti >= len(types):
                continue
            t = types[ti]
            qn = f"{t['ns']}.{t['name']}" if t["ns"] else t["name"]
            lines.append(f"TYPE[{ti}] {qn} methods={t['method_count']} fields={t['field_count']}")
            if t["field_count"]:
                fs = t["field_start"]
                names = [field_name(fi) for fi in range(fs, fs + t["field_count"])]
                lines.append("  FIELDS " + ", ".join(names))
            for mi in range(t["method_start"], t["method_start"] + t["method_count"]):
                lines.append(f"  METHOD[{mi}] {method_name(mi)}")

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT} lines={len(lines)}")
    print("\n".join(lines[:400]))

if __name__ == "__main__":
    main()
