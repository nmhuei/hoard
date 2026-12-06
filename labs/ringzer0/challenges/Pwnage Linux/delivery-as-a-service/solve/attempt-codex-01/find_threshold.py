#!/usr/bin/env python3
import socket
import sys
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10235


def recv_until(sock, marker=b"Your option:", timeout=1.0):
    sock.setblocking(False)
    out = b""
    end = time.time() + timeout
    while time.time() < end and marker not in out:
        try:
            data = sock.recv(8192)
            if not data:
                break
            out += data
        except BlockingIOError:
            time.sleep(0.01)
    sock.setblocking(True)
    return out


def send(sock, s):
    sock.sendall(s.encode() if isinstance(s, str) else s)
    time.sleep(0.02)


def update(sock, idx, text):
    send(sock, "3\n")
    if b"Order ID:" not in recv_until(sock, b"Order ID:", 1.0):
        return False, "no id prompt"
    send(sock, f"{idx}\n")
    if b"Order information:" not in recv_until(sock, b"Order information:", 1.0):
        return False, "no info prompt"
    send(sock, text + "\n")
    out = recv_until(sock, b"Your option:", 1.0)
    return b"Your option:" in out, out.decode("latin1", "replace")[-80:]


def trial(n, size=8):
    try:
        with socket.create_connection((HOST, PORT), timeout=5) as s:
            recv_until(s)
            for i in range(1, n + 1):
                ok, why = update(s, i, ("A" * size) + f"{i:04d}")
                if not ok:
                    return False, i, why
            send(s, "1\n")
            v = recv_until(s, b"Your option:", 2.0)
            return (b"Order no:" in v and b"Your option:" in v), n, f"view bytes={len(v)} orders={v.count(b'Order no:')}"
    except Exception as e:
        return False, -1, f"{type(e).__name__}: {e}"


for n in [40, 50, 60, 70, 80, 90, 100, 120, 150, 200]:
    ok, where, why = trial(n)
    print(f"n={n} ok={ok} where={where} {why}", flush=True)
    if not ok:
        break

if len(sys.argv) > 1:
    n = int(sys.argv[1])
    print("detail", trial(n, 64), flush=True)
