#!/usr/bin/env python3
from pathlib import Path
import json


ATT = Path(__file__).resolve().parent
BIN = ATT / "whws_inner.elf"
OUT = ATT / "static" / "decoded_type_table.json"
OUT_MD = ATT / "static" / "decoded_type_table.md"


def main():
    data = BIN.read_bytes()
    # .rodata is loaded at vaddr 0x7000 with the same file offset in this ELF.
    pos = 0xD600
    rows = []
    limit = 0xD700
    while pos < limit and data[pos] != 0:
        type_id = data[pos]
        n = data[pos + 1]
        key = data[pos + 2]
        enc = data[pos + 3 : pos + 3 + n]
        dec = bytes(b ^ key for b in enc).decode("latin-1", "replace")
        rows.append({"id": type_id, "length": n, "xor_key": key, "value": dec, "file_offset": hex(pos)})
        pos += n + 3
    OUT.write_text(json.dumps(rows, indent=2) + "\n")
    md = ["# Decoded whws type/role table", ""]
    for row in rows:
        md.append(f"- id `{row['id']}` -> `{row['value']}` len={row['length']} key=0x{row['xor_key']:02x} off={row['file_offset']}")
    OUT_MD.write_text("\n".join(md) + "\n")
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
