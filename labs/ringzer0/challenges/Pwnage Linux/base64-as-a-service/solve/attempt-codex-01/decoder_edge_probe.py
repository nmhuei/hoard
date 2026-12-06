#!/usr/bin/env python3
import socket

HOST = "challenges.ringzer0ctf.com"
PORT = 10232


def once(raw):
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        sock.settimeout(5)
        data = b""
        while b"Please enter your base 64 string:" not in data:
            data += sock.recv(4096)
        sock.sendall(raw + b"\n")
        sock.settimeout(2)
        out = b""
        while True:
            try:
                chunk = sock.recv(4096)
            except socket.timeout:
                break
            if not chunk:
                break
            out += chunk
        return out


def main():
    probes = [
        b"====",
        b"AAAA",
        b"////",
        b"++++",
        b"!!!!",
        b"\xff\xff\xff\xff",
        b"SGVsbG8=\x00QUJD",
        b"SGVsbG8=\nQUJD",
        b"AA==AA==",
        b"A===A===",
        b"AAAA" * 255,
        b"!!!!" * 255,
        bytes(range(1, 255))[:252],
    ]
    for p in probes:
        out = once(p)
        safe = out[:200].replace(b"\n", b"\\n")
        print(f"in_len={len(p)} prefix={p[:16]!r} out_len={len(out)} thank={b'Thank you' in out} out={safe!r} tail={out[-80:]!r}")


if __name__ == "__main__":
    main()
