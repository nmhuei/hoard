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
        sock.settimeout(4)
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
        "nul0_len766": b"\x00" + b"C" * 765,
        "nul1_len766": b"C" + b"\x00" + b"C" * 764,
        "nul100_len900": b"C" * 100 + b"\x00" + b"D" * 799,
        "newline_len766": b"\n" + b"C" * 765,
        "short_nul_control": b"\x00" + b"C" * 100,
    }
    for name, raw in cases.items():
        out = query(raw)
        print(f"{name} raw_len={len(raw)} out_len={len(out)} thank={b'Thank you' in out} out={out[:220]!r} tail={out[-100:]!r}")


if __name__ == "__main__":
    main()
