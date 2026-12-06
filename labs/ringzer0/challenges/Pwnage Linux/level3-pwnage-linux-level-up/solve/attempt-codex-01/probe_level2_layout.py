#!/usr/bin/env python3
import os
import sys

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10080
LEVEL2_PASSWORD = os.environ.get("LEVEL2_PASSWORD", "TJyK9lJwZrgqc8nIIF6o")
NONCE = os.environ.get("VERIFY_NONCE", "manual")

GDB_CMDS = """set pagination off
break 34
run
print &user
print &pass
print &command
print &shell
print &p
x/64wx &command
quit
"""


def main():
    c = paramiko.SSHClient()
    c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(HOST, port=PORT, username="level2", password=LEVEL2_PASSWORD, timeout=12)
    remote = "/tmp/codex_gdb_%d" % os.getpid()
    payload = "nobody\nKsdkjkk32avsh\nAAAA\n"
    cmd = (
        "cat > {0}.gdb <<'GDB'\n{1}GDB\n"
        "cat > {0}.in <<'IN'\n{2}IN\n"
        "printf 'NONCE:{3}\\n'; gdb -q /levels/level2 -x {0}.gdb < {0}.in; "
        "rm -f {0}.gdb {0}.in"
    ).format(remote, GDB_CMDS, payload, NONCE)
    stdin, stdout, stderr = c.exec_command(cmd, timeout=40)
    print(stdout.read().decode("latin-1", "replace"), end="")
    err = stderr.read().decode("latin-1", "replace")
    if err:
        print("STDERR:")
        print(err, end="")
    c.close()


if __name__ == "__main__":
    sys.exit(main())
