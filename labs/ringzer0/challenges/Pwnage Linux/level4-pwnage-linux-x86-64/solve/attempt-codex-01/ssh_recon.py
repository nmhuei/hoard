#!/usr/bin/env python3
import os
import sys
import time

import pexpect

HOST = "challenges.ringzer0ctf.com"
PORT = "10168"
USER = "x64_user"
PASS = "rztpwnx64"

COMMANDS = [
    "printf '=== NONCE:RECON-168-CODEX-PEXPECT-01 ===\\n'",
    "id",
    "uname -a",
    "pwd; ls -la",
    "env | sort | sed -n '/USER=/p;/HOME=/p;/SHELL=/p;/PATH=/p'",
    "find \"$HOME\" -maxdepth 2 -printf '%M %u %g %s %p\\n' 2>/dev/null | sort",
    "ls -la /levels 2>/dev/null || true; find /levels -maxdepth 3 -printf '%M %u %g %s %p\\n' 2>/dev/null | sort || true",
    "find / -xdev -perm -4000 -printf '%M %u %g %s %p\\n' 2>/dev/null | sort",
    "find / -xdev \\( -iname '*flag*' -o -iname '*password*' -o -iname '*level4*' \\) -printf '%M %u %g %s %p\\n' 2>/dev/null | sort | head -200",
]


def main() -> int:
    child = pexpect.spawn(
        "ssh",
        [
            "-tt",
            "-o",
            "StrictHostKeyChecking=no",
            "-o",
            "UserKnownHostsFile=/dev/null",
            "-o",
            "ConnectTimeout=10",
            "-p",
            PORT,
            f"{USER}@{HOST}",
        ],
        encoding="utf-8",
        timeout=20,
    )
    child.logfile_read = sys.stdout
    while True:
        idx = child.expect(
            [
                "Are you sure you want to continue connecting",
                "[Pp]assword:",
                r"[$#] ",
                pexpect.EOF,
                pexpect.TIMEOUT,
            ]
        )
        if idx == 0:
            child.sendline("yes")
        elif idx == 1:
            child.sendline(PASS)
        elif idx == 2:
            break
        elif idx == 3:
            print("\nEOF before shell", file=sys.stderr)
            return 1
        else:
            print("\nTIMEOUT before shell", file=sys.stderr)
            return 1

    marker = "__CODEX_DONE__"
    for command in COMMANDS:
        child.sendline(f"{command}; echo {marker}")
        child.expect(marker, timeout=30)
        child.expect(r"[$#] ", timeout=30)
        time.sleep(0.1)
    child.sendline("exit")
    child.expect(pexpect.EOF, timeout=10)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
