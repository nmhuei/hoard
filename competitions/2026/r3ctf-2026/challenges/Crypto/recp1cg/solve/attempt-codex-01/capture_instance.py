#!/usr/bin/env python3
from __future__ import annotations

import socket
import sys


def main():
    host = sys.argv[1]
    port = int(sys.argv[2])
    with socket.create_connection((host, port), timeout=10) as s:
        s.settimeout(10)
        chunks = []
        while b"# submit P0.x" not in b"".join(chunks):
            data = s.recv(4096)
            if not data:
                break
            chunks.append(data)
        sys.stdout.buffer.write(b"".join(chunks))


if __name__ == "__main__":
    main()
