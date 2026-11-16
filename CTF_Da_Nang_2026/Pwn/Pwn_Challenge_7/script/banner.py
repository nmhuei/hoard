#!/usr/bin/env python3
"""Read the initial prompt from the supplied Challenge 7 instance."""
import socket

with socket.create_connection(("172.31.102.101", 10172), timeout=10) as io:
    io.settimeout(1)
    out = b""
    try:
        while True:
            out += io.recv(4096)
    except TimeoutError:
        pass
    print(out.decode(errors="replace"), end="")
