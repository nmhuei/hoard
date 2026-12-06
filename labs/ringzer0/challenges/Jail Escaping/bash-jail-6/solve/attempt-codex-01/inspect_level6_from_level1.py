#!/usr/bin/env python3
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"


def read_some(chan, seconds=1.0):
    end = time.time() + seconds
    chunks = []
    while time.time() < end:
        while chan.recv_ready():
            chunks.append(chan.recv(8192).decode("utf-8", "replace"))
            end = time.time() + 0.5
        time.sleep(0.05)
    return "".join(chunks)


def main():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(HOST, port=10218, username="level1", password="level1", look_for_keys=False, allow_agent=False, timeout=20)
    chan = client.invoke_shell(term="vt100", width=180, height=60)
    transcript = [read_some(chan, 3.0)]
    chan.sendall("bash\n")
    transcript.append("$ bash\n")
    transcript.append(read_some(chan, 1.5))
    commands = [
        "id >&2",
        "ls -ld /home /home/level6 >&2",
        "ls -la /home/level6 >&2",
        "find /home/level6 -maxdepth 2 -ls >&2",
        "getfacl /home/level6 /home/level6/* >&2",
    ]
    for cmd in commands:
        chan.sendall(cmd + "\n")
        transcript.append(f"$ {cmd}\n")
        transcript.append(read_some(chan, 4.0))
    chan.close()
    client.close()
    print("".join(transcript), end="")


if __name__ == "__main__":
    main()
