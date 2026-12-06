#!/usr/bin/env python3
import select
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10181

def recv_for(s, seconds=2.0):
    out = b""
    end = time.time() + seconds
    closed = False
    while time.time() < end:
        r, _, _ = select.select([s], [], [], 0.15)
        if not r:
            continue
        data = s.recv(4096)
        if not data:
            closed = True
            break
        out += data
    return out, closed

for n in range(41, 49):
    with socket.create_connection((HOST, PORT), timeout=8) as s:
        banner, closed = recv_for(s, 5)
        s.sendall(b"A" * n + b"\n")
        out, closed = recv_for(s, 3)
        print(f"n={n} banner_len={len(banner)} out={out!r} closed={closed}", flush=True)
    time.sleep(2.0)
