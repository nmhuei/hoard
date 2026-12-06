#!/usr/bin/env python3
import os
import sys
import time
import paramiko

HOST = os.environ.get("RZ_HOST", "challenges.ringzer0ctf.com")
PORT = os.environ.get("RZ_PORT", "10127")
USER = os.environ.get("RZ_USER", "level5")
PASSWORD = os.environ.get("RZ_PASSWORD", "level4")

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(
    HOST,
    int(PORT),
    USER,
    PASSWORD,
    look_for_keys=False,
    allow_agent=False,
    timeout=8,
    banner_timeout=8,
    auth_timeout=8,
)
chan = client.invoke_shell(width=120, height=40)
chan.settimeout(0.0)
buf = b""
deadline = time.time() + 8
while time.time() < deadline and b"shellcode>" not in buf:
    if chan.recv_ready():
        buf += chan.recv(4096)
    else:
        time.sleep(0.05)
sys.stdout.buffer.write(buf)
client.close()
