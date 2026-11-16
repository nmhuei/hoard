#!/usr/bin/env python3
"""Measure heap ordering when the entry precedes the sink."""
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
    io.sendall(line + b"\n")
    out = recv_quiet(io)
    print(f">>> {line!r}\n{out.decode(errors='replace')}", end="")


with socket.create_connection(("172.31.102.101", 10194), timeout=10) as io:
    print(recv_quiet(io).decode(errors="replace"), end="")
    for line in (b"2", b"0", b"512", b"before-sink", b"1"):
        send(io, line)
