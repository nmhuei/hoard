#!/usr/bin/env python3
import base64
import socket

HOST = "challenges.ringzer0ctf.com"
PORT = 10232

WORDS = [
    b"flag",
    b"FLAG",
    b"getflag",
    b"cat flag",
    b"/bin/cat flag",
    b"cat /flag",
    b"cat /home/flag",
    b"cat ./flag",
    b"help",
    b"version",
    b"admin",
    b"debug",
    b"readflag",
    b"show flag",
    b"../../../../flag",
]


def query(decoded):
    line = base64.b64encode(decoded) + b"\n"
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        sock.settimeout(5)
        data = b""
        while b"Please enter your base 64 string:" not in data:
            data += sock.recv(4096)
        sock.sendall(line)
        sock.settimeout(3)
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
    for word in WORDS:
        out = query(word)
        unusual = word not in out or b"FLAG-" in out or b"flag{" in out.lower()
        print(f"word={word!r} out_len={len(out)} unusual={unusual} out={out[:300]!r}")


if __name__ == "__main__":
    main()
