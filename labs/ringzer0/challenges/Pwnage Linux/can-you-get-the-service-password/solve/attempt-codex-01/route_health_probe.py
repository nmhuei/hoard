#!/usr/bin/env python3
import socket
import sys
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10109


for family, socktype, proto, canon, sockaddr in socket.getaddrinfo(HOST, PORT, 0, socket.SOCK_STREAM):
    try:
        with socket.socket(family, socktype, proto) as s:
            s.settimeout(8)
            started = time.time()
            s.connect(sockaddr)
            try:
                data = s.recv(256)
            except socket.timeout:
                data = b""
            print(f"{sockaddr!r} connected in {time.time()-started:.2f}s recv_len={len(data)} repr={data[:80]!r}")
    except Exception as e:
        print(f"{sockaddr!r} error {type(e).__name__}: {e}")
