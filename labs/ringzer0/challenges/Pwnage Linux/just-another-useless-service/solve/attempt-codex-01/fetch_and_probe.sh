#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

if ! command -v sshpass >/dev/null 2>&1 || ! command -v ssh >/dev/null 2>&1; then
  export DEBIAN_FRONTEND=noninteractive
  apt-get update >/tmp/rz_apt_update.log
  apt-get install -y --no-install-recommends openssh-client sshpass >/tmp/rz_apt_install.log
fi

export SSHPASS="m86e99Q230W701L"
SSH_OPTS=(
  -o StrictHostKeyChecking=no
  -o UserKnownHostsFile=/tmp/rz_known_hosts
  -o PreferredAuthentications=password
  -o PubkeyAuthentication=no
  -P 10183
)

sshpass -e scp "${SSH_OPTS[@]}" pwnage_x86_64@challenges.ringzer0ctf.com:/home/pwnage_x86_64/chal_sploit02 ./chal_sploit02.remote
chmod 755 ./chal_sploit02.remote

sshpass -e ssh \
  -o StrictHostKeyChecking=no \
  -o UserKnownHostsFile=/tmp/rz_known_hosts \
  -o PreferredAuthentications=password \
  -o PubkeyAuthentication=no \
  -p 10183 pwnage_x86_64@challenges.ringzer0ctf.com 'bash -s' > fetch_and_probe.out <<'REMOTE'
set +e
cd /home/pwnage_x86_64
echo "__BEGIN_PROBE__"
echo "=== cat flag direct ==="
cat ./flags/chal_sploit02.txt 2>&1
echo "rc=$?"
echo "=== run no args ==="
./chal_sploit02 2>&1
echo "rc=$?"
echo "=== run help-ish args ==="
for a in -h --help help A AAAA '%x.%x.%x.%x' "$(python3 - <<'PY'
print("A"*64)
PY
)"; do
  echo "--- arg: $a ---"
  ./chal_sploit02 "$a" 2>&1
  echo "rc=$?"
done
echo "=== stdin probes ==="
for s in A AAAA "%x.%x.%x.%x" "$(python3 - <<'PY'
print("A"*64)
PY
)"; do
  echo "--- stdin: ${#s} ---"
  printf '%s\n' "$s" | ./chal_sploit02 2>&1
  echo "rc=$?"
done
echo "__END_PROBE__"
REMOTE

file ./chal_sploit02.remote > fetch_and_probe.local.out
sha256sum ./chal_sploit02.remote >> fetch_and_probe.local.out
cat fetch_and_probe.local.out
cat fetch_and_probe.out
