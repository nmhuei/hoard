#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

BIN="solve/attempt-codex-03/whws_inner/whws_inner.elf"
OUT="solve/attempt-codex-03/whws_inner_static/handler_dump.txt"

r2 -e scr.color=false -e bin.cache=true -Aqc '
pdf @ 0x4150
pdf @ 0x3280
pdf @ 0x3a20
pdf @ 0x3c60
pdf @ 0x3f20
pdf @ 0x5e10
' "$BIN" > "$OUT" 2>&1 || true

sed -n '1,360p' "$OUT"
