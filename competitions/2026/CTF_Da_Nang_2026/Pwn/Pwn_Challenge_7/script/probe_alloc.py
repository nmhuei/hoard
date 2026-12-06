#!/usr/bin/env python3
"""Map allocation and write prompts using a small, harmless entry."""
import socket


def recv_quiet(io):
    io.settimeout(0.2)
    data = b""
    while True:
        try:
            block = io.recv(4096)
        except TimeoutError:
            return data
        if not block:
            return data
        data += block


def send(io, data):
    io.sendall(data)
    print(f">>> {data!r}\n{recv_quiet(io).decode(errors='replace')}", end="")


with socket.create_connection(("172.31.102.101", 10172), timeout=10) as io:
    print(recv_quiet(io).decode(errors="replace"), end="")
    for data in (b"alloc 0 32\n", b"write 0\n", b"4\n", b"ABCD", b"status\n"):
        send(io, data)
