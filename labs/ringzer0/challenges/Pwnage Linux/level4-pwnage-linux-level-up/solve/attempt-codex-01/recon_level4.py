#!/usr/bin/env python3
import os
import pexpect
import sys

HOST = "challenges.ringzer0ctf.com"
PORT = "10080"
USER = "level4"
PASSWORD = "VHDY2pdYVyXi08kupbos"


def main() -> int:
    cmd = (
        f"ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null "
        f"-o PreferredAuthentications=password -o PubkeyAuthentication=no "
        f"-p {PORT} {USER}@{HOST}"
    )
    child = pexpect.spawn(cmd, encoding="utf-8", timeout=20)
    child.logfile = sys.stdout
    i = child.expect([r"[Pp]assword:", r"yes/no", pexpect.EOF, pexpect.TIMEOUT])
    if i == 1:
        child.sendline("yes")
        child.expect(r"[Pp]assword:")
    elif i != 0:
        print(f"ssh failed before password, state={i}")
        return 1
    child.sendline(PASSWORD)
    child.expect([r"\$ ", r"# ", r"> ", pexpect.TIMEOUT], timeout=20)
    commands = [
        "id; pwd; uname -a",
        "ls -la /levels /home/level4 /home/level5 2>/dev/null",
        "find /levels -maxdepth 1 -type f -name 'level4*' -ls 2>/dev/null",
        "file /levels/level4 2>/dev/null; ls -l /levels/level4* 2>/dev/null",
        "cat /levels/level4.c 2>/dev/null || true",
        "checksec --file=/levels/level4 2>/dev/null || true",
    ]
    for command in commands:
        print(f"\n### CMD: {command}")
        child.sendline(command)
        child.expect([r"\$ ", r"# ", r"> ", pexpect.TIMEOUT], timeout=20)
    child.sendline("exit")
    child.expect(pexpect.EOF, timeout=10)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
