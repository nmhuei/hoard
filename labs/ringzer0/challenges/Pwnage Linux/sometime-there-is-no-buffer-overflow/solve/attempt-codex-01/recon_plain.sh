#!/usr/bin/env bash
set -euo pipefail

HOST=challenges.ringzer0ctf.com
PORT=10162
USER=pwnme
PASS=6Kohr84Vsa

remote() {
  sshpass -p "$PASS" ssh \
    -o StrictHostKeyChecking=no \
    -o UserKnownHostsFile=/dev/null \
    -o LogLevel=ERROR \
    -p "$PORT" "$USER@$HOST" "$1"
}

cat <<'CMDS' > /tmp/rz_recon_cmds.sh
set -x
id
pwd
uname -a
ls -la
printf '\n[/home]\n'
find /home -maxdepth 3 -printf '%M %u %g %p\n' 2>/dev/null | sort
printf '\n[suid and flag-ish]\n'
find / -maxdepth 4 \( -name '*flag*' -o -name '*password*' -o -perm -4000 \) -printf '%M %u %g %p\n' 2>/dev/null | sort | head -300
printf '\n[current dir tree]\n'
find . -maxdepth 3 -printf '%M %u %g %p\n' 2>/dev/null | sort
printf '\n[env]\n'
env | sort
CMDS

remote 'bash -s' < /tmp/rz_recon_cmds.sh
