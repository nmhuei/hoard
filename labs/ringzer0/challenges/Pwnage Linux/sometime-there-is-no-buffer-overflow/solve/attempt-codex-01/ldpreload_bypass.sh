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
set -e
cat > /tmp/rz_hook.c <<'C'
#define _GNU_SOURCE
#include <string.h>
#include <stdio.h>
#include <stdlib.h>

int strcmp(const char *a, const char *b) {
    fprintf(stderr, "[hook strcmp] <%s> <%s>\n", a ? a : "(null)", b ? b : "(null)");
    return 0;
}

int strncmp(const char *a, const char *b, size_t n) {
    fprintf(stderr, "[hook strncmp %zu] <%s> <%s>\n", n, a ? a : "(null)", b ? b : "(null)");
    return 0;
}

int memcmp(const void *a, const void *b, size_t n) {
    fprintf(stderr, "[hook memcmp %zu]\n", n);
    return 0;
}
C
cd /tmp
if command -v gcc >/dev/null 2>&1; then
  gcc -shared -fPIC -o /tmp/rz_hook.so /tmp/rz_hook.c
else
  /usr/bin/gcc -shared -fPIC -o /tmp/rz_hook.so /tmp/rz_hook.c
fi
echo '[running with preload]'
cd /home/pwnme
printf 'a\nb\n' | LD_PRELOAD=/tmp/rz_hook.so ./pwn 2>&1 || true
rm -f /tmp/rz_hook.c /tmp/rz_hook.so
REMOTE
