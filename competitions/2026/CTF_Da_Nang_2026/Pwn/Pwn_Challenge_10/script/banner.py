#!/usr/bin/env python3
"""Read the initial output from the supplied challenge instance."""
import socket

with socket.create_connection(("172.31.102.101", 10194), timeout=10) as io:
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
