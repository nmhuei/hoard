#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$here/../.." && pwd)"
work="$here/.cache/fd-diag-root"
out="$here/.cache/fd-diag-initramfs.cpio.gz"
rm -rf "$work"
mkdir -p "$work"
(cd "$work" && gzip -dc "$root/handout/pwn_3in1/artifacts/initramfs.cpio.gz" | cpio -idm --quiet)
cat > "$work/init" <<'INIT'
#!/bin/sh
export PATH=/sbin:/bin:/usr/sbin:/usr/bin
mount -t proc proc /proc
mount -t sysfs sysfs /sys
mount -t devtmpfs devtmpfs /dev 2>/dev/null || true
mount -t tmpfs tmpfs /tmp 2>/dev/null || true
mkdir -p /home/user
chown user:user /home/user 2>/dev/null || true
cat /dev/vda > /home/user/challenge.js
chmod 0644 /home/user/challenge.js
chown user:user /home/user/challenge.js 2>/dev/null || true
su user -c '/usr/bin/js --disable-ansi-colors /home/user/challenge.js' &
pid=$!
echo js_shell_pid=$pid
sleep 2
echo '--- fd links ---'
ls -l /proc/$pid/fd || true
echo '--- fdinfo ---'
for f in /proc/$pid/fdinfo/*; do echo ===$f; cat $f; done 2>/dev/null || true
kill -9 $pid 2>/dev/null || true
wait $pid 2>/dev/null || true
echo DONE
poweroff -f
INIT
chmod +x "$work/init"
(cd "$work" && find . | cpio -o -H newc --quiet | gzip -9 > "$out")
echo "$out"
