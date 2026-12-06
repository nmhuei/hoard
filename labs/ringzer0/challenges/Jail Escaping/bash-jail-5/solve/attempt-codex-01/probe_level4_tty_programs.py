#!/usr/bin/env python3
import os
import re
import sys
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10221
USER = "level4"
PASSWORD = "FLAG-s9wXyc9WKx1X6N9G68fCR0M78sx09D3j"
FLAG_RE = re.compile(r"FLAG-[A-Za-z0-9_-]+")


def read_some(chan, seconds=1.0):
    end = time.time() + seconds
    chunks = []
    while time.time() < end:
        while chan.recv_ready():
            chunks.append(chan.recv(8192).decode("utf-8", "replace"))
            end = time.time() + 0.25
        time.sleep(0.05)
    return "".join(chunks)


def main():
    nonce = os.environ.get("VERIFY_NONCE", "NO_NONCE")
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
    chan = client.invoke_shell(term="xterm", width=220, height=80)
    transcript = [f"NONCE={nonce}\n", read_some(chan, 2.0)]
    tests = [
        ("python3 -m pty", ["whoami\n", "cat flag.txt\n", "exit\n"]),
        ("nano flag.txt", ["\x18"]),
        ("view flag.txt", ["\x1b:q!\n"]),
        ("vi -R flag.txt", ["\x1b:q!\n"]),
        ("more flag.txt", ["q"]),
    ]
    for command, followups in tests:
        transcript.append(f"\n===== {command!r} =====\n")
        chan.send(command + "\n")
        transcript.append(read_some(chan, 2.5))
        for follow in followups:
            transcript.append(f"\n>>> {follow!r}\n")
            chan.send(follow)
            transcript.append(read_some(chan, 1.5))
        if FLAG_RE.search("".join(transcript)):
            break
    chan.close()
    client.close()
    text = "".join(transcript)
    sys.stdout.write(text)
    flags = FLAG_RE.findall(text)
    if flags:
        print(f"LEVEL4_FLAG={flags[-1]}")
        print(f"NONCE_ECHO={nonce}")
        return 0
    print("NO_FLAG")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
