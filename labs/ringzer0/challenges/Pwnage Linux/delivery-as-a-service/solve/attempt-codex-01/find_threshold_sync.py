#!/usr/bin/env python3
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10235


def recv_until(sock, marker, timeout=4.0):
    sock.setblocking(False)
    out = b""
    end = time.time() + timeout
    while time.time() < end and marker not in out:
        try:
            d = sock.recv(65536)
            if not d:
                return out + b"[EOF]"
            out += d
        except BlockingIOError:
            time.sleep(0.005)
    sock.setblocking(True)
    return out


def update(sock, idx):
    sock.sendall(b"3\n")
    a = recv_until(sock, b"Order ID:")
    if b"Order ID:" not in a:
        return False, a[-100:]
    sock.sendall(str(idx).encode() + b"\n")
    b = recv_until(sock, b"Order information:")
    if b"Order information:" not in b:
        return False, b[-100:]
    sock.sendall(f"X{idx:04d}\n".encode())
    c = recv_until(sock, b"Your option:")
    return b"Your option:" in c, c[-100:]


def trial(n):
    with socket.create_connection((HOST, PORT), timeout=5) as s:
        recv_until(s, b"Your option:")
        for i in range(1, n + 1):
            ok, tail = update(s, i)
            if not ok:
                return False, i, tail.decode("latin1", "replace")
        s.sendall(b"1\n")
        v = recv_until(s, b"Your option:", timeout=8.0)
        return b"Your option:" in v, n, f"bytes={len(v)} orders={v.count(b'Order no:')} eof={b'[EOF]' in v}"


for n in [40, 60, 80, 100, 120, 150, 200, 300]:
    print(n, trial(n), flush=True)
