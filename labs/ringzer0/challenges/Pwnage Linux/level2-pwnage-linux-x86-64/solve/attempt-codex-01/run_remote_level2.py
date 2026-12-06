#!/usr/bin/env python3
import base64
import os
import shlex
import sys
import time

import paramiko

host = os.environ.get("HOST", "challenges.ringzer0ctf.com")
port = int(os.environ.get("PORT", "10166"))
user = os.environ.get("USER_NAME", "x64_user")
password = os.environ.get("PASS", "rztpwnx64")

if len(sys.argv) == 2 and sys.argv[1].startswith("@"):
    with open(sys.argv[1][1:], "rb") as f:
        payload = f.read()
elif len(sys.argv) == 2:
    payload = sys.argv[1].encode()
else:
    payload = sys.stdin.buffer.read()

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, port=port, username=user, password=password, look_for_keys=False, allow_agent=False, timeout=12)

name = f"/tmp/rz_l2_{os.getpid()}_{int(time.time())}"
b64 = base64.b64encode(payload).decode()
cmd = (
    f"printf %s {shlex.quote(b64)} | base64 -d > {name}.arg; "
    f"chmod 600 {name}.arg; "
    f"ARG=$(cat {name}.arg); /Challenges/level2 \"$ARG\"; "
    f"rc=$?; rm -f {name}.arg; exit $rc"
)
stdin, stdout, stderr = client.exec_command(cmd, timeout=20, get_pty=False)
outb = stdout.read()
errb = stderr.read()
if os.environ.get("OUT_B64") == "1":
    print(base64.b64encode(outb).decode())
    if errb:
        print("STDERR_B64=" + base64.b64encode(errb).decode(), file=sys.stderr)
else:
    sys.stdout.write(outb.decode("latin-1", "replace"))
    sys.stderr.write(errb.decode("latin-1", "replace"))
status = stdout.channel.recv_exit_status()
client.close()
sys.exit(status)
