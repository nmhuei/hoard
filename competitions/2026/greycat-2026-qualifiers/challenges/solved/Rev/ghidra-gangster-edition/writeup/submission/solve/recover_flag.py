#!/usr/bin/env python3
"""
Static solver for "ghidra gangster edition".

Usage:
    python recover_flag.py /path/to/Ghidra/Features/Decompiler/os/win_x86_64/decompile.exe

No Windows or Ghidra runtime is needed.  The script decodes the tampered
decompiler's hidden context program, inverts the function-fact checks, and
decrypts the flag chunks.
"""

from __future__ import annotations

import hashlib
import struct
import sys
from pathlib import Path

MASK64 = (1 << 64) - 1

IMAGE_BASE = 0x140000000
CTX_PROGRAM_RVA = 0x297500
CTX_ENTRY_COUNT = 0x1D4
CTX_ENTRY_SIZE = 0x88

GADGETS = {
    0x140089960: "load_fact",
    0x1401E98B0: "mov_reg",
    0x1401E96E0: "op_imm",
    0x1401E97F0: "op_reg",
    0x1401BF380: "store_slot",
    0x140042FE0: "load_slot",
}

AES_SBOX = [
    0x63, 0x7C, 0x77, 0x7B, 0xF2, 0x6B, 0x6F, 0xC5, 0x30, 0x01, 0x67, 0x2B, 0xFE, 0xD7, 0xAB, 0x76,
    0xCA, 0x82, 0xC9, 0x7D, 0xFA, 0x59, 0x47, 0xF0, 0xAD, 0xD4, 0xA2, 0xAF, 0x9C, 0xA4, 0x72, 0xC0,
    0xB7, 0xFD, 0x93, 0x26, 0x36, 0x3F, 0xF7, 0xCC, 0x34, 0xA5, 0xE5, 0xF1, 0x71, 0xD8, 0x31, 0x15,
    0x04, 0xC7, 0x23, 0xC3, 0x18, 0x96, 0x05, 0x9A, 0x07, 0x12, 0x80, 0xE2, 0xEB, 0x27, 0xB2, 0x75,
    0x09, 0x83, 0x2C, 0x1A, 0x1B, 0x6E, 0x5A, 0xA0, 0x52, 0x3B, 0xD6, 0xB3, 0x29, 0xE3, 0x2F, 0x84,
    0x53, 0xD1, 0x00, 0xED, 0x20, 0xFC, 0xB1, 0x5B, 0x6A, 0xCB, 0xBE, 0x39, 0x4A, 0x4C, 0x58, 0xCF,
    0xD0, 0xEF, 0xAA, 0xFB, 0x43, 0x4D, 0x33, 0x85, 0x45, 0xF9, 0x02, 0x7F, 0x50, 0x3C, 0x9F, 0xA8,
    0x51, 0xA3, 0x40, 0x8F, 0x92, 0x9D, 0x38, 0xF5, 0xBC, 0xB6, 0xDA, 0x21, 0x10, 0xFF, 0xF3, 0xD2,
    0xCD, 0x0C, 0x13, 0xEC, 0x5F, 0x97, 0x44, 0x17, 0xC4, 0xA7, 0x7E, 0x3D, 0x64, 0x5D, 0x19, 0x73,
    0x60, 0x81, 0x4F, 0xDC, 0x22, 0x2A, 0x90, 0x88, 0x46, 0xEE, 0xB8, 0x14, 0xDE, 0x5E, 0x0B, 0xDB,
    0xE0, 0x32, 0x3A, 0x0A, 0x49, 0x06, 0x24, 0x5C, 0xC2, 0xD3, 0xAC, 0x62, 0x91, 0x95, 0xE4, 0x79,
    0xE7, 0xC8, 0x37, 0x6D, 0x8D, 0xD5, 0x4E, 0xA9, 0x6C, 0x56, 0xF4, 0xEA, 0x65, 0x7A, 0xAE, 0x08,
    0xBA, 0x78, 0x25, 0x2E, 0x1C, 0xA6, 0xB4, 0xC6, 0xE8, 0xDD, 0x74, 0x1F, 0x4B, 0xBD, 0x8B, 0x8A,
    0x70, 0x3E, 0xB5, 0x66, 0x48, 0x03, 0xF6, 0x0E, 0x61, 0x35, 0x57, 0xB9, 0x86, 0xC1, 0x1D, 0x9E,
    0xE1, 0xF8, 0x98, 0x11, 0x69, 0xD9, 0x8E, 0x94, 0x9B, 0x1E, 0x87, 0xE9, 0xCE, 0x55, 0x28, 0xDF,
    0x8C, 0xA1, 0x89, 0x0D, 0xBF, 0xE6, 0x42, 0x68, 0x41, 0x99, 0x2D, 0x0F, 0xB0, 0x54, 0xBB, 0x16,
]

