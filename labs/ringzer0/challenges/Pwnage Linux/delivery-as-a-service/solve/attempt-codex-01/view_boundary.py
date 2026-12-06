#!/usr/bin/env python3
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10235


def rec(sock, marker=None, timeout=3.0):
    sock.setblocking(False)
    out = b""
    end = time.time() + timeout
    while time.time() < end and (marker is None or marker not in out):
        try:
            d = sock.recv(65536)
            if not d:
                return out + b"[EOF]"
            out += d
            if marker is None:
                end = time.time() + 0.2
        except BlockingIOError:
            time.sleep(0.003)
    sock.setblocking(True)
    return out


def update(sock, idx, data):
    sock.sendall(b"3\n")
    if b"Order ID:" not in rec(sock, b"Order ID:"):
        return False
    sock.sendall(str(idx).encode() + b"\n")
    if b"Order information:" not in rec(sock, b"Order information:"):
        return False
    sock.sendall(data + b"\n")
    return b"Your option:" in rec(sock, b"Your option:")


def trial(n):
    with socket.create_connection((HOST, PORT), timeout=5) as s:
        rec(s, b"Your option:")
        for i in range(1, n + 1):
            if not update(s, i, f"B{i:03d}".encode()):
                print("update failed", n, i)
                return
        s.sendall(b"1\n")
        out = rec(s, b"Your option:", 10.0)
        print(f"===== n={n} bytes={len(out)} orders={out.count(b'Order no:')} eof={b'[EOF]' in out} =====")
        text = out.decode("latin1", "replace")
        start = text.find("Order no: 95")
        print(text[start if start >= 0 else max(0, len(text)-3000):])


for n in [98, 99, 100, 101]:
    trial(n)
