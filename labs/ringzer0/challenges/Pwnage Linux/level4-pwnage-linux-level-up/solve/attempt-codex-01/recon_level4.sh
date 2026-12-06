#!/usr/bin/env bash
set -euo pipefail

HOST=challenges.ringzer0ctf.com
PORT=10080
USER=level4
PASS='VHDY2pdYVyXi08kupbos'

run_ssh() {
  sshpass -p "$PASS" ssh \
    -o StrictHostKeyChecking=no \
    -o UserKnownHostsFile=/dev/null \
    -o PreferredAuthentications=password \
    -o PubkeyAuthentication=no \
    -o LogLevel=ERROR \
    -p "$PORT" "$USER@$HOST" "$@"
}

cat > /tmp/level4_recon_cmds.sh <<'EOF'
set -eu
echo "### id/pwd/uname"
id; pwd; uname -a
echo "### levels/home listing"
ls -la /levels /home/level4 /home/level5 2>/dev/null || true
echo "### level4 files"
find /levels -maxdepth 1 -type f -name 'level4*' -ls 2>/dev/null || true
file /levels/level4 2>/dev/null || true
ls -l /levels/level4* 2>/dev/null || true
echo "### level4 source"
cat /levels/level4.c 2>/dev/null || true
echo "### binary quick strings"
strings -a /levels/level4 2>/dev/null | head -200 || true
EOF

run_ssh 'sh -s' < /tmp/level4_recon_cmds.sh
