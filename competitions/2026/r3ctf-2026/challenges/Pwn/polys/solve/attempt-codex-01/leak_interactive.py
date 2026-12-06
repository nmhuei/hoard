#!/usr/bin/env python3
import re
from pathlib import Path
from pwn import context, process

context.log_level = "error"

MOD = 0x88000001
N = 128
ROOT = 3
OLD_TOP = 0x1F6C1
TARGET = 0x6C1
TOP_MUL = (TARGET * pow(OLD_TOP, -1, MOD)) % MOD
HERE = Path("/work/solve/attempt-codex-01")
BIN = HERE / "extracted/polys"


def ntt(a, invert=False):
    a = list(a) + [0] * (N - len(a))
    j = 0
    for i in range(1, N):
        bit = N >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            a[i], a[j] = a[j], a[i]
    length = 2
    while length <= N:
        wlen = pow(ROOT, (MOD - 1) // length, MOD)
        if invert:
            wlen = pow(wlen, MOD - 2, MOD)
        for i in range(0, N, length):
            w = 1
            for j in range(length // 2):
                u = a[i + j]
                v = (a[i + j + length // 2] * w) % MOD
                a[i + j] = (u + v) % MOD
                a[i + j + length // 2] = (u - v) % MOD
                w = (w * wlen) % MOD
        length <<= 1
    if invert:
        inv_n = pow(N, MOD - 2, MOD)
        a = [(x * inv_n) % MOD for x in a]
    return a


def sl(io, x):
    if isinstance(x, int):
        x = str(x)
    io.sendline(x.encode())


def add_poly(io, idx, deg, coeff):
    sl(io, 1)
    sl(io, idx)
    sl(io, deg)
    for i in range(deg + 1):
        sl(io, coeff if i == 0 else 0)


def mul(io, a, b):
    sl(io, 2)
    sl(io, a)
    sl(io, b)


def show(io, idx):
    sl(io, 4)
    sl(io, idx)


def parse_sections(text):
    sections = []
    marker = re.compile(r"Polynomial at index (\d+) coefficients")
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        m = marker.search(lines[i])
        if not m:
            i += 1
            continue
        nums = []
        i += 1
        while i < len(lines) and not marker.search(lines[i]):
            nums.extend(int(x) for x in re.findall(r"\b\d+\b", lines[i]))
            i += 1
        sections.append((int(m.group(1)), nums))
    return sections


def qword_candidates(lo_mod, hi):
    for k in range(3):
        lo = lo_mod + k * MOD
        if lo <= 0xFFFFFFFF:
            yield (hi << 32) | lo


def main():
    io = process(str(BIN))

    add_poly(io, 0, 15, 1)
    add_poly(io, 2, 16, 1)
    for _ in range(14):
        mul(io, 2, 0)
    add_poly(io, 1, 0, TOP_MUL)
    for idx in range(3, 10):
        add_poly(io, idx, 0, 1)
    mul(io, 0, 253)
    mul(io, 1, 253)

    # Stage the large scanf allocation separately; do not pre-send following
    # commands or stdio may hide them from the program's later raw read().
    show(io, "0" * 4096)
    first = io.recvuntil(b"\n", timeout=2)
    first += io.recv(timeout=0.2) or b""

    mul(io, 253, 3)
    show(io, 3)
    out = first + (io.recvall(timeout=2) or b"")
    text = out.decode("latin-1", errors="replace")
    (HERE / "leak_interactive.stdout").write_text(text)

    sections = parse_sections(text)
    print(f"top_multiplier={TOP_MUL:#x} sections={[(i, len(n)) for i, n in sections]}")
    if not sections:
        return

    idx, coeffs = sections[-1]
    raw = ntt(coeffs[:N], invert=False)
    (HERE / "leak_interactive.raw").write_text("\n".join(f"{i:03d}: {x:08x}" for i, x in enumerate(raw)) + "\n")
    leaks = []
    for i in range(0, len(raw) - 1, 2):
        for q in qword_candidates(raw[i], raw[i + 1]):
            if 0x700000000000 <= q <= 0x7FFFFFFFFFFF:
                leaks.append((i, q))
    print(f"last_index={idx} leak_candidates={[(i, hex(q)) for i, q in leaks[:20]]}")


if __name__ == "__main__":
    main()
