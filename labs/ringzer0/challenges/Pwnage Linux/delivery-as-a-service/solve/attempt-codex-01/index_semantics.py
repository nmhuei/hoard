#!/usr/bin/env python3
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10235


def recv_until(sock, marker=b"Your option:", timeout=2.0):
    sock.setblocking(False)
    end = time.time() + timeout
    out = b""
    while marker not in out and time.time() < end:
        try:
            data = sock.recv(8192)
            if not data:
                break
            out += data
        except BlockingIOError:
            time.sleep(0.02)
    sock.setblocking(True)
    return out


def send(sock, line):
    if isinstance(line, str):
        line = line.encode()
    sock.sendall(line)
    time.sleep(0.08)


def add(sock, text):
    send(sock, "2\n")
    recv_until(sock, b"order information:")
    send(sock, text + "\n")
    return recv_until(sock)


def update(sock, idx, text):
    send(sock, "3\n")
    recv_until(sock, b"Order ID:")
    send(sock, str(idx) + "\n")
    recv_until(sock, b"Order information:")
    send(sock, text + "\n")
    return recv_until(sock)


def view(sock):
    send(sock, "1\n")
    return recv_until(sock).decode("latin1", "replace")


with socket.create_connection((HOST, PORT), timeout=5) as s:
    print(recv_until(s).decode("latin1", "replace"))
    print(add(s, "ONE").decode("latin1", "replace"))
    print(add(s, "TWO").decode("latin1", "replace"))
    print("VIEW after add")
    print(view(s))
    for idx in [-3, -2, -1, 0, 1, 2, 3, 10]:
        print(f"UPDATE {idx}")
        try:
            out = update(s, idx, f"IDX{idx}")
            print(out.decode("latin1", "replace"))
            print(view(s))
        except Exception as e:
            print("ERROR", idx, type(e).__name__, e)
            break
