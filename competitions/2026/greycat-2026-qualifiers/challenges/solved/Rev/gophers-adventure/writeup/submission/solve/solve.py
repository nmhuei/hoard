#!/usr/bin/env python3
"""
Gopher's Adventure! (Grey Cat The Flag 2026 Quals — Rev, 324pts)

Recovers the flag entirely statically from the Go/ebiten WebAssembly binary.

The game (a flappy-bird-style jumper) computes the flag at runtime: it watches
the player's integer X coordinate and, each time X hits one of four hard-coded
"magic" coordinates, it derives 4 bytes of a 16-byte key via a double-sbox
substitution over the X coordinate's little-endian bytes. When X reaches the
final magic value it calls main.rewngfvskjd, which XORs a 39-byte ciphertext
against the derived key (repeating, key[i % 16]) to produce the flag.

Nothing here requires *playing* the game — every input (the magic coordinates,
the seed key, the two S-boxes, the ciphertext) is a static constant stored in
the wasm linear-memory data segments. This script:

  1. parses the wasm data section into a flat memory image,
  2. dereferences the Go slice headers for each constant,
  3. reproduces the key derivation + XOR decrypt.

Usage:
    python3 solve.py [path/to/main.wasm]      # default: ../handout/main.wasm
"""
import struct
import sys
import os

# --- Go slice-header addresses (the symbols' static `[]byte`/`[]uint64` values).
# Each address holds a 24-byte slice header {ptr uint64; len uint64; cap uint64}.
ADDR_TARGETS = 7395440   # []uint64 : the four magic X coordinates
ADDR_SEEDKEY = 7395472   # []byte   : 16-byte seed key
ADDR_ENC     = 7395504   # []byte   : 39-byte ciphertext
ADDR_SBOX_A  = 7395568   # []byte   : 256-byte substitution table A
ADDR_SBOX_B  = 7395600   # []byte   : 256-byte substitution table B


def read_uleb(b, p):
    res = shift = 0
    while True:
        byte = b[p]; p += 1
        res |= (byte & 0x7f) << shift
        if not (byte & 0x80):
            return res, p
        shift += 7


def load_wasm_memory(path):
    """Parse wasm data segments into one flat bytearray addressed by linear-mem offset."""
    data = open(path, "rb").read()
    assert data[:4] == b"\x00asm", "not a wasm module"
    pos = 8
    segs = []  # (offset, bytes)
    while pos < len(data):
        sec_id = data[pos]; pos += 1
        sec_len, pos = read_uleb(data, pos)
        sec_end = pos + sec_len
        if sec_id == 11:  # Data section
            p = pos
            count, p = read_uleb(data, p)
            for _ in range(count):
                flags, p = read_uleb(data, p)
                if flags == 0:                      # active, mem 0, offset expr
                    assert data[p] == 0x41; p += 1  # i32.const
                    off, p = read_uleb(data, p)
                    assert data[p] == 0x0b; p += 1  # end
                    size, p = read_uleb(data, p)
                    segs.append((off, data[p:p+size])); p += size
                elif flags == 1:                    # passive
                    size, p = read_uleb(data, p); p += size
                elif flags == 2:                    # active w/ memidx
                    _, p = read_uleb(data, p)
                    assert data[p] == 0x41; p += 1
                    off, p = read_uleb(data, p)
                    assert data[p] == 0x0b; p += 1
                    size, p = read_uleb(data, p)
                    segs.append((off, data[p:p+size])); p += size
        pos = sec_end
    hi = max(o + len(b) for o, b in segs)
    mem = bytearray(hi)
    for o, b in segs:
        mem[o:o+len(b)] = b
    return mem


def slice_hdr(mem, addr):
    """Return (ptr, len) from a 24-byte Go slice header at addr."""
    ptr = struct.unpack_from("<Q", mem, addr)[0]
    ln  = struct.unpack_from("<Q", mem, addr + 8)[0]
    return ptr, ln


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else \
        os.path.join(os.path.dirname(__file__), "..", "handout", "main.wasm")
    mem = load_wasm_memory(path)

    tp, tl = slice_hdr(mem, ADDR_TARGETS)
    targets = list(struct.unpack_from(f"<{tl}Q", mem, tp))

    sp, sl = slice_hdr(mem, ADDR_SEEDKEY)
    seed = bytes(mem[sp:sp+sl])

    ep, el = slice_hdr(mem, ADDR_ENC)
    enc = bytes(mem[ep:ep+el])

    ap, al = slice_hdr(mem, ADDR_SBOX_A)
    sboxA = bytes(mem[ap:ap+al])
    bp, bl = slice_hdr(mem, ADDR_SBOX_B)
    sboxB = bytes(mem[bp:bp+bl])

    assert sorted(sboxA) == list(range(256)), "sboxA not a permutation"
    assert sorted(sboxB) == list(range(256)), "sboxB not a permutation"

    print("magic X coords :", [hex(x) for x in targets])
    print("seed key       :", seed.hex())
    print("ciphertext     :", enc.hex(), f"({len(enc)} bytes)")

    # Key derivation: for each magic coordinate, its 4 little-endian bytes fill
    # 4 consecutive key slots:  key[ki] = sboxB[ seed[ki] ^ sboxA[x_byte] ].
    key = bytearray(16)
    for block_index, x in enumerate(targets):
        for j in range(4):
            ki = block_index * 4 + j
            key[ki] = sboxB[seed[ki] ^ sboxA[x & 0xff]]
            x >>= 8
    print("derived key    :", key.hex())

    flag = bytes(c ^ key[i % 16] for i, c in enumerate(enc))
    print("FLAG           :", flag.decode())


if __name__ == "__main__":
    main()
