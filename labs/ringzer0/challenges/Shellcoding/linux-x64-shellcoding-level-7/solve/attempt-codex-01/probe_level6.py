#!/usr/bin/env python3
import os
import time

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10127
USER = "level6"
PASSWORD = os.environ.get("LEVEL6_PREREQ_PASSWORD", "FLAG-5ieX3wF1IQ1nZR3X7813I56AZw")


def read_for(chan, needle: bytes | None = None, seconds: float = 6.0) -> bytes:
    out = b""
    deadline = time.time() + seconds
    while time.time() < deadline:
        if chan.recv_ready():
            chunk = chan.recv(4096)
            if not chunk:
                break
            out += chunk
            if needle and needle in out:
                break
        else:
            time.sleep(0.05)
    return out


def main() -> None:
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        HOST,
        PORT,
        USER,
        PASSWORD,
        look_for_keys=False,
        allow_agent=False,
        timeout=8,
        banner_timeout=8,
        auth_timeout=8,
    )
    chan = client.invoke_shell(width=120, height=40)
    chan.settimeout(0.0)
    banner = read_for(chan, b"shellcode>", 8.0)
    print("===BANNER===")
    print(banner.decode("latin-1", errors="replace"))
    client.close()


if __name__ == "__main__":
    main()