AES_INV_SBOX = [0] * 256
for i, value in enumerate(AES_SBOX):
    AES_INV_SBOX[value] = i

RCON = [0x00, 0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]


def u32(data: bytes, off: int) -> int:
    return struct.unpack_from("<I", data, off)[0]


def u64(data: bytes, off: int) -> int:
    return struct.unpack_from("<Q", data, off)[0]


def rol64(x: int, n: int) -> int:
    n &= 63
    return ((x << n) | (x >> (64 - n))) & MASK64 if n else x & MASK64


def parse_sections(pe: bytes) -> list[tuple[int, int, int, int]]:
    peoff = u32(pe, 0x3C)
    if pe[peoff:peoff + 4] != b"PE\0\0":
        raise ValueError("not a PE file")
    section_count = struct.unpack_from("<H", pe, peoff + 6)[0]
    opt_size = struct.unpack_from("<H", pe, peoff + 20)[0]
    sec = peoff + 24 + opt_size
    out = []
    for i in range(section_count):
        base = sec + i * 40
        vsize = u32(pe, base + 8)
        vaddr = u32(pe, base + 12)
        raw_size = u32(pe, base + 16)
        raw_ptr = u32(pe, base + 20)
        out.append((vaddr, max(vsize, raw_size), raw_ptr, raw_size))
    return out


def rva_to_off(sections: list[tuple[int, int, int, int]], rva: int) -> int:
    for vaddr, vsize, raw_ptr, raw_size in sections:
        if vaddr <= rva < vaddr + vsize:
            return raw_ptr + (rva - vaddr)
    raise ValueError(f"RVA not mapped: 0x{rva:x}")


def decrypt_context_entry(pe: bytes, sections: list[tuple[int, int, int, int]], index: int) -> list[int]:
    src = rva_to_off(sections, CTX_PROGRAM_RVA + index * CTX_ENTRY_SIZE)
    c1 = 0x8D4E217BC9A6F035
    c2 = 0x52C7E9A1364BD80F
    c3 = 0x3F1A6C95E27B40D3
    words = []
    for j in range(17):
        key = ((j * c2) & MASK64) ^ ((index * c1) & MASK64) ^ c3
        words.append((u64(pe, src + 8 * j) ^ key) & MASK64)
    return words


def recover_rounds(pe: bytes, sections: list[tuple[int, int, int, int]]) -> list[tuple[list[int], list[int]]]:
    seq = []
    for i in range(CTX_ENTRY_COUNT):
        words = decrypt_context_entry(pe, sections, i)
        rip, rdx = words[0], words[3]
        seq.append((GADGETS[rip], rdx))

    starts = [i for i, (kind, _) in enumerate(seq) if kind == "load_fact"] + [len(seq)]
    ciphers = []
    for start, end in zip(starts, starts[1:]):
        rots, adds = [], []
        i = start
        while i < end - 1:
            kind, rdx = seq[i]
            next_kind, next_rdx = seq[i + 1]
            if kind == "op_imm" and (rdx & 0xF) == 8 and next_kind == "op_imm" and (next_rdx & 0xF) == 0:
                rots.append(rdx >> 32)
                adds.append(next_rdx >> 32)
                i += 2
            else:
                i += 1
        if len(rots) != 16:
            raise ValueError(f"unexpected round count at entry {start}: {len(rots)}")
        ciphers.append((rots, adds))
    return ciphers


def feistel_forward(value: int, rots: list[int], adds: list[int]) -> tuple[int, int]:
    x = value & MASK64
    y = rol64(x, 32)
    for r, a in zip(rots, adds):
        x, y = y, (x ^ ((rol64(y, r) + a) & MASK64)) & MASK64
    return x, y


def feistel_inverse(left: int, right: int, rots: list[int], adds: list[int]) -> int:
    x, y = left, right
    for r, a in reversed(list(zip(rots, adds))):
        x, y = (y ^ ((rol64(x, r) + a) & MASK64)) & MASK64, x
    if y != rol64(x, 32):
        raise ValueError("inverted value did not match expected initial rotate")
    return x


def xtime(x: int) -> int:
    x <<= 1
    return (x ^ 0x11B) & 0xFF if x & 0x100 else x


