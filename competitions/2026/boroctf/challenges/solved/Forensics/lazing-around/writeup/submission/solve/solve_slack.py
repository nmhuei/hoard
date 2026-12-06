#!/usr/bin/env python3
"""
Lazing Around — BoroCTF 2026 — Forensics 200 pts
Flag hidden in ext4 FILE SLACK space (bytes after a file's content, before the
end of its 4096-byte block). 18 of 500 noise log-files carry 2 bytes each;
sort by the filename's numeric suffix, concat -> flag.

Usage: python3 solve_slack.py [/path/to/chal]
Default: ../../handout/chal (relative to this script).
"""
import struct, sys, os

def _find_chal():
    here = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):                       # walk up to the challenge root
        cand = os.path.join(here, 'handout', 'chal')
        if os.path.exists(cand):
            return cand
        here = os.path.dirname(here)
    return os.path.join(os.path.dirname(__file__), '..', '..', 'handout', 'chal')

IMG = sys.argv[1] if len(sys.argv) > 1 else _find_chal()
d = open(IMG, 'rb').read()

SB = 1024
bs = 1 << (10 + struct.unpack_from('<H', d, SB + 24)[0])      # block size (4096)
inode_size = struct.unpack_from('<H', d, SB + 88)[0]          # 256
GDT = bs
itable = (struct.unpack_from('<I', d, GDT + 8)[0] |
          (struct.unpack_from('<I', d, GDT + 0x28)[0] << 32))  # inode table block


def read_inode(ino):
    off = itable * bs + (ino - 1) * inode_size
    return d[off: off + inode_size]


def extents(raw):
    """Yield (block_number) for every block of a single-level extent file."""
    ib = 40
    if struct.unpack_from('<H', raw, ib)[0] != 0xF30A:        # EXT4_EXT_MAGIC
        return
    nent = struct.unpack_from('<H', raw, ib + 2)[0]
    depth = struct.unpack_from('<H', raw, ib + 6)[0]
    if depth != 0:
        return
    for i in range(nent):
        eo = ib + 12 + i * 12
        ee_len = struct.unpack_from('<H', raw, eo + 4)[0]
        start = struct.unpack_from('<I', raw, eo + 8)[0]
        for b in range(ee_len):
            yield start + b


def file_size(raw):
    return struct.unpack_from('<I', raw, 4)[0]


# Walk the root directory (inode 2) across ALL its blocks, linearly.
entries = []
for blk in extents(read_inode(2)):
    pos, end = blk * bs, blk * bs + bs
    while pos < end:
        ino, rec_len, name_len, ftype = struct.unpack_from('<IHBB', d, pos)
        if rec_len == 0:
            break
        if ino != 0:
            name = d[pos + 8: pos + 8 + name_len].decode('latin1')
            if name not in ('.', '..', 'lost+found'):
                entries.append((ino, name))
        pos += rec_len

# Pull the slack bytes (content_end .. block_end, up to first 0x00) of each file.
frags = []
for ino, name in entries:
    raw = read_inode(ino)
    blks = list(extents(raw))
    if not blks:
        continue
    blk, fsize = blks[0], file_size(raw)
    slack = d[blk * bs + fsize: (blk + 1) * bs]
    chunk = bytearray()
    for b in slack:
        if b == 0:
            break
        chunk.append(b)
    if chunk:
        n = int(name.split('_')[-1].split('.')[0])
        frags.append((n, name, bytes(chunk)))

frags.sort()
print(f"Fragments found: {len(frags)}")
for n, name, c in frags:
    print(f"  {n:4}  {name:25}  {c!r}")
flag = b''.join(c for _, _, c in frags).decode('latin1')
print(f"\nFlag: {flag}")
print(f"Length: {len(flag)}")
