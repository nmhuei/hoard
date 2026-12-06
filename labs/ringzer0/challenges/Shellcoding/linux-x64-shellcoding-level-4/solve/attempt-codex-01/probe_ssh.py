#!/usr/bin/env python3
from pwn import *

HOST = "challenges.ringzer0ctf.com"
PORT = 10127
USER = "level4"
PASSWORD = "level3"

context.log_level = "debug"

def main():
    s = ssh(user=USER, host=HOST, port=PORT, password=PASSWORD)
    print("[+] connected")
    print("[+] cwd", s.run("pwd").recvall(timeout=2).decode(errors="replace"))
    print("[+] ls", s.run("ls -la").recvall(timeout=2).decode(errors="replace"))
    print("[+] file", s.run("find . -maxdepth 2 -type f -print -exec file {} \\;").recvall(timeout=4).decode(errors="replace"))
    s.close()

if __name__ == "__main__":
    main()
