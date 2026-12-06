#!/usr/bin/env bash
set -euo pipefail

HOST="challenges.ringzer0ctf.com"
PORT="10183"
USER="pwnage_x86_64"
PASS="m86e99Q230W701L"

export SSHPASS="$PASS"
sshpass -e ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/tmp/rz_known_hosts \
  -o PreferredAuthentications=password \
  -o PubkeyAuthentication=no \
  -p "$PORT" "$USER@$HOST" 'bash -s' <<'REMOTE'
set -euo pipefail
echo "=== id ==="
id
echo "=== uname ==="
uname -a
echo "=== pwd ==="
pwd
echo "=== home listing ==="
ls -la
echo "=== binary candidates ==="
for f in chal_sploit02 ./chal_sploit02 /home/pwnage_x86_64/chal_sploit02; do
  if [ -e "$f" ]; then
    echo "--- $f ---"
    ls -l "$f"
    file "$f" || true
    stat "$f" || true
  fi
done
echo "=== nearby files ==="
find . -maxdepth 2 -type f -printf "%m %u %g %s %p\n" 2>/dev/null | sort
echo "=== strings head ==="
if [ -e ./chal_sploit02 ]; then
  strings -a ./chal_sploit02 | head -120
fi
REMOTE
