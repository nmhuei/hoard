#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

BIN="solve/attempt-codex-03/whws_inner/whws_inner.elf"
OUT="solve/attempt-codex-03/whws_inner_static/xref_focus.txt"

r2 -e scr.color=false -Aqc '
axt 0xa330
axt 0xb280
axt 0xb310
axt 0xb2e0
axt 0xc5a8
axt 0xc5f8
axt 0xc630
pdf @ main
pdf @ 0x2a10
pdf @ 0x2bc0
pdf @ 0x36f0
pdf @ 0x44d0
pdf @ 0x4d00
pdf @ 0x5150
pdf @ 0x56a0
' "$BIN" > "$OUT" 2>&1 || true

sed -n '1,260p' "$OUT"
