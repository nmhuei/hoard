#!/bin/sh
set -eu

BIN="/work/solve/attempt-codex-01/extracted/chal/share/chal"
OUT="/work/solve/attempt-codex-01/deep"
mkdir -p "$OUT"

echo "[program-headers]"
readelf -l "$BIN" | tee "$OUT/readelf_l.txt" || true

echo "[dynamic]"
readelf -d "$BIN" | tee "$OUT/readelf_d.txt" || true

echo "[r2]"
if command -v r2 >/dev/null 2>&1; then
  r2 -2 -A -q -c 'e scr.color=false' -c 'iI' -c 'afl' -c 'pdf @ entry0' -c 'izz' "$BIN" | tee "$OUT/r2.txt"
else
  echo "no r2"
fi

echo "[python-elftools-segments]"
python3 - <<'PY'
from pathlib import Path
p=Path("/work/solve/attempt-codex-01/extracted/chal/share/chal")
b=p.read_bytes()
print("size", len(b))
print("entry_off_guess", hex(0x1130))
for off in [0x1000,0x1130,0x1140,0x1200,0x1300,0x1400,0x1500]:
    print("OFF",hex(off), b[off:off+64].hex())
PY
