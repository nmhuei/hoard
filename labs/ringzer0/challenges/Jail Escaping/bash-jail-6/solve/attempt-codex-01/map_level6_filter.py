#!/usr/bin/env python3
import string
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10253
USER = "level6"
PASSWORD = "FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn"


def read_some(chan, seconds=0.9):
    end = time.time() + seconds
    chunks = []
    while time.time() < end:
        while chan.recv_ready():
            chunks.append(chan.recv(8192).decode("utf-8", "replace"))
            end = time.time() + 0.2
        time.sleep(0.03)
    return "".join(chunks)


def run_line(line):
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
    read_some(chan, 1.7)
    chan.send(line + "\n")
    out = read_some(chan, 1.3)
    chan.close()
    client.close()
    return out


def main():
    chars = string.ascii_letters + string.digits + string.punctuation + " "
    allowed = []
    blocked = []
    samples = {}
    for ch in chars:
        line = ":" + ch
        out = run_line(line)
        samples[ch] = out.replace("\r", "\\r").replace("\n", "\\n")
        if "Restricted characters" in out:
            blocked.append(ch)
        else:
            allowed.append(ch)
    print("ALLOWED=", "".join(allowed))
    print("BLOCKED=", "".join(blocked))
    for ch in blocked:
        print(f"BLOCKED_SAMPLE {ch!r}: {samples[ch][:160]}")


if __name__ == "__main__":
    main()
