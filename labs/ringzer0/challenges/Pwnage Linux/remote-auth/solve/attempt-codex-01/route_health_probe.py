#!/usr/bin/env python3
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10181

for i in range(3):
    t0 = time.time()
    try:
        with socket.create_connection((HOST, PORT), timeout=8) as s:
            s.settimeout(6)
            try:
                data = s.recv(4096)
            except socket.timeout:
                data = b"<timeout>"
            print(f"attempt={i} connect_ms={(time.time()-t0)*1000:.1f} recv_len={len(data)} data={data!r}")
    except Exception as exc:
        print(f"attempt={i} error={exc!r}")
    time.sleep(5)
