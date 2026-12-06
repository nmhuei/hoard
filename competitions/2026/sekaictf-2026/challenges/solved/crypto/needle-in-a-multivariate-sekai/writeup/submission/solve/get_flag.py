#!/usr/bin/env python3
"""Send the locally verified forged signature to the challenge service."""
import socket
from pathlib import Path

HOST = "needle-in-a-multivariate-sekai.chals.sekai.team"
PORT = 1337


def recv_some(sock):
    chunks = []
    while True:
        try:
            chunk = sock.recv(4096)
        except TimeoutError:
            break
        if not chunk:
            break
        chunks.append(chunk)
        if len(chunk) < 4096:
            break
    return b"".join(chunks)


def main():
    signature = Path(__file__).with_name("forged_signature.txt").read_text().strip()
    with socket.create_connection((HOST, PORT), timeout=20) as sock:
        sock.settimeout(20)
        out = recv_some(sock)
        sock.sendall(signature.encode() + b"\n")
        while True:
            chunk = recv_some(sock)
            if not chunk:
                break
            out += chunk
    text = out.decode(errors="replace")
    print(text, end="" if text.endswith("\n") else "\n")
    if "SEKAI{" not in text:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
