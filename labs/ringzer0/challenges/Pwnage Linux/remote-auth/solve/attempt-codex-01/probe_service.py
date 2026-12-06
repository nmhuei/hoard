#!/usr/bin/env python3
import socket
import sys
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10181

payloads = [
    b"",
    b"\n",
    b"test\n",
    b"admin\n",
    b"admin\npassword\n",
    b"A" * 64 + b"\n",
    b"%x.%x.%x.%x\n",
]

def recv_some(sock, timeout=1.0):
    sock.settimeout(timeout)
    chunks = []
    while True:
        try:
            data = sock.recv(4096)
        except socket.timeout:
            break
        if not data:
            break
        chunks.append(data)
        if len(data) < 4096:
            time.sleep(0.05)
    return b"".join(chunks)

for i, payload in enumerate(payloads):
    print(f"=== probe {i} payload={payload!r} ===")
    try:
        with socket.create_connection((HOST, PORT), timeout=5) as s:
            banner = recv_some(s)
            print("banner:", repr(banner))
            if payload:
                s.sendall(payload)
                print("reply:", repr(recv_some(s)))
            else:
                print("reply:", repr(recv_some(s)))
    except Exception as exc:
        print("ERROR:", repr(exc), file=sys.stderr)
