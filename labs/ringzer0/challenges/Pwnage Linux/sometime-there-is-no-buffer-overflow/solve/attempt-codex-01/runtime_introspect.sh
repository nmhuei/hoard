#!/usr/bin/env bash
set -euo pipefail

HOST=challenges.ringzer0ctf.com
PORT=10162
USER=pwnme
PASS=6Kohr84Vsa

sshpass -p "$PASS" ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/dev/null \
  -o LogLevel=ERROR \
  -p "$PORT" "$USER@$HOST" 'bash -s' <<'REMOTE'
set -x
which strace || true
which ltrace || true
which gdb || true
which readelf || true
which file || true
file ./pwn 2>&1 || true
ldd ./pwn 2>&1 || true
printf 'AAAA\nBBBB\n' | strace -f -s 200 -o /tmp/pwn.strace ./pwn 2>/tmp/pwn.stderr || true
echo '[stdout done]'
cat /tmp/pwn.stderr 2>/dev/null || true
echo '[strace interesting]'
grep -E 'open|read|write|strcmp|execve|mmap|mprotect|SIG|exit|futex' /tmp/pwn.strace 2>/dev/null | head -200 || true
rm -f /tmp/pwn.strace /tmp/pwn.stderr
REMOTE
