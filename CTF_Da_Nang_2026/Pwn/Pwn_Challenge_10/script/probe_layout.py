#!/usr/bin/env python3
"""Allocate one entry and inspect the bytes exposed by the service."""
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
    for line in (b"1", b"2", b"0", b"128", b"test", b"6", b"0"):
        send(io, line)
