#!/usr/bin/env python3
from pwn import *
import os
import sys

context.log_level = os.environ.get("LOG_LEVEL", "info")

HOST = "challenges.ringzer0ctf.com"
PORT = 10127
USER = "level6"
PASSWORD = "FLAG-5ieX3wF1IQ1nZR3X7813I56AZw"


def main():
    shell = ssh(user=USER, host=HOST, port=PORT, password=PASSWORD, timeout=15)
    print("[+] connected")
    print("[+] pwd:", shell.run("pwd").recvall(timeout=5).decode(errors="replace"))
    print("[+] ls -la:")
    print(shell.run("ls -la").recvall(timeout=5).decode(errors="replace"))
    print("[+] file-ish:")
    print(shell.run("find . -maxdepth 2 -type f -printf '%p %m %s\\n' 2>/dev/null").recvall(timeout=5).decode(errors="replace"))
    print("[+] env:")
    print(shell.run("env | sort").recvall(timeout=5).decode(errors="replace"))
    print("[+] uname:")
    print(shell.run("uname -a").recvall(timeout=5).decode(errors="replace"))
    shell.close()


if __name__ == "__main__":
    sys.exit(main())
