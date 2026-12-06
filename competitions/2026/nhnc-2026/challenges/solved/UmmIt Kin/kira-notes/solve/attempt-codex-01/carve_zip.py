#!/usr/bin/env python3
from pathlib import Path

data = (Path(__file__).resolve().parent / "proton_files" / "of.img").read_bytes()
out = Path(__file__).resolve().parent / "disk_extract"
out.mkdir(exist_ok=True)

for start in [0x10980400, data.find(b"PK\x03\x04", 0x10900000)]:
    if start < 0:
        continue
    eocd = data.find(b"PK\x05\x06", start)
    if eocd < 0:
        continue
    size = eocd + 22 - start
    # Include any EOCD comment if present.
    comment_len = int.from_bytes(data[eocd+20:eocd+22], "little")
    size += comment_len
    blob = data[start:start+size]
    target = out / f"carved_{start:x}.zip"
    target.write_bytes(blob)
    print(f"{target} start={start:#x} size={len(blob)}")
