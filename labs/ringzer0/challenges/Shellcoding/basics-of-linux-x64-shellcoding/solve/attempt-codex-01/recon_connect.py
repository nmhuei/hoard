#!/usr/bin/env python3
import os
import pty
import select
import signal
import time

HOST = "challenges.ringzer0ctf.com"
PORT = "10127"
USER = "level1"
PASSWORD = "50g8O1R0C42nP7N"


def read_for(fd, seconds):
    end = time.time() + seconds
    chunks = []
    while time.time() < end:
        r, _, _ = select.select([fd], [], [], 0.2)
        if not r:
            continue
        try:
            data = os.read(fd, 4096)
        except OSError:
            break
        if not data:
            break
        chunks.append(data)
    return b"".join(chunks)


argv = [
    "ssh",
    "-o", "StrictHostKeyChecking=no",
    "-o", "UserKnownHostsFile=/dev/null",
    "-o", "PreferredAuthentications=password",
    "-o", "PubkeyAuthentication=no",
    "-p", PORT,
    f"{USER}@{HOST}",
]

pid, fd = pty.fork()
if pid == 0:
    os.execvp(argv[0], argv)

try:
    initial = read_for(fd, 8)
    print("=== before password ===")
    print(repr(initial))
    if b"assword" not in initial:
        raise SystemExit("did not see password prompt")
    os.write(fd, (PASSWORD + "\n").encode())
    after_login = read_for(fd, 8)
    print("=== after login ===")
    print(repr(after_login))
    os.write(fd, b"\n")
    after_newline = read_for(fd, 3)
    print("=== after newline ===")
    print(repr(after_newline))
finally:
    try:
        os.kill(pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
