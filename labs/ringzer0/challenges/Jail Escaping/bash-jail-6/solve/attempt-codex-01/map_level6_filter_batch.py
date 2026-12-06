#!/usr/bin/env python3
import string
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10253
USER = "level6"
PASSWORD = "FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn"


def read_until_prompt(chan, timeout=2.0):
    end = time.time() + timeout
    chunks = []
    text = ""
    while time.time() < end:
        while chan.recv_ready():
            part = chan.recv(8192).decode("utf-8", "replace")
            chunks.append(part)
            text = "".join(chunks)
            if "Your input:" in text:
                return text
            end = time.time() + 0.25
        time.sleep(0.03)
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
    chan = client.invoke_shell(term="vt100", width=160, height=50)
    read_until_prompt(chan, 3.0)
    return client, chan


def main():
    chars = string.ascii_letters + string.digits + string.punctuation + " "
    client, chan = connect()
    allowed = []
    blocked = []
    for ch in chars:
        line = ": " + ch
        chan.send(line + "\n")
        out = read_until_prompt(chan, 2.0)
        status = "blocked" if "Restricted characters" in out else "allowed"
        print(f"{ch!r} {status} {out.replace(chr(13), '').replace(chr(10), '|')[:200]}")
        if status == "blocked":
            blocked.append(ch)
        else:
            allowed.append(ch)
    chan.close()
    client.close()
    print("ALLOWED=" + "".join(allowed))
    print("BLOCKED=" + "".join(blocked))


if __name__ == "__main__":
    main()
