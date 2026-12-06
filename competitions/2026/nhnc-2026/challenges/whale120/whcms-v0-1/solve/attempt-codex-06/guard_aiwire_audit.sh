#!/usr/bin/env bash
set -euo pipefail

cd /work
ATT="solve/attempt-codex-06"
BIN="$ATT/whws_inner.elf"
OUT="$ATT/guard_aiwire"
mkdir -p "$OUT/sections"

readelf -W -S "$BIN" > "$OUT/sections.txt"
readelf -W -x .whcms.aiwire "$BIN" > "$OUT/sections/whcms_aiwire.hex" 2>&1 || true
readelf -W -x .whcms.shape "$BIN" > "$OUT/sections/whcms_shape.hex" 2>&1 || true
readelf -W -x .whcms.shell "$BIN" > "$OUT/sections/whcms_shell.hex" 2>&1 || true
readelf -W -x .whcms.vm2 "$BIN" > "$OUT/sections/whcms_vm2.hex" 2>&1 || true
for n in $(seq -w 0 15); do
  readelf -W -x ".whcms.ai.$n" "$BIN" > "$OUT/sections/whcms_ai_$n.hex" 2>&1 || true
done

if command -v r2 >/dev/null 2>&1; then
  for addr in 0x2d40 0x2e60 0x2f30 0x5d56 0x5d88; do
    r2 -2 -A -q -c 'e scr.color=false' -c "s $addr" -c 'pdf' -c 'q' "$BIN" \
      > "$OUT/disasm_$addr.txt" 2>&1 || true
  done
  r2 -2 -A -q \
    -c 'e scr.color=false' \
    -c 'axt @ 0x12020' \
    -c 'axt @ section..whcms.aiwire' \
    -c 'axt @ section..whcms.shape' \
    -c 'q' "$BIN" > "$OUT/r2_xrefs.txt" 2>&1 || true
fi

python3 "$ATT/summarize_guard_aiwire.py"
