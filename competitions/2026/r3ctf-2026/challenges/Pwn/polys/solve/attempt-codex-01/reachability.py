#!/usr/bin/env python3
"""
Model addresses reachable by the OOB low-byte heap pointer edit.

For a stored heap pointer p, slot 253 lets us preserve every byte except p&0xff.
So the reachable range is exactly [p&~0xff, p|0xff]. This checks whether any
available polynomial chunk can reach tcache metadata for the fixed malloc(0x200)
request used by the challenge.
"""

HEAP_BASE = 0x55555555a000
FIRST_USER = HEAP_BASE + 0x2a0
CHUNK_STEP = 0x210
MAX_CHUNKS = 192

# glibc tcache_perthread_struct approximation on 64-bit:
# uint16_t counts[64] at +0x00, entries[64] at +0x80.
TCACHE_COUNTS = HEAP_BASE
TCACHE_ENTRIES = HEAP_BASE + 0x80
REQ_SIZE = 0x210
BIN = (REQ_SIZE - 0x20) // 0x10
COUNT_ADDR = TCACHE_COUNTS + BIN * 2
ENTRY_ADDR = TCACHE_ENTRIES + BIN * 8

print(f"heap_base        = {HEAP_BASE:#x}")
print(f"fixed chunk size = {REQ_SIZE:#x}, tcache bin = {BIN}")
print(f"target count[{BIN}] = {COUNT_ADDR:#x}")
print(f"target entry[{BIN}] = {ENTRY_ADDR:#x}")

hits = []
near = []
for i in range(MAX_CHUNKS):
    p = FIRST_USER + i * CHUNK_STEP
    lo = p & ~0xff
    hi = lo | 0xff
    if lo <= COUNT_ADDR <= hi or lo <= ENTRY_ADDR <= hi:
        hits.append((i, p, lo, hi))
    if abs(lo - ENTRY_ADDR) < 0x400 or abs(lo - COUNT_ADDR) < 0x400:
        near.append((i, p, lo, hi))

print("direct hits:")
for row in hits:
    print("  chunk%-3d p=%#x reaches [%#x,%#x]" % row)
if not hits:
    print("  none")

print("near low-byte windows:")
for row in near[:12]:
    print("  chunk%-3d p=%#x reaches [%#x,%#x]" % row)
