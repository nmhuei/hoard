#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."

/Users/jeromequeck/CTF/sandbox/box . ./solve/attempt-codex-01/ssh_cmd.py <<'REMOTE'
set +e
echo "=== marker ==="; echo "RZ-L2-RECON-001"
echo "=== id/uname ==="; id; uname -a
echo "=== home ==="; pwd; echo "$HOME"; ls -la "$HOME"; find "$HOME" -maxdepth 2 -printf "%M %u %g %s %p\n" 2>/dev/null | sort
echo "=== home siblings ==="; ls -la /home; find /home -maxdepth 2 -printf "%M %u %g %s %p\n" 2>/dev/null | sort
echo "=== level-ish dirs ==="; ls -la /levels 2>/dev/null; ls -la /opt 2>/dev/null; ls -la /var/www 2>/dev/null
echo "=== passwd relevant ==="; awk -F: '$3>=1000 || $1 ~ /x64|flag|level|pwn/ {print}' /etc/passwd
echo "=== local executables ==="; find "$HOME" /tmp /var/tmp /dev/shm -maxdepth 2 -type f -executable -printf "%M %u %g %s %p\n" 2>/dev/null | sort
echo "=== selected suid dirs ==="
for d in /bin /usr/bin /usr/local/bin /sbin /usr/sbin /usr/local/sbin /opt /home; do
  [ -d "$d" ] && find "$d" -xdev -perm -4000 -type f -printf "%M %u %g %s %p\n" 2>/dev/null
done | sort
echo "=== selected sgid dirs ==="
for d in /bin /usr/bin /usr/local/bin /sbin /usr/sbin /usr/local/sbin /opt /home; do
  [ -d "$d" ] && find "$d" -xdev -perm -2000 -type f -printf "%M %u %g %s %p\n" 2>/dev/null
done | sort
echo "=== candidate filenames targeted ==="
for d in "$HOME" /home /opt /var/www /tmp /var/tmp /dev/shm; do
  [ -d "$d" ] && find "$d" -maxdepth 4 \( -iname "*flag*" -o -iname "*level*" -o -iname "*pwn*" -o -iname "*pass*" \) -printf "%M %u %g %s %p\n" 2>/dev/null
done | sort | head -300
REMOTE
