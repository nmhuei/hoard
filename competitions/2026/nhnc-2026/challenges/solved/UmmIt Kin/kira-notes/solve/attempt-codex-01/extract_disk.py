#!/usr/bin/env python3
import struct
from pathlib import Path

img = Path(__file__).resolve().parent / "proton_files" / "of.img"
data = img.read_bytes()
out = Path(__file__).resolve().parent / "disk_extract"
out.mkdir(exist_ok=True)

print(f"size={len(data)}")

def hexdump(off, n=256):
    chunk = data[off:off+n]
    print(f"--- {off:#x} ---")
    for i in range(0, len(chunk), 16):
        b = chunk[i:i+16]
        asc = ''.join(chr(x) if 32 <= x < 127 else '.' for x in b)
        print(f"{off+i:08x}  {b.hex(' '):47}  {asc}")

for needle in [b"flag.txt", b"NHNC{", b"FAT", b"NTFS", b"EXT", b"LUKS", b"EFI PART"]:
    print(f"needle {needle!r}")
    pos = -1
    c = 0
    while True:
        pos = data.find(needle, pos + 1)
        if pos < 0:
            break
        print(f"  {pos:#x}")
        hexdump(max(0, pos - 128), 384)
        c += 1
        if c >= 10:
            break

# GPT entries at LBA2 when protective MBR exists.
if data[512:520] == b"EFI PART":
    print("GPT header found")
    part_lba = struct.unpack_from("<Q", data, 512 + 72)[0]
    num = struct.unpack_from("<I", data, 512 + 80)[0]
    entsz = struct.unpack_from("<I", data, 512 + 84)[0]
    print(f"partition_entries_lba={part_lba} num={num} entsz={entsz}")
    for i in range(min(num, 16)):
        off = part_lba * 512 + i * entsz
        ent = data[off:off+entsz]
        if ent[:16] == b"\0" * 16:
            continue
        first = struct.unpack_from("<Q", ent, 32)[0]
        last = struct.unpack_from("<Q", ent, 40)[0]
        name = ent[56:128].decode("utf-16le", errors="ignore").rstrip("\0")
        print(f"GPT[{i}] first={first} last={last} bytes={first*512:#x}-{(last+1)*512:#x} name={name!r}")
        hexdump(first * 512, 512)

# Try FAT32 directory walk for each plausible partition offset.
def parse_fat32(base):
    bps = struct.unpack_from("<H", data, base + 11)[0]
    spc = data[base + 13]
    rsv = struct.unpack_from("<H", data, base + 14)[0]
    nfats = data[base + 16]
    fatsz = struct.unpack_from("<I", data, base + 36)[0]
    root_cluster = struct.unpack_from("<I", data, base + 44)[0]
    if bps not in (512, 1024, 2048, 4096) or spc == 0 or fatsz == 0:
        return False
    fat_off = base + rsv * bps
    data_off = base + (rsv + nfats * fatsz) * bps
    print(f"FAT32 base={base:#x} bps={bps} spc={spc} rsv={rsv} nfats={nfats} fatsz={fatsz} root={root_cluster} data_off={data_off:#x}")
    def cl_off(c):
        return data_off + (c - 2) * spc * bps
    def next_cluster(c):
        return struct.unpack_from("<I", data, fat_off + c * 4)[0] & 0x0fffffff
    def read_cluster_chain(c, limit=10000):
        chunks = []
        seen = set()
        while 2 <= c < 0x0ffffff8 and c not in seen and len(seen) < limit:
            seen.add(c)
            chunks.append(data[cl_off(c):cl_off(c) + spc * bps])
            c = next_cluster(c)
        return b"".join(chunks)
    def short_name(ent):
        name = ent[:8].decode("ascii", errors="replace").rstrip()
        ext = ent[8:11].decode("ascii", errors="replace").rstrip()
        return f"{name}.{ext}" if ext else name
    def walk_dir(c, prefix=""):
        d = read_cluster_chain(c)
        lfn = []
        for off in range(0, len(d), 32):
            ent = d[off:off+32]
            if ent[0] == 0:
                break
            if ent[0] == 0xE5:
                lfn = []
                continue
            attr = ent[11]
            if attr == 0x0F:
                chars = ent[1:11] + ent[14:26] + ent[28:32]
                lfn.append(chars.decode("utf-16le", errors="ignore").rstrip("\uffff\0"))
                continue
            name = "".join(reversed(lfn)) if lfn else short_name(ent)
            lfn = []
            hi = struct.unpack_from("<H", ent, 20)[0]
            lo = struct.unpack_from("<H", ent, 26)[0]
            first = (hi << 16) | lo
            size = struct.unpack_from("<I", ent, 28)[0]
            full = prefix + name
            print(f"{full} attr={attr:#x} cluster={first} size={size}")
            if attr & 0x10:
                if name not in (".", "..") and first >= 2:
                    walk_dir(first, full + "/")
            else:
                content = read_cluster_chain(first)[:size] if first >= 2 else b""
                safe = full.replace("/", "_")
                (out / safe).write_bytes(content)
                if b"NHNC{" in content or "flag" in full.lower():
                    print(f"EXTRACTED_INTEREST {full}: {content[:500]!r}")
        return True
    walk_dir(root_cluster)
    return True

for base in [2048 * 512, 34 * 512, 1 * 512, 0]:
    try:
        if data[base + 82:base + 90] == b"FAT32   ":
            parse_fat32(base)
    except Exception as e:
        print(f"FAT parse failed base={base:#x}: {e}")
