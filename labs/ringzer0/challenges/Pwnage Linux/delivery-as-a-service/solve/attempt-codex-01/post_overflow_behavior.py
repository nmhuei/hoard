#!/usr/bin/env python3
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10235


def rec(sock, seconds=1.0):
    sock.setblocking(False)
    out = b""
    end = time.time() + seconds
    while time.time() < end:
        try:
            d = sock.recv(8192)
            if not d:
                out += b"\n[EOF]\n"
                break
            out += d
            end = time.time() + 0.25
        except BlockingIOError:
            time.sleep(0.02)
    sock.setblocking(True)
    return out


def send(sock, s):
    print(">>>", repr(s), flush=True)
    sock.sendall(s.encode())
    time.sleep(0.05)
    data = rec(sock, 1.0)
    print(data.decode("latin1", "replace"), flush=True)
    return data


with socket.create_connection((HOST, PORT), timeout=5) as s:
    print(rec(s, 1.0).decode("latin1", "replace"), flush=True)
    for i in range(1, 35):
        s.sendall(b"3\n")
        time.sleep(0.03)
        rec(s, 0.3)
        s.sendall(f"{i}\n".encode())
        time.sleep(0.03)
        rec(s, 0.3)
        s.sendall(f"ORD{i}\n".encode())
        time.sleep(0.03)
        rec(s, 0.5)
    print("=== trigger 35 ===")
    send(s, "3\n")
    send(s, "35\n")
    send(s, "AFTER35\n")
    for x in ["\n", "1\n", "4\n", "3\n", "36\n", "PING\n"]:
        send(s, x)
