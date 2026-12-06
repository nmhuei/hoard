#!/usr/bin/env python3
"""
flag_checkers (NHNC 2026, Raymond, 289pts) — independent static recovery.

The stripped static ELF is a hand-written raw-syscall obfuscated flag checker.
It mmaps an RWX scratch region at 0x30000000, copies in self-modifying code, and
runs a CBC-chained 15-round Feistel over 17 8-byte blocks of the input, then
compares the 0x88 (136) byte output buffer against a hardcoded target in .data.
The fork/futex "anti-debug" only reorders WHEN iterations run; the math per index
r14 (0..254) is fully deterministic. We reimplement that math and INVERT it.

Per block rbp (0..16), state S chains (CBC), IV = 0x0F1E2D3C4B5A6978:
  x        = int(input[8*rbp:+8], 'big') ^ S
  lo,hi    = x & 0xffffffff, x >> 32          (lo=[0x3000000c], hi=[0x30000008])
  for r15 in 0..14:  (Feistel round)
      ebx    = table6[r15%6] ^ ((r15+1)*0x9E3779B9 & 0xffffffff)
      t      = lo ^ ebx
      f      = rol32(sbox_sub[idx(r15)](t), rot(r15))
      lo,hi  = (hi ^ f), lo          # new_lo=old_hi^F(old_lo); new_hi=old_lo
  S_new    = lo | (hi<<32)
  output[rbp] = int(S_new).to_bytes(8,'big') byteswapped -> = bswap64(S_new)
  S        = S_new
where
  idx(r)   = (r*3+1) & 3           (which of 4 256-byte sbox tables)
  rot(r)   = ((r*7+3) % 31) + 1    (rol amount)
  sbox_sub[k](v) = S_k[v&0xff] | S_k[(v>>8)&0xff]<<8 | S_k[(v>>16)&0xff]<<16 | S_k[(v>>24)&0xff]<<24

Inversion (per block, reverse round order 14..0):
  S_new  = bswap64(target[rbp])
  lo,hi  = S_new & 0xffffffff, S_new >> 32
  for r15 in 14..0:  old_lo=hi ; old_hi=lo ^ F(old_lo,r15) ; lo,hi = old_lo,old_hi
  x      = lo | (hi<<32)
  input[rbp] = (x ^ S) as 8 big-endian bytes  ;  S = S_new

Usage: run standalone — reads the constants + target straight out of the
handout binary's .data section (no execution of the binary needed).
"""
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "..", "..", "..", "handout", "flag_checkers")
data = open(BIN, "rb").read()

def rd(vaddr, n):
    off = 0x2000 + (vaddr - 0x402000)   # .data: paddr 0x2000 <-> vaddr 0x402000
    return data[off:off+n]

MASK = 0xFFFFFFFF
GOLDEN = 0x9E3779B9
IV = 0x0F1E2D3C4B5A6978

def rol32(v, r):
    r &= 31
    v &= MASK
    return ((v << r) | (v >> (32 - r))) & MASK if r else v

# --- constants extracted from .data ---
table6 = [struct.unpack("<I", rd(0x402020 + i*4, 4)[0:4])[0] ^ 0xA5A5A5A5 for i in range(6)]
sbox = [rd(0x402080 + k*0x100, 0x100) for k in range(4)]   # 4 x 256-byte tables
target = rd(0x402480, 0x88)                                 # 136 bytes

assert table6 == [0xA5A5F00D, 0x1337BEEF, 0x0BADC0DE, 0xFACEB00C, 0xDEADC0DE, 0x8BADF00D], table6

def idx(r):  return (r*3 + 1) & 3
def rot(r):  return ((r*7 + 3) % 31) + 1

def sub(v, k):
    S = sbox[k]
    return (S[v & 0xff] | (S[(v >> 8) & 0xff] << 8) |
            (S[(v >> 16) & 0xff] << 16) | (S[(v >> 24) & 0xff] << 24)) & MASK

def F(lo, r):
    ebx = (table6[r % 6] ^ ((r + 1) * GOLDEN & MASK)) & MASK
    t = (lo ^ ebx) & MASK
    return rol32(sub(t, idx(r)), rot(r))

def bswap64(x):
    return int.from_bytes(x.to_bytes(8, "little"), "big")

# --- forward transform (for self-check) ---
def encrypt(inp):
    assert len(inp) == 136
    out = bytearray(136)
    S = IV
    for rbp in range(17):
        x = int.from_bytes(inp[8*rbp:8*rbp+8], "big") ^ S
        lo, hi = x & MASK, (x >> 32) & MASK
        for r in range(15):
            lo, hi = (hi ^ F(lo, r)) & MASK, lo
        S = (lo | (hi << 32)) & 0xFFFFFFFFFFFFFFFF
        # store: bswap64(S) written as an LE qword == S serialized big-endian
        out[8*rbp:8*rbp+8] = S.to_bytes(8, "big")
    return bytes(out)

# --- inverse transform: recover input from target ---
def decrypt(tgt):
    inp = bytearray(136)
    S = IV
    for rbp in range(17):
        Snew = int.from_bytes(tgt[8*rbp:8*rbp+8], "big")
        lo, hi = Snew & MASK, (Snew >> 32) & MASK
        for r in range(14, -1, -1):
            old_lo = hi
            old_hi = (lo ^ F(old_lo, r)) & MASK
            lo, hi = old_lo, old_hi
        x = (lo | (hi << 32)) & 0xFFFFFFFFFFFFFFFF
        inp[8*rbp:8*rbp+8] = (x ^ S).to_bytes(8, "big")
        S = Snew
    return bytes(inp)

def main():
    recovered = decrypt(target)

    # round-trip self check: our inverse truly inverts our forward
    assert encrypt(recovered) == target, "forward/inverse mismatch"
    # strip trailing zero pad (mmap zero-fill; flag is 134 bytes)
    flag = recovered.rstrip(b"\x00")
    print("recovered (136 bytes, hex):", recovered.hex())
    print("flag:", flag.decode())
    print("flag len:", len(flag))


if __name__ == "__main__":
    main()
