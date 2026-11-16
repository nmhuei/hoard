#!/usr/bin/env python3
"""Map the unchecked-write dialogue with a four-byte harmless payload."""
import socket


def recv_quiet(io):
    io.settimeout(0.2)
    out = b""
    while True:
        try:
            out += io.recv(4096)
        except TimeoutError:
            return out


def send(io, data):
    io.sendall(data)
    out = recv_quiet(io)
    print(f">>> {data!r}\n{out.decode(errors='replace')}", end="")


with socket.create_connection(("172.31.102.101", 10194), timeout=10) as io:
    print(recv_quiet(io).decode(errors="replace"), end="")
    for data in (b"2\n", b"0\n", b"32\n", b"test\n", b"3\n", b"0\n", b"4\n", b"ABCD", b"6\n", b"0\n", b"32\n"):
        send(io, data)
