#!/usr/bin/env python3
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10253
USER = "level6"
PASSWORD = "FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn"


def read_until_prompt(chan, seconds=6.0):
    end = time.time() + seconds
    chunks = []
    while time.time() < end:
        while chan.recv_ready():
            chunks.append(chan.recv(8192).decode("utf-8", "replace"))
            text = "".join(chunks)
            if "Your input:" in text:
                return text
        time.sleep(0.05)
    return "".join(chunks)


def main():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(HOST, port=PORT, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False, timeout=20)
    chan = client.invoke_shell(term="vt100", width=180, height=60)
    read_until_prompt(chan)
    tests = [
        "[[ -w . ]]",
        "[[ -x . ]]",
        "[[ -a .[a-z][a-z][a-z][a-z][a-z][a-z] ]]",
        "[[ -a .[a-z][a-z][a-z][a-z][a-z][a-z][a-z] ]]",
        "[[ -a .[a-z][a-z][a-z][a-z][a-z][a-z][a-z][a-z] ]]",
        "[[ -a [A-Z][A-Z][A-Z][A-Z]-[A-Z][A-Z][A-Z][A-Z] ]]",
        "uniq .[a-z][a-z][a-z][a-z][a-z][a-z] A",
        "[[ -a A ]]",
        "mv A B",
        "[[ -a B ]]",
    ]
    for line in tests:
        chan.sendall(line + "\n")
        out = read_until_prompt(chan)
        print(f"LINE={line!r} OUT={out.replace(chr(13),'').replace(chr(10),'|')[:260]}", flush=True)
    chan.close()
    client.close()


if __name__ == "__main__":
    main()
