#!/usr/bin/env python3
import os
import sys

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10080
LEVEL3_PASSWORD = os.environ.get("LEVEL3_PASSWORD", "b130hOOfGftXUfmRZlgD")
NONCE = os.environ.get("VERIFY_NONCE", "manual")


def main():
    c = paramiko.SSHClient()
    c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(HOST, port=PORT, username="level3", password=LEVEL3_PASSWORD, timeout=12)
    cmds = [
        "printf 'NONCE:%s\\n'" % NONCE,
        "id; pwd",
        "ls -la /home/level3 /home/level4 /levels",
        "printf 'level3_pass='; cat /home/level3/.pass; echo",
        "cat /levels/level3.c",
        "file /levels/level3 /levels/level4 2>/dev/null || true",
        "for x in '' A AAAA '1' 'test' '../../home/level4/.pass' '/home/level4/.pass'; do echo RUN:$x; /levels/level3 $x 2>&1; echo RC:$?; done",
    ]
    for cmd in cmds:
        print("### CMD:", cmd)
        stdin, stdout, stderr = c.exec_command(cmd, timeout=25)
        out = stdout.read().decode("latin-1", "replace")
        err = stderr.read().decode("latin-1", "replace")
        print(out, end="" if out.endswith("\n") else "\n")
        if err:
            print("### STDERR")
            print(err, end="" if err.endswith("\n") else "\n")
        print("### RC:", stdout.channel.recv_exit_status())
    c.close()


if __name__ == "__main__":
    sys.exit(main())
