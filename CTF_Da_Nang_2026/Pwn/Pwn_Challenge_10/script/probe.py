#!/usr/bin/env python3
"""Capture menu responses for harmless LogChute operations."""
import socket


def recv_quiet(io):
    io.settimeout(0.2)
    out = b""
    while True:
        try:
            block = io.recv(4096)
        except TimeoutError:
            return out
        if not block:
            return out
        out += block


with socket.create_connection(("172.31.102.101", 10194), timeout=10) as io:
    print(recv_quiet(io).decode(errors="replace"), end="")
    for command in (b"1\n", b"2\n", b"7\n"):
        print(f">>> {command!r}")
        io.sendall(command)
        print(recv_quiet(io).decode(errors="replace"), end="")
