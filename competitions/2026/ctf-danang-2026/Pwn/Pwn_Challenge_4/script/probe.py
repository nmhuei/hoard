#!/usr/bin/env python3
import socket, time

HOST = "172.31.102.101"
PORT = 10150

def recv_all(s, delay=0.15):
    s.settimeout(delay)
    data = b""
    while True:
        try:
            c = s.recv(4096)
        except socket.timeout:
            break
        if not c:
            break
        data += c
    return data

def run(inputs):
    with socket.create_connection((HOST, PORT), timeout=5) as s:
        s.settimeout(1)
        out = recv_all(s, 0.3)
        for x in inputs:
            s.sendall(x + b"\n")
            time.sleep(0.2)
            out += recv_all(s, 0.3)
        return out

cases = [
    [],
    [b"1"],
    [b"2"],
    [b"1", b"test"],
    [b"2", b"admin"],
    [b"2", b"password"],
]

for c in cases:
    print("="*80)
    print("case", c)
    try:
        print(run(c).decode(errors="replace"))
    except Exception as e:
        print(type(e).__name__, e)
