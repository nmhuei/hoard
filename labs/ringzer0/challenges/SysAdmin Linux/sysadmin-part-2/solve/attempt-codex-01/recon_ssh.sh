#!/usr/bin/env bash
set -euo pipefail

HOST=challenges.ringzer0ctf.com
PORT=10148
USER=morpheus
PASS='VNZDDLq2x9qXCzVdABbR1HOtz'

run_remote() {
  sshpass -p "$PASS" ssh \
    -o StrictHostKeyChecking=no \
    -o UserKnownHostsFile=/dev/null \
    -o LogLevel=ERROR \
    -o PreferredAuthentications=password \
    -o PubkeyAuthentication=no \
    -p "$PORT" "$USER@$HOST" "$1"
}

cat <<'REMOTE' > /tmp/rz_sysadmin2_recon_commands.sh
set +e
echo "=== ID ==="
id
echo "uid vars: UID=$UID EUID=$EUID USER=$USER HOME=$HOME SHELL=$SHELL PATH=$PATH PWD=$PWD"
echo "=== HOST ==="
hostname
uname -a
echo "=== COMMANDS ==="
type id ls cat find grep sed sudo bash sh python python3 perl awk busybox 2>&1
echo "=== USERS ==="
grep -E '^(morpheus|architect|root):' /etc/passwd || true
cat /etc/passwd 2>&1 | head -80 || true
echo "=== HOME LIST ==="
ls -la /home || true
ls -la ~ || true
printf '/home dirs via glob: '; echo /home/*
echo "=== MORPHEUS FILES ==="
find ~ -maxdepth 3 -type f -ls 2>/dev/null | sort -k11 || true
echo "=== TEXT SNIPPETS ==="
find ~ -maxdepth 3 -type f -readable 2>/dev/null | while read -r f; do
  case "$f" in
    *authorized_keys|*known_hosts) continue ;;
  esac
  echo "--- $f"
  sed -n '1,80p' "$f" 2>/dev/null || true
done
echo "=== SUDO ==="
sudo -n -l 2>&1 || true
echo "=== SUID ==="
find / -perm -4000 -type f -ls 2>/dev/null | sort -k11 || true
echo "=== WORLD/INTERESTING ==="
find / -xdev \( -iname '*architect*' -o -iname '*password*' -o -iname '*passwd*' -o -iname '*backup*' -o -iname '*flag*' \) -ls 2>/dev/null | head -300 || true
echo "=== VAR TMP ETC READABLE HINTS ==="
find /tmp /var/tmp /opt /srv /var/www /backup /backups -maxdepth 4 -type f -readable -ls 2>/dev/null || true
echo "=== SHELL BUILTIN READ TESTS ==="
for f in /etc/passwd /home/morpheus/.profile /home/morpheus/.bash_history /home/architect/.bash_history /home/architect/.profile /home/architect/password /home/architect/flag; do
  echo "--- $f"
  while IFS= read -r line; do printf '%s\n' "$line"; done < "$f" 2>&1 | head -40
done
REMOTE

run_remote 'bash -s' < /tmp/rz_sysadmin2_recon_commands.sh
