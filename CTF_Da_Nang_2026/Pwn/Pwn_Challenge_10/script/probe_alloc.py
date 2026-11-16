#!/usr/bin/env python3
"""Map the allocation and inspection dialogue with a small entry."""
import socket


def recv_quiet(io):
    io.settimeout(0.2)
    out = b""
    while True:
        try:
            out += io.recv(4096)
        except TimeoutError:
            return out


def send(io, line):
    print(f">>> {line!r}")
    io.sendall(line + b"\n")
    print(recv_quiet(io).decode(errors="replace"), end="")


with socket.create_connection(("172.31.102.101", 10194), timeout=10) as io:
    print(recv_quiet(io).decode(errors="replace"), end="")
    send(io, b"1")
    send(io, b"2")
    send(io, b"0")
    send(io, b"32")
    send(io, b"6")
    send(io, b"0")
