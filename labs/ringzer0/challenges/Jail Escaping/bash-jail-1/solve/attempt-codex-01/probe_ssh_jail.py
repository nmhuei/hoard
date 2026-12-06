#!/usr/bin/env python3
import sys
import time

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10218
USER = "level1"
PASSWORD = "level1"

COMMANDS = [
    "id",
    "pwd",
    "echo $0",
    "echo $SHELL",
    "help",
    "compgen -c | head",
    "ls",
    "ls -la",
    "/bin/ls",
    "cat flag",
    "/bin/cat flag",
    "echo *",
    "printf x",
    "sh",
    "bash",
    "/bin/sh",
    "/bin/bash",
]


def read_some(chan, timeout=0.8):
    end = time.time() + timeout
    chunks = []
    while time.time() < end:
        while chan.recv_ready():
            chunks.append(chan.recv(4096).decode("utf-8", "replace"))
            end = time.time() + 0.2
        time.sleep(0.05)
    return "".join(chunks)


def main():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        HOST,
        port=PORT,
        username=USER,
        password=PASSWORD,
        look_for_keys=False,
        allow_agent=False,
        timeout=20,
        auth_timeout=20,
        banner_timeout=20,
    )
    chan = client.invoke_shell(term="vt100", width=120, height=40)
    transcript = []
    transcript.append(read_some(chan, 1.5))
    for cmd in COMMANDS:
        marker = f"__CMD_{cmd.replace(' ', '_').replace('/', '_')}__"
        chan.send(cmd + "\n")
        out = read_some(chan, 1.0)
        transcript.append(f"\n### {marker}\n$ {cmd}\n{out}")
        if chan.closed:
            break
    chan.close()
    client.close()
    sys.stdout.write("".join(transcript))


if __name__ == "__main__":
    main()
