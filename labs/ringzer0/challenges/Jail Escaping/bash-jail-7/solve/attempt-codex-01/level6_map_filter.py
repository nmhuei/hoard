#!/usr/bin/env python3
import string
import time

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10253
USER = "level6"
PASSWORD = "FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn"


def read_until(chan, marker="Your input:", timeout=5.0):
    end = time.time() + timeout
    data = []
    while time.time() < end:
        while chan.recv_ready():
            data.append(chan.recv(8192).decode("utf-8", "replace"))
            if marker in "".join(data):
                return "".join(data)
        time.sleep(0.05)
    return "".join(data)


def main():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(HOST, port=PORT, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False, timeout=20)
    chan = client.invoke_shell(term="vt100", width=200, height=80)
    read_until(chan)
    alphabet = string.ascii_letters + string.digits + " !\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    allowed = []
    blocked = []
    for ch in alphabet:
        payload = ":" + ch
        chan.sendall(payload + "\n")
        out = read_until(chan)
        is_blocked = "Restricted characters" in out
        (blocked if is_blocked else allowed).append(ch)
        print(f"{ch!r} {'BLOCKED' if is_blocked else 'ALLOWED'} {out.replace(chr(13), '').replace(chr(10), '|')[:160]}")
    chan.close()
    client.close()
    print("ALLOWED=" + "".join(allowed))
    print("BLOCKED=" + "".join(blocked))


if __name__ == "__main__":
    main()
