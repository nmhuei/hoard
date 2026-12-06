#!/usr/bin/env python3
import base64
import socket

HOST = "challenges.ringzer0ctf.com"
PORT = 10232


def query(raw):
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        sock.settimeout(5)
        data = b""
        while b"Please enter your base 64 string:" not in data:
            data += sock.recv(4096)
        sock.sendall(base64.b64encode(raw) + b"\n")
        sock.settimeout(3)
        out = b""
        while True:
            try:
                chunk = sock.recv(8192)
            except socket.timeout:
                break
            if not chunk:
                break
            out += chunk
        return out


def normal(out):
    return b"Thank you for using ringzer0 base64 decoder!" in out


def main():
    cases = []
    for off in range(756, 772):
        cases.append((f"off{off}_nul", b"A" * off + b"\x00"))
        cases.append((f"off{off}_B", b"A" * off + b"B"))
    for name, raw in cases:
        out = query(raw)
        print(f"{name} len={len(raw)} normal={normal(out)} out_len={len(out)} tail={out[-80:].hex()}")


if __name__ == "__main__":
    main()
