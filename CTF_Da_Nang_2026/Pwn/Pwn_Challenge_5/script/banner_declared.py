#!/usr/bin/env python3
"""Read the banner on Pwn Challenge 5's declared endpoint."""
import socket

with socket.create_connection(("172.31.102.101", 10065), timeout=10) as io:
    io.settimeout(1)
    data = b""
    try:
        while True:
            block = io.recv(4096)
            if not block:
                break
            data += block
    except TimeoutError:
        pass
    print(data.decode(errors="replace"), end="")
