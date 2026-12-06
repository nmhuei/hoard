#!/usr/bin/env python3
import os
import re
import socket
import sys
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10109
PASSWORD = b"PassC0d3\n"


def main() -> int:
    nonce = os.environ.get("VERIFY_NONCE", "direct-probe")
    chunks = []
    with socket.create_connection((HOST, PORT), timeout=15) as s:
        s.settimeout(2)
        try:
            chunks.append(s.recv(4096))
        except socket.timeout:
            pass
        s.sendall(PASSWORD)
        deadline = time.time() + 20
        while time.time() < deadline:
            try:
                data = s.recv(4096)
                if not data:
                    break
                chunks.append(data)
            except socket.timeout:
                continue
    text = b"".join(chunks).replace(b"\x00", b"").decode("latin1", "replace").replace("\r", "")
    print(f"NONCE:{nonce}")
    print(text)
    m = re.search(r"FLAG-[A-Za-z0-9_{}\\-]+", text)
    if m:
        print(f"FLAG:{m.group(0)}")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
