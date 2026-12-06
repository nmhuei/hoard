#!/usr/bin/env python3
import socket
import sys
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10235


def recv_some(sock, seconds=1.0):
    sock.setblocking(False)
    end = time.time() + seconds
    chunks = []
    while time.time() < end:
        try:
            data = sock.recv(4096)
            if data:
                chunks.append(data)
                end = time.time() + 0.4
            else:
                break
        except BlockingIOError:
            time.sleep(0.05)
    sock.setblocking(True)
    return b"".join(chunks)


def one(payloads):
    with socket.create_connection((HOST, PORT), timeout=5) as s:
        banner = recv_some(s, 1.5)
        transcript = [b"<<< " + banner]
        for p in payloads:
            if isinstance(p, str):
                p = p.encode()
            transcript.append(b">>> " + p)
            s.sendall(p)
            time.sleep(0.2)
            transcript.append(b"<<< " + recv_some(s, 1.0))
        return b"\n".join(transcript)


tests = [
    [],
    ["\n"],
    ["help\n"],
    ["test\n"],
    ["0\n"],
    ["1\n"],
    ["AAAA\n"],
]

for i, payloads in enumerate(tests):
    print(f"===== test {i}: {payloads!r} =====")
    try:
        sys.stdout.buffer.write(one(payloads))
        print()
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {e}")
