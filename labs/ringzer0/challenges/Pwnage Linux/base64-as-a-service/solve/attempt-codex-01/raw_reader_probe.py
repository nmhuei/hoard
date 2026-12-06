#!/usr/bin/env python3
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10232


def query(raw):
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        sock.settimeout(5)
        data = b""
        while b"Please enter your base 64 string:" not in data:
            data += sock.recv(4096)
        sock.sendall(raw)
        time.sleep(0.2)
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


def main():
    cases = {
        "1020A_newline": b"A" * 1020 + b"\n",
        "1024A_newline": b"A" * 1024 + b"\n",
        "2048A_newline": b"A" * 2048 + b"\n",
        "early_nul_then_2048": b"SGVsbG8=\x00" + b"A" * 2048 + b"\n",
        "early_newline_then_more": b"SGVsbG8=\n" + b"A" * 2048 + b"\n",
    }
    for name, raw in cases.items():
        out = query(raw)
        print(f"{name} sent={len(raw)} out_len={len(out)} thank={b'Thank you' in out} tail={out[-160:]!r}")


if __name__ == "__main__":
    main()
