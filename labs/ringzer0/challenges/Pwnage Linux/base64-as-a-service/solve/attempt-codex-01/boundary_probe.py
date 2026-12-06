#!/usr/bin/env python3
import base64
import socket

HOST = "challenges.ringzer0ctf.com"
PORT = 10232


def exchange(raw):
    payload = base64.b64encode(raw) + b"\n"
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        sock.settimeout(5)
        data = b""
        while b"Please enter your base 64 string:" not in data:
            data += sock.recv(4096)
        sock.sendall(payload)
        sock.settimeout(1)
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


def classify(n, byte=b"A"):
    out = exchange(byte * n)
    clean = b"Thank you for using" in out
    echoed = out.count(byte)
    return clean, len(out), echoed, out[-100:].replace(b"\n", b"\\n")


def main():
    print("decoded-length boundary")
    lo, hi = 600, 800
    for n in range(lo, hi + 1, 8):
        clean, out_len, echoed, tail = classify(n)
        print(f"n={n:3d} clean={clean} out_len={out_len:4d} echoed={echoed:4d} tail={tail!r}")
    print("cyclic-marker slices")
    alphabet = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    for n in [700, 720, 736, 744, 752, 760, 768, 776]:
        raw = bytes(alphabet[i % len(alphabet)] for i in range(n))
        out = exchange(raw)
        print(f"n={n} out_len={len(out)} thank={b'Thank you' in out} tail={out[-160:]!r}")


if __name__ == "__main__":
    main()
