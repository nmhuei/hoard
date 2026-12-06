set -eu
echo "=== ID ==="
id
echo "=== HOST ==="
hostname
uname -a
echo "=== USERS ==="
grep -E '^(morpheus|architect|root):' /etc/passwd || true
echo "=== HOME LIST ==="
ls -la /home || true
ls -la ~ || true
echo "=== MORPHEUS FILES ==="
find ~ -maxdepth 4 -type f -ls 2>/dev/null | sort -k11 || true
echo "=== TEXT SNIPPETS ==="
find ~ -maxdepth 4 -type f -readable 2>/dev/null | while read -r f; do
  case "$f" in
    *authorized_keys|*known_hosts) continue ;;
  esac
  echo "--- $f"
  sed -n '1,100p' "$f" 2>/dev/null || true
done
echo "=== SUDO ==="
sudo -n -l 2>&1 || true
echo "=== SUID ==="
find / -perm -4000 -type f -ls 2>/dev/null | sort -k11 || true
echo "=== INTERESTING NAMES ==="
find / -xdev \( -iname '*architect*' -o -iname '*password*' -o -iname '*passwd*' -o -iname '*backup*' -o -iname '*flag*' -o -iname '*part*' \) -ls 2>/dev/null | head -300 || true
echo "=== READABLE HINT FILES ==="
find /tmp /var/tmp /opt /srv /var/www /backup /backups -maxdepth 5 -type f -readable -ls 2>/dev/null || true
