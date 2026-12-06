#!/usr/bin/env python3
import time
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10127
USER = "level6"
PASSWORD = "FLAG-5ieX3wF1IQ1nZR3X7813I56AZw"


def read_for(chan, seconds=3.0):
    end = time.time() + seconds
    out = b""
    while time.time() < end:
        if chan.recv_ready():
            out += chan.recv(4096)
        else:
            time.sleep(0.05)
    return out


def main():
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        HOST,
        PORT,
        USER,
        PASSWORD,
        look_for_keys=False,
        allow_agent=False,
        timeout=10,
        banner_timeout=10,
        auth_timeout=10,
    )
    chan = client.invoke_shell(width=120, height=40)
    chan.settimeout(0.0)
    banner = read_for(chan, 5)
    print("=== banner ===")
    print(banner.decode("latin-1", errors="replace"))
    for payload in [b"\n", b"\\x90\n", b"\\xcc\n", b"\\x0f\\x05\n"]:
        print(f"=== send {payload!r} ===")
        chan.send(payload)
        out = read_for(chan, 3)
        print(out.decode("latin-1", errors="replace"))
    client.close()


if __name__ == "__main__":
    main()
