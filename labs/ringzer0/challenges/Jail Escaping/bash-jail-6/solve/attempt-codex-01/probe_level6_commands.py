#!/usr/bin/env python3
import time

import paramiko


HOST = "challenges.ringzer0ctf.com"
PORT = 10253
USER = "level6"
PASSWORD = "FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn"


def read_until_prompt(chan, seconds=4.0):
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
        "id",
        "python -V",
        "python3 -V",
        "python -c 'pass'",
        "python3 -c 'pass'",
        "python -m SimpleHTTPServer 8000",
        "python3 -m http.server 8000",
        "php -S 0:8000",
        "busybox httpd -f -p 8000",
        "ruby -run -e httpd . -p 8000",
    ]
    for cmd in tests:
        chan.sendall(cmd + "\n")
        out = read_until_prompt(chan, 4.0)
        print(f"CMD={cmd!r} OUT={out.replace(chr(13),'').replace(chr(10),'|')[:300]}", flush=True)
    chan.close()
    client.close()


if __name__ == "__main__":
    main()
