#!/usr/bin/env python3
import os
import sys

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10080
LEVEL2_PASSWORD = os.environ.get("LEVEL2_PASSWORD", "TJyK9lJwZrgqc8nIIF6o")
NONCE = os.environ.get("VERIFY_NONCE", "manual")


def main():
    c = paramiko.SSHClient()
    c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(HOST, port=PORT, username="level2", password=LEVEL2_PASSWORD, timeout=12)
    cmd = "printf 'NONCE:%s\\n'; cat /levels/level2.c; echo; /levels/level2 </dev/null 2>&1; echo RC:$?" % NONCE
    stdin, stdout, stderr = c.exec_command(cmd, timeout=20)
    print(stdout.read().decode("latin-1", "replace"), end="")
    err = stderr.read().decode("latin-1", "replace")
    if err:
        print("STDERR:")
        print(err, end="")
    c.close()


if __name__ == "__main__":
    sys.exit(main())
