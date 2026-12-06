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
  -p 10183 pwnage_x86_64@challenges.ringzer0ctf.com 'bash -s' > remote_recon_bootstrap.out <<'REMOTE'
set -euo pipefail
echo "__BEGIN_RECON__"
echo "=== id ==="; id
echo "=== uname ==="; uname -a
echo "=== pwd ==="; pwd
echo "=== home listing ==="; ls -la
echo "=== binary candidates ==="
for f in chal_sploit02 ./chal_sploit02 /home/pwnage_x86_64/chal_sploit02; do
  if [ -e "$f" ]; then
    echo "--- $f ---"
    ls -l "$f"
    file "$f" || true
    stat "$f" || true
  fi
done
echo "=== file search ==="
find /home -maxdepth 3 -type f -name '*flag*' -o -name '*read*' -o -name '.*' 2>/dev/null | sort || true
echo "=== nearby files ==="
find . -maxdepth 3 -type f -printf "%m %u %g %s %p\n" 2>/dev/null | sort || true
echo "=== dirs ==="
find . -maxdepth 2 -type d -printf "%m %u %g %p\n" 2>/dev/null | sort || true
echo "=== strings head ==="
if [ -e ./chal_sploit02 ]; then strings -a ./chal_sploit02 | head -260; fi
echo "__END_RECON__"
REMOTE

cat remote_recon_bootstrap.out
