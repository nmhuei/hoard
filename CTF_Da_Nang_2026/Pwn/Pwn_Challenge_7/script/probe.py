#!/usr/bin/env python3
"""Capture baseline status and admin behavior in separate menu requests."""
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


with socket.create_connection(("172.31.102.101", 10172), timeout=10) as io:
    print(recv_quiet(io).decode(errors="replace"), end="")
    for command in (b"status\n", b"quit\n"):
        print(f">>> {command!r}")
        io.sendall(command)
        print(recv_quiet(io).decode(errors="replace"), end="")
