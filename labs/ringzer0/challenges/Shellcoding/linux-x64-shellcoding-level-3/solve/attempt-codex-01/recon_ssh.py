#!/usr/bin/env python3
from pwn import *

HOST = "challenges.ringzer0ctf.com"
PORT = 10127
USER = "level3"
PASSWORD = "level2"

context.log_level = "info"

s = ssh(user=USER, host=HOST, port=PORT, password=PASSWORD)
print("[whoami]", s.run("whoami").recvall(timeout=2).decode(errors="replace"))
print("[pwd]", s.run("pwd").recvall(timeout=2).decode(errors="replace"))
print("[ls]", s.run("ls -la").recvall(timeout=2).decode(errors="replace"))
print("[find]", s.run("find /home -maxdepth 3 -type f -ls 2>/dev/null | head -80").recvall(timeout=5).decode(errors="replace"))
print("[proc]", s.run("find . -maxdepth 2 -type f -exec sh -c 'echo ===$1===; file \"$1\"; ls -l \"$1\"' _ {} \\; 2>/dev/null").recvall(timeout=5).decode(errors="replace"))
s.close()
