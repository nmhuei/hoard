#!/bin/sh
set -eu

IMG='archlinux@sha256:d41d768e81cac3bede426e294ac5b2c55ed4bf697698c0f13ddd86b911f7f260'
OUT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)/libc"
mkdir -p "$OUT_DIR"

cid="$(docker create "$IMG" /bin/true)"
trap 'docker rm -f "$cid" >/dev/null 2>&1 || true' EXIT
docker cp "$cid:/usr/lib/libc.so.6" "$OUT_DIR/libc.so.6"
docker cp "$cid:/usr/lib/ld-linux-x86-64.so.2" "$OUT_DIR/ld-linux-x86-64.so.2"
file "$OUT_DIR/libc.so.6" "$OUT_DIR/ld-linux-x86-64.so.2"
