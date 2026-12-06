#!/usr/bin/env bash
set -euo pipefail

GIF="solve/attempt-codex-01/work/extract/5411333e505440020a1799da6071851b.gif"
OUT="solve/attempt-codex-01/work/appended_rar"
RAR="$OUT/appended.rar"
mkdir -p "$OUT/extract"

off="$(python3 - <<'PY'
from pathlib import Path
p = Path("solve/attempt-codex-01/work/extract/5411333e505440020a1799da6071851b.gif")
d = p.read_bytes()
sig = b"Rar!\x1a\x07\x00"
i = d.find(sig)
if i < 0:
    raise SystemExit("RAR signature not found")
print(i)
PY
)"
echo "[*] rar_offset=$off"
dd if="$GIF" of="$RAR" bs=1 skip="$off" status=none
file "$RAR"
sha256sum "$RAR"

echo "[*] archive list"
if ! command -v unrar >/dev/null 2>&1 || ! unrar 2>&1 | head -1 | grep -q 'UNRAR'; then
  echo "[*] installing unrar in this throwaway sandbox container"
  apt-get update >/dev/null
  apt-get install -y unrar >/dev/null
fi
unrar l "$RAR" 2>&1

echo "[*] extract"
unrar x -o+ "$RAR" "$OUT/extract/" 2>&1

echo "[*] extracted files"
find "$OUT/extract" -type f -printf '%p\t%s bytes\n' | sort
find "$OUT/extract" -type f -print0 | while IFS= read -r -d '' f; do
  echo "--- $f"
  file "$f"
  sha256sum "$f"
  xxd -l 128 "$f" || true
done
