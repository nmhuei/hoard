#!/usr/bin/env python3
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10235


def recv_until(sock, marker=b"Your option:", timeout=2.0):
    sock.setblocking(False)
    out = b""
    end = time.time() + timeout
    while time.time() < end and marker not in out:
        try:
            data = sock.recv(16384)
            if not data:
                break
            out += data
        except BlockingIOError:
            time.sleep(0.01)
    sock.setblocking(True)
    return out


def send(sock, s):
    sock.sendall(s.encode() if isinstance(s, str) else s)
    time.sleep(0.03)


def add_and_view(n):
    payload = "A" * n
    try:
        with socket.create_connection((HOST, PORT), timeout=5) as s:
            recv_until(s)
            send(s, "2\n")
            recv_until(s, b"order information:")
            send(s, payload + "\n")
            add_out = recv_until(s)
            send(s, "1\n")
            view = recv_until(s, b"Your option:", 2.0)
            return True, add_out.decode("latin1", "replace")[-80:], view.count(b"A"), len(view), view[-120:].decode("latin1", "replace")
    except Exception as e:
        return False, type(e).__name__, str(e), 0, ""


for n in [1, 8, 15, 16, 31, 32, 33, 63, 64, 65, 80, 100, 128, 160, 256, 512, 1024]:
    print(n, add_and_view(n), flush=True)
