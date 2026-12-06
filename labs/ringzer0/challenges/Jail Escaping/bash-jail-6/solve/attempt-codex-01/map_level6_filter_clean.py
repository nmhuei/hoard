#!/usr/bin/env python3
import string
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10253
USER = "level6"
PASSWORD = "FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn"


def read_until_prompt(chan, seconds=5.0):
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


def test(ch):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(HOST, port=PORT, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False, timeout=20)
    chan = client.invoke_shell(term="vt100", width=120, height=40)
    read_until_prompt(chan)
    line = ": " + ch
    chan.sendall(line + "\n")
    out = read_until_prompt(chan)
    chan.close()
    client.close()
    ok = "Exit status: 0" in out
    red = "Restricted characters" in out
    return ok, red, out.replace("\r", "").replace("\n", "|")


def main():
    chars = string.ascii_letters + string.digits + string.punctuation + " "
    allowed = []
    blocked = []
    for ch in chars:
        ok, red, out = test(ch)
        print(f"{ch!r} ok={ok} red={red} out={out[:180]}")
        if ok:
            allowed.append(ch)
        else:
            blocked.append(ch)
    print("ALLOWED=" + "".join(allowed))
    print("BLOCKED=" + "".join(blocked))


if __name__ == "__main__":
    main()
