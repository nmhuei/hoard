#!/usr/bin/env python3
import sys
import time

import paramiko

HOST = "challenges.ringzer0ctf.com"
PORT = 10168
USER = "x64_user"
PASS = "rztpwnx64"

COMMANDS = [
    "printf '=== NONCE:RECON-168-CODEX-PARAMIKO-01 ===\\n'",
    "id",
    "uname -a",
    "pwd; ls -la",
    "env | sort | sed -n '/USER=/p;/HOME=/p;/SHELL=/p;/PATH=/p'",
    "find \"$HOME\" -maxdepth 2 -printf '%M %u %g %s %p\\n' 2>/dev/null | sort",
    "ls -la /levels 2>/dev/null || true; find /levels -maxdepth 3 -printf '%M %u %g %s %p\\n' 2>/dev/null | sort || true",
    "find / -xdev -perm -4000 -printf '%M %u %g %s %p\\n' 2>/dev/null | sort",
    "find / -xdev \\( -iname '*flag*' -o -iname '*password*' -o -iname '*level4*' \\) -printf '%M %u %g %s %p\\n' 2>/dev/null | sort | head -200",
]


def run(client, command: str) -> int:
    print(f"\n$ {command}", flush=True)
    stdin, stdout, stderr = client.exec_command(command, timeout=45, get_pty=False)
    out = stdout.read().decode("utf-8", "replace")
    err = stderr.read().decode("utf-8", "replace")
    if out:
        print(out, end="")
    if err:
        print(err, end="", file=sys.stderr)
    return stdout.channel.recv_exit_status()


def main() -> int:
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(
        HOST,
        port=PORT,
        username=USER,
        password=PASS,
        timeout=15,
        banner_timeout=15,
        auth_timeout=15,
        look_for_keys=False,
        allow_agent=False,
    )
    try:
        status = 0
        for command in COMMANDS:
            status |= run(client, command)
            time.sleep(0.1)
        return status
    finally:
        client.close()


if __name__ == "__main__":
    raise SystemExit(main())
