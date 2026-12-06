#!/usr/bin/env python3
from pwn import *

context.binary = exe = ELF("/work/solve/attempt-codex-01/extracted/polys", checksec=False)
ld = "/work/solve/attempt-codex-01/extracted/ld-linux-x86-64.so.2"
libc_path = "/work/solve/attempt-codex-01/extracted/libc.so.6"

def start():
    return process([ld, "--library-path", "/work/solve/attempt-codex-01/extracted", exe.path])

def line(x):
    return str(x).encode()

def add_poly(io, idx, coeffs):
    io.sendline(b"1")
    io.sendline(line(idx))
    io.sendline(line(len(coeffs) - 1))
    for c in coeffs:
        io.sendline(line(c))

def mul(io, a, b):
    io.sendline(b"2")
    io.sendline(line(a))
    io.sendline(line(b))

def add(io, a, b, out):
    io.sendline(b"3")
    io.sendline(line(a))
    io.sendline(line(b))
    io.sendline(line(out))

def show(io, idx):
    io.sendline(b"4")
    io.sendline(line(idx))
    return io.recvline(timeout=1), io.recvline(timeout=1)

io = start()
add_poly(io, 0, [1,2,3])
print("show0", show(io, 0))
mul(io, 0, 300)  # b is truncated to uint8 in multiply
print("show44", show(io, 44))
print("show300?", show(io, 300))
io.sendline(b"5")
print(io.recvall(timeout=1))
