#!/usr/bin/env python3
import os
import sys
import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10080
PW = os.environ.get("LEVEL3_PASSWORD", "b130hOOfGftXUfmRZlgD")

GDB = """set pagination off
break 28
run AAAA BBBB
print &buf
print &buf1
print &buf2
print $ebp
print system
print exit
x/160wx &buf
quit
"""

def main():
    c = paramiko.SSHClient()
    c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect(HOST, port=PORT, username="level3", password=PW, timeout=12)
    path = "/tmp/codex_l3gdb"
    cmd = "cat > {0}.gdb <<'GDB'\n{1}GDB\ngdb -q /levels/level3 -x {0}.gdb; rm -f {0}.gdb".format(path, GDB)
    _, stdout, stderr = c.exec_command(cmd, timeout=30)
    print(stdout.read().decode("latin-1", "replace"), end="")
    err = stderr.read().decode("latin-1", "replace")
    if err:
        print("STDERR:")
        print(err, end="")
    c.close()

if __name__ == "__main__":
    sys.exit(main())
