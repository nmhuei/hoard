#!/usr/bin/env python3
import base64
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10234


def recv_some(sock, timeout=1.0):
    sock.settimeout(timeout)
    chunks = []
    while True:
        try:
            data = sock.recv(8192)
        except socket.timeout:
            break
        if not data:
            break
        chunks.append(data)
        if len(data) < 8192:
            time.sleep(0.05)
    return b"".join(chunks)


def one(payload=None, raw=False, timeout=2.0):
    with socket.create_connection((HOST, PORT), timeout=8) as sock:
        banner = recv_some(sock, timeout=timeout)
        reply = b""
        if payload is not None:
            if raw:
                wire = payload
            else:
                wire = base64.b64encode(payload)
            sock.sendall(wire + b"\n")
            reply = recv_some(sock, timeout=timeout)
        return banner, reply


def show(label, payload=None, raw=False):
    print(f"=== {label} ===")
    try:
        banner, reply = one(payload, raw=raw)
        print(f"banner={banner!r}")
        print(f"reply={reply!r}")
    except Exception as exc:
        print(f"error={type(exc).__name__}: {exc}")


def main():
    show("banner-only")
    show("empty", b"")
    show("hello", b"hello")
    show("id", b"id")
    show("format", b"%p.%p.%p.%p.%p.%p.%p.%p")
    show("raw-invalid", b"@@@@", raw=True)
    for n in [16, 32, 64, 80, 96, 112, 128, 144, 160, 192, 224, 256, 320, 384, 448, 512, 768, 1024, 1536, 2048, 4096]:
        label = f"len-{n}"
        try:
            banner, reply = one(b"A" * n, timeout=1.0)
            tail = reply[-120:].replace(b"\n", b"\\n")
            print(f"{label}: banner_len={len(banner)} reply_len={len(reply)} thank={b'Thank' in reply} tail={tail!r}")
        except Exception as exc:
            print(f"{label}: error={type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main()
