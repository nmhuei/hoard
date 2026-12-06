#!/usr/bin/env bash
set -euo pipefail

OUT=/work/solve/attempt-codex-06/anti_debug_trace_probe
INNER=/tmp/codex06-antidebug-whws
PUB=/work/solve/attempt-codex-03/docker_runtime_samples/run-0/config/uov_public.bin

rm -rf "$OUT"
mkdir -p "$OUT"
cp /work/solve/attempt-codex-06/whws_inner.elf "$INNER"
chmod 755 "$INNER"

set +e
PUBLIC_KEY_PATH="$PUB" WS_SOCKET_PATH="$OUT/qemu.sock" timeout 3s qemu-x86_64 -strace "$INNER" \
  >"$OUT/qemu.stdout" 2>"$OUT/qemu.strace"
echo $? > "$OUT/qemu.rc"

PUBLIC_KEY_PATH="$PUB" WS_SOCKET_PATH="$OUT/strace.sock" timeout 3s strace -f -o "$OUT/strace.log" "$INNER" \
  >"$OUT/strace.stdout" 2>"$OUT/strace.stderr"
echo $? > "$OUT/strace.rc"
set -e

python3 /work/solve/attempt-codex-06/summarize_anti_debug_trace_probe.py
