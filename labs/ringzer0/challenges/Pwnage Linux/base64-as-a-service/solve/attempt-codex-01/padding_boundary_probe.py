#!/usr/bin/env python3
import base64
import socket

HOST = "challenges.ringzer0ctf.com"
PORT = 10232


def send_raw(raw, timeout=3):
    line = base64.b64encode(raw) + b"\n"
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        sock.settimeout(5)
        data = b""
        while b"Please enter your base 64 string:" not in data:
            data += sock.recv(4096)
        sock.sendall(line)
        sock.settimeout(timeout)
        out = b""
        while True:
            try:
                chunk = sock.recv(8192)
            except socket.timeout:
                break
            if not chunk:
                break
            out += chunk
        return line.rstrip(b"\n"), out


def main():
    for n in range(758, 769):
        line, out = send_raw(b"B" * n)
        print(f"decoded={n} encoded={len(line)} out_len={len(out)} thank={b'Thank you' in out} b_count={out.count(b'B')} tail={out[-100:]!r}")
    raw = bytes((i % 255) + 1 for i in range(768))
    line, out = send_raw(raw, timeout=5)
    print(f"nonzero768 encoded={len(line)} out_len={len(out)} thank={b'Thank you' in out} head={out[:80]!r} tail={out[-160:]!r}")


if __name__ == "__main__":
    main()
