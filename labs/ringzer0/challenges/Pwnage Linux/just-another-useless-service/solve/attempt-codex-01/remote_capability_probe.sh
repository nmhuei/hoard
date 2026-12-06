#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

if ! command -v sshpass >/dev/null 2>&1 || ! command -v ssh >/dev/null 2>&1; then
  export DEBIAN_FRONTEND=noninteractive
  apt-get update >/tmp/rz_apt_update.log
  apt-get install -y --no-install-recommends openssh-client sshpass >/tmp/rz_apt_install.log
fi

export SSHPASS="m86e99Q230W701L"
sshpass -e ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/tmp/rz_known_hosts \
  -o PreferredAuthentications=password \
  -o PubkeyAuthentication=no \
  -p 10183 pwnage_x86_64@challenges.ringzer0ctf.com 'bash -s' > remote_capability_probe.out <<'REMOTE'
set +e
echo "__BEGIN_CAP__"
echo "shell=$SHELL path=$PATH"
for c in mkdir chmod cat ls sh bash python3 perl nc ncat socat cp ln env printf command true id ps strace; do
  printf '%s -> ' "$c"
  command -v "$c" 2>&1
done
echo "=== direct exec checks ==="
for p in /bin/mkdir /usr/bin/mkdir /bin/chmod /usr/bin/chmod /bin/sh /bin/bash /usr/bin/python3 /bin/cat /usr/bin/cat /bin/ls /usr/bin/ls /bin/nc /usr/bin/nc; do
  [ -e "$p" ] || continue
  ls -l "$p" 2>&1
  "$p" --version >/dev/null 2>&1
  echo "$p rc=$?"
done
echo "=== tmp write ==="
T=/tmp/rz_cap_$$
echo hi > "$T"; echo "write rc=$?"
ls -l "$T" 2>&1
/bin/chmod 700 "$T" 2>&1; echo "bin chmod rc=$?"
/usr/bin/chmod 700 "$T" 2>&1; echo "usr chmod rc=$?"
ls -l "$T" 2>&1
rm -f "$T" 2>&1; echo "rm rc=$?"
echo "__END_CAP__"
REMOTE

cat remote_capability_probe.out
