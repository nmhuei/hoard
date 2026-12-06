#!/usr/bin/env python3
import os
import re
import sys
import time

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10080
LEVEL2_PASSWORD = os.environ.get("LEVEL2_PASSWORD", "TJyK9lJwZrgqc8nIIF6o")
NONCE = os.environ.get("VERIFY_NONCE", "manual")


def connect(user, password):
    c = paramiko.SSHClient()
    c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(
        HOST,
        port=PORT,
        username=user,
        password=password,
        timeout=12,
        banner_timeout=12,
        auth_timeout=12,
    )
    return c


def run(c, cmd, timeout=20):
    stdin, stdout, stderr = c.exec_command(cmd, timeout=timeout)
    out = stdout.read().decode("latin-1", "replace")
    err = stderr.read().decode("latin-1", "replace")
    return stdout.channel.recv_exit_status(), out, err


def main():
    c = connect("level2", LEVEL2_PASSWORD)
    cmds = [
        "printf 'NONCE:%s\\n'" % NONCE,
        "id; uname -a; pwd",
        "ls -la /home/level2 /home/level3 /levels",
        "printf 'level2_pass='; cat /home/level2/.pass; echo",
        "file /levels/level2 /levels/level3 2>/dev/null || true",
        "readelf -h /levels/level2 2>/dev/null | sed -n '1,80p'",
        "readelf -s /levels/level2 2>/dev/null | sed -n '1,160p'",
        "objdump -d -M intel /levels/level2 2>/dev/null | sed -n '1,260p'",
        "strings -a /levels/level2 | sed -n '1,200p'",
        "for a in '' A AAAA test '%x.%x.%x.%x' $(python2 - <<'PY'\nprint 'A'*128\nPY\n); do echo RUN:$a; /levels/level2 $a 2>&1; echo RC:$?; done",
    ]
    for cmd in cmds:
        print("### CMD:", cmd)
        rc, out, err = run(c, cmd)
        print(out, end="" if out.endswith("\n") else "\n")
        if err:
            print("### STDERR")
            print(err, end="" if err.endswith("\n") else "\n")
        print("### RC:", rc)
    c.close()


if __name__ == "__main__":
    sys.exit(main())