def gmul(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1:
            out ^= a
        a = xtime(a)
        b >>= 1
    return out


def key_expand_256(key: bytes) -> list[bytes]:
    if len(key) != 32:
        raise ValueError("AES-256 key must be 32 bytes")
    words = [bytearray(key[i:i + 4]) for i in range(0, 32, 4)]
    for i in range(8, 60):
        temp = bytearray(words[i - 1])
        if i % 8 == 0:
            temp = temp[1:] + temp[:1]
            temp = bytearray(AES_SBOX[b] for b in temp)
            temp[0] ^= RCON[i // 8]
        elif i % 8 == 4:
            temp = bytearray(AES_SBOX[b] for b in temp)
        words.append(bytearray(a ^ b for a, b in zip(words[i - 8], temp)))
    return [bytes().join(words[i:i + 4]) for i in range(0, 60, 4)]


def add_round_key(state: bytearray, rk: bytes) -> None:
    for i in range(16):
        state[i] ^= rk[i]


def inv_shift_rows(state: bytearray) -> None:
    old = state[:]
    for r in range(4):
        for c in range(4):
            state[r + 4 * c] = old[r + 4 * ((c - r) % 4)]


def inv_sub_bytes(state: bytearray) -> None:
    for i, value in enumerate(state):
        state[i] = AES_INV_SBOX[value]


def inv_mix_columns(state: bytearray) -> None:
    for c in range(4):
        i = 4 * c
        a0, a1, a2, a3 = state[i:i + 4]
        state[i + 0] = gmul(a0, 14) ^ gmul(a1, 11) ^ gmul(a2, 13) ^ gmul(a3, 9)
        state[i + 1] = gmul(a0, 9) ^ gmul(a1, 14) ^ gmul(a2, 11) ^ gmul(a3, 13)
        state[i + 2] = gmul(a0, 13) ^ gmul(a1, 9) ^ gmul(a2, 14) ^ gmul(a3, 11)
        state[i + 3] = gmul(a0, 11) ^ gmul(a1, 13) ^ gmul(a2, 9) ^ gmul(a3, 14)


def aes256_decrypt_block(key: bytes, block: bytes) -> bytes:
    if len(block) != 16:
        raise ValueError("AES block must be 16 bytes")
    round_keys = key_expand_256(key)
    state = bytearray(block)
    add_round_key(state, round_keys[14])
    for rnd in range(13, 0, -1):
        inv_shift_rows(state)
        inv_sub_bytes(state)
        add_round_key(state, round_keys[rnd])
        inv_mix_columns(state)
    inv_shift_rows(state)
    inv_sub_bytes(state)
    add_round_key(state, round_keys[0])
    return bytes(state)


def sha256(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2

    pe_path = Path(sys.argv[1])
    pe = pe_path.read_bytes()
    sections = parse_sections(pe)

    targets_a = [u64(pe, rva_to_off(sections, 0x21FAB8 + 8 * i)) for i in range(3)]
    targets_b = [u64(pe, rva_to_off(sections, 0x21FAD8 + 8 * i)) for i in range(3)]
    ciphertext = pe[rva_to_off(sections, 0x21FB00):rva_to_off(sections, 0x21FB00) + 64]
    blocks = [ciphertext[i:i + 16] for i in range(0, 64, 16)]

    ciphers = recover_rounds(pe, sections)
    fact0 = feistel_inverse(targets_a[0], targets_b[0], *ciphers[0])
    fact1 = feistel_inverse(targets_a[1], targets_b[1], *ciphers[1])
    size = feistel_inverse(targets_a[2], targets_b[2], *ciphers[2])

    name = fact0.to_bytes(8, "little") + fact1.to_bytes(8, "little")

    chunks = [
        aes256_decrypt_block(sha256(name[:8]), blocks[0]),
        aes256_decrypt_block(sha256(name[8:16]), blocks[1]),
        aes256_decrypt_block(sha256(name + size.to_bytes(8, "little") + b"\x02"), blocks[2]),
    ]

    printable = set(range(0x20, 0x7F))
    block_count = None
    final_chunk = None
    for candidate in range(1, 10000):
        left, right = feistel_forward(candidate, *ciphers[3])
        key_material = left.to_bytes(8, "little") + right.to_bytes(8, "little")
        plain = aes256_decrypt_block(sha256(key_material), blocks[3])
        if all(c in printable for c in plain):
            block_count = candidate
            final_chunk = plain
            break
    if block_count is None:
        raise ValueError("no printable final block found")

    chunks.append(final_chunk)
    flag = b"".join(chunks).decode("ascii")

    print(f"function_name = {name.decode('ascii')}")
    print(f"function_size = 0x{size:x} ({size})")
    print(f"basic_blocks = {block_count}")
    print(f"flag = {flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
