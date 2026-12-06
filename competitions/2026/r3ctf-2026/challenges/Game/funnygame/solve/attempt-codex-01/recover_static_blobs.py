#!/usr/bin/env python3
from pathlib import Path
import hashlib, re

game_path = Path("solve/attempt-codex-01/extracted/GameAssembly.dll")
game = game_path.read_bytes()
meta = Path("solve/attempt-codex-01/extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat").read_bytes()
outdir = Path("solve/attempt-codex-01/logs/static_blobs")
outdir.mkdir(parents=True, exist_ok=True)

# Custom compiler-generated private implementation names near Assembly-CSharp.
names = [
    "185B843740A46F763203CAA824C4F200F35F84546493142757D3761E28634DCF",
    "24E4EDC3F871CA195EBE5906A0320CF83287F91524234F7D8D51E0436BD0B222",
    "2B435F2B9A9988644E238217223E5A37840E891F5BE717B5F473CC994B431287",
    "426BF782F22552747F8948383622BFC0A328BE3C32F887D2E9066A681103AE49",
    "57D64C9382E70E3EDB972719E4F0E4975764B8B00B18708D953947D79B2F15CF",
    "73CA3E85E6BB6CF7389E80A293A88355DDE51FB0922EFDCFC5F21E2A8198B98F",
    "7625328C89E295E3886BEBBE07610B9844549E9426B89E88363D6181238BE7BD",
    "81C32717C47C40201A0EE7A0C68CBABE47C0024D3899D4BCBD32529918D546B8",
    "B96011119ACC5F7C81E7008046A9DBFB1963525A87B789C636F9F650B9440AAE",
    "F727AC77C225449105B739F68CC929AB2B156CBA69A4D3EF9ADF8CB9BD0ECF79",
]
sizes = [12, 32, 35, 41, 45, 46, 47, 377, 512, 1698]

targets = {bytes.fromhex(n): n for n in names}
def ranges():
    try:
        import pefile
        pe = pefile.PE(str(game_path), fast_load=True)
        for sec in pe.sections:
            name = sec.Name.rstrip(b"\0").decode("ascii", "replace")
            if name in {".rdata", ".data", ".text"}:
                start = sec.PointerToRawData
                end = min(start + sec.SizeOfRawData, len(game))
                yield name, start, end
    except Exception as e:
        print(f"pefile failed, using whole file: {e}")
        yield "whole", 0, len(game)

print("== sha256 aligned window matches ==")
hits = []
for secname, start, end in ranges():
    print(f"section={secname} range=0x{start:x}..0x{end:x}")
    for align in (16, 8, 4, 1):
        if hits and align == 1:
            continue
        for size in sizes:
            first = start + ((align - start) % align)
            for off in range(first, end - size + 1, align):
                h = hashlib.sha256(game[off:off+size]).digest()
                if h in targets:
                    name = targets[h]
                    if any(x[0] == name and x[1] == size and x[2] == off for x in hits):
                        continue
                    data = game[off:off+size]
                    hits.append((name, size, off, data))
                    fn = outdir / f"{name[:8]}_{size}_0x{off:x}.bin"
                    fn.write_bytes(data)
                    preview = data[:128]
                    asc = ''.join(chr(c) if 32 <= c < 127 else '.' for c in preview)
                    print(f"align={align} name={name} size={size} off=0x{off:x} va=0x{0x180001000+off:x} file={fn.name} hex={preview.hex()} ascii={asc}")

print(f"hits={len(hits)}")

print("\n== alternate hashes over metadata strings as data ==")
for s in sizes:
    pass
