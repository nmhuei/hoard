#!/usr/bin/env bash
set -euo pipefail

cd /work
ATTEMPT="solve/attempt-codex-05"
APP="$ATTEMPT/fingerprint_out/extracted/watchingtv_binonly/tv-app/dist/tv-app"
OUT="$ATTEMPT/runtime_trace_out"
rm -rf "$OUT"
mkdir -p "$OUT/runhome" "$OUT/runcwd"

export HOME="/work/$OUT/runhome"
export LC_NUMERIC=C
unset DISPLAY
chmod +x "/work/${APP}"

cd "$OUT/runcwd"
set +e
timeout 12s strace -ff -o "../strace" -e trace=file "/work/${APP}" >"../app.stdout" 2>"../app.stderr"
STATUS=$?
set -e
echo "$STATUS" >"../app.exit_status"

find "/work/$OUT" -maxdepth 5 -type f -printf '%p %s\n' | sort >"../created_files.txt"
grep -hE 'config\.yaml|mpv\.conf|subscriptions|yt_api|main\.qml|backend|perl_lib|openat|newfstatat|mkdir' ../strace* >"../interesting_file_syscalls.txt" || true
sed -n '1,240p' "../interesting_file_syscalls.txt"
