#!/usr/bin/env python3
import os
import select
import sys
import time

import paramiko

host = os.environ.get("HOST", "challenges.ringzer0ctf.com")
port = int(os.environ.get("PORT", "10166"))
user = os.environ.get("USER_NAME", "x64_user")
password = os.environ.get("PASS", "rztpwnx64")
if len(sys.argv) > 1:
    with open(sys.argv[1], "r", encoding="utf-8") as f:
        script = f.read()
else:
    script = sys.stdin.read()
marker = "__RZ_CMD_DONE__"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=user, password=password, look_for_keys=False, allow_agent=False, timeout=12)
chan = client.invoke_shell(width=160, height=40)
chan.settimeout(0.0)

def drain(seconds=1.0):
    end = time.time() + seconds
    chunks = []
    while time.time() < end:
        r, _, _ = select.select([chan], [], [], 0.1)
        if r and chan.recv_ready():
            chunks.append(chan.recv(65535).decode("utf-8", "replace"))
        elif not r:
            pass
    return "".join(chunks)

sys.stdout.write(drain(1.5))
chan.send(script + f"\necho {marker}:$?\n")

buf = ""
deadline = time.time() + int(os.environ.get("SSH_SHELL_TIMEOUT", "60"))
while time.time() < deadline:
    r, _, _ = select.select([chan], [], [], 0.2)
    if r and chan.recv_ready():
        data = chan.recv(65535).decode("utf-8", "replace")
        buf += data
        sys.stdout.write(data)
        sys.stdout.flush()
        if marker in buf:
            break
else:
    print("\nssh_shell timeout", file=sys.stderr)
    sys.exit(124)

chan.send("exit\n")
client.close()
