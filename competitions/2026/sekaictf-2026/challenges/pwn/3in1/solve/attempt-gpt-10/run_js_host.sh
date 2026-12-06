#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
rootfs="$here/.cache/initramfs"
exec "$rootfs/lib64/ld-linux-x86-64.so.2" \
  --library-path "$rootfs/usr/lib/ladybird" \
  "$rootfs/usr/bin/js.real" --disable-ansi-colors "$@"
