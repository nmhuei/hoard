#!/usr/bin/env python3
import argparse
import select
import sys
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10228
USER = "level1"
PASSWORD = "level1"


def read_for(chan, seconds=1.0):
    end = time.time() + seconds
    out = b""
    while time.time() < end:
        r, _, _ = select.select([chan], [], [], 0.1)
        if chan in r and chan.recv_ready():
            chunk = chan.recv(4096)
            if not chunk:
                break
            out += chunk
            end = time.time() + 0.25
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cmd", action="append", default=[])
    args = parser.parse_args()

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        HOST,
        port=PORT,
        username=USER,
        password=PASSWORD,
        look_for_keys=False,
        allow_agent=False,
        timeout=15,
        banner_timeout=15,
        auth_timeout=15,
    )
    chan = client.invoke_shell(width=160, height=40)
    sys.stdout.buffer.write(read_for(chan, 1.5))
    cmds = args.cmd or [
        "id",
        "pwd",
        "ls",
        "ls -la",
        "help",
        "?",
        "echo test",
        "env",
        "cat flag",
        "cat /home/level2/flag",
        "exit",
    ]
    for cmd in cmds:
        marker = f"---CMD {cmd}---\n".encode()
        sys.stdout.buffer.write(marker)
        chan.send(cmd + "\n")
        sys.stdout.buffer.write(read_for(chan, 1.0))
    chan.close()
    client.close()


if __name__ == "__main__":
    main()
