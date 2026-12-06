#!/usr/bin/env python3
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10232


def recv(sock, timeout=1.0):
    sock.settimeout(timeout)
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
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        banner = recv(sock, 2)
        print("banner", len(banner), banner[-80:].replace(b"\n", b"\\n"))
        sock.sendall(b"A" * 1024)
        time.sleep(0.5)
        first = recv(sock, 1)
        print("after1024", len(first), first.replace(b"\n", b"\\n"))
        for marker, data in [
            ("newline", b"\n"),
            ("hello", b"SGVsbG8=\n"),
            ("nul", b"\x00"),
            ("more", b"B" * 64 + b"\n"),
        ]:
            try:
                sock.sendall(data)
                time.sleep(0.5)
                out = recv(sock, 1)
                print(marker, len(out), out[:200].replace(b"\n", b"\\n"))
            except Exception as exc:
                print(marker, "send_error", type(exc).__name__, exc)
                break


if __name__ == "__main__":
    main()
