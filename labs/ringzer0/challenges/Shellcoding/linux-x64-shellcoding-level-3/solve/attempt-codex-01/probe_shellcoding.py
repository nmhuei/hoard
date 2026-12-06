#!/usr/bin/env python3
import os
import pty
import select
import signal
import sys
import time

HOST = "challenges.ringzer0ctf.com"
PORT = "10127"


def read_for(fd, seconds, until=None):
    end = time.time() + seconds
    chunks = []
    while time.time() < end:
        r, _, _ = select.select([fd], [], [], 0.1)
        if not r:
            continue
        try:
            data = os.read(fd, 4096)
        except OSError:
            break
        if not data:
            break
        chunks.append(data)
        blob = b"".join(chunks)
        if until and until in blob:
            break
    return b"".join(chunks)


def interact(user, password, payload=b"\\xcc\n"):
    argv = [
        "ssh",
        "-o", "StrictHostKeyChecking=no",
        "-o", "UserKnownHostsFile=/dev/null",
        "-o", "PreferredAuthentications=password",
        "-o", "PubkeyAuthentication=no",
        "-p", PORT,
        f"{user}@{HOST}",
    ]
    pid, fd = pty.fork()
    if pid == 0:
        os.execvp(argv[0], argv)
    try:
        out = read_for(fd, 8, b"assword")
        print(out.decode("latin-1", errors="replace"), end="")
        os.write(fd, (password + "\n").encode())
        out = read_for(fd, 8, b"shellcode>")
        print(out.decode("latin-1", errors="replace"), end="")
        if b"shellcode>" in out:
            os.write(fd, payload)
            out = read_for(fd, 5)
            print(out.decode("latin-1", errors="replace"), end="")
    finally:
        try:
            os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            pass


if __name__ == "__main__":
    interact(sys.argv[1], sys.argv[2])
