#!/usr/bin/env python3
import os
import re
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10253
USER = "level6"
PASSWORD = "FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn"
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


def connect():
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
    chan = client.invoke_shell(term="vt100", width=180, height=60)
    return client, chan


def main():
    nonce = os.environ.get("VERIFY_NONCE", "probe-l6")
    client, chan = connect()
    transcript = [f"NONCE={nonce}\n", read_some(chan, 3.0)]
    payloads = [
        "",
        "id",
        "pwd",
        "ls",
        "echo test",
        "cat flag.txt",
        "/bin/cat flag.txt",
        "bash",
        "sh",
        "printf x",
        "help",
        "compgen -c | head",
        "set",
    ]
    for payload in payloads:
        transcript.append(f"\n$ {payload!r}\n")
        chan.send(payload + "\n")
        out = read_some(chan, 1.6)
        transcript.append(out)
        if "FLAG-" in out:
            break
    chan.close()
    client.close()
    text = "".join(transcript)
    print(text, end="")
    flags = FLAG_RE.findall(text)
    if flags:
        print(f"LEVEL6_FLAG={flags[-1]}")
        print(f"NONCE_ECHO={nonce}")
        return 0
    print("NO_FLAG")
    print(f"NONCE_ECHO={nonce}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
