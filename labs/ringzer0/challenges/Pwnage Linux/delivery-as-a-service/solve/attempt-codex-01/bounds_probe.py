#!/usr/bin/env python3
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10235


def recv_until(sock, marker=b"Your option:", timeout=1.5):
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
            time.sleep(0.02)
    sock.setblocking(True)
    return out


def send(sock, s):
    if isinstance(s, str):
        s = s.encode()
    sock.sendall(s)
    time.sleep(0.03)


def update(sock, idx, text):
    send(sock, "3\n")
    recv_until(sock, b"Order ID:")
    send(sock, f"{idx}\n")
    recv_until(sock, b"Order information:")
    send(sock, text + "\n")
    return recv_until(sock)


def view(sock):
    send(sock, "1\n")
    return recv_until(sock).decode("latin1", "replace")


def count_orders(view_text):
    return view_text.count("Order no:")


with socket.create_connection((HOST, PORT), timeout=5) as s:
    recv_until(s)
    print("sequential update creation")
    for idx in range(1, 35):
        try:
            update(s, idx, f"S{idx:02d}")
            vt = view(s)
            print(idx, count_orders(vt), "last lines:", "\\n".join(vt.splitlines()[-8:]))
        except Exception as e:
            print("ERR", idx, type(e).__name__, e)
            break

for idx in [50, 100, 256, 512, 1024, 4096, 65535, 2147483647, -2147483648]:
    with socket.create_connection((HOST, PORT), timeout=5) as s:
        recv_until(s)
        print("single", idx)
        try:
            out = update(s, idx, "X")
            print(out.decode("latin1", "replace")[-120:])
            print("alive view count", count_orders(view(s)))
        except Exception as e:
            print("ERR", type(e).__name__, e)
