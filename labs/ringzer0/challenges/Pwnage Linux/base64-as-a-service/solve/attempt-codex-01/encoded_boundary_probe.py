#!/usr/bin/env python3
import socket

HOST = "challenges.ringzer0ctf.com"
PORT = 10232


def exchange(line):
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        sock.settimeout(5)
        data = b""
        while b"Please enter your base 64 string:" not in data:
            data += sock.recv(4096)
        sock.sendall(line + b"\n")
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


def main():
    # All lines are syntactically base64-ish; this isolates the encoded line length from decoded length.
    for n in range(1008, 1033):
        line = b"A" * n
        try:
            out = exchange(line)
            nul_count = out.count(b"\x00")
            print(f"encoded_len={n} out_len={len(out)} thank={b'Thank you' in out} nul={nul_count} tail={out[-80:]!r}")
        except Exception as exc:
            print(f"encoded_len={n} error={type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main()
