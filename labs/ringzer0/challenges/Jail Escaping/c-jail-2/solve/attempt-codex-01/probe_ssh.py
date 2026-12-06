#!/usr/bin/env python3
import socket
import sys

host = "challenges.ringzer0ctf.com"
port = 10229

sock = socket.create_connection((host, port), timeout=10)
sock.settimeout(10)
try:
    banner = sock.recv(4096)
finally:
    sock.close()

sys.stdout.write(banner.decode("utf-8", "replace"))
