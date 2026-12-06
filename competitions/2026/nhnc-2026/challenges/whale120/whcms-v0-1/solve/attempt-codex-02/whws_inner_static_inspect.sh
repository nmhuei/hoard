#!/usr/bin/env bash
set -euo pipefail

ATTEMPT="solve/attempt-codex-02"
BIN="$ATTEMPT/work/whws-inner/whws_inner.elf"
OUT="$ATTEMPT/work/whws-inner-static"

rm -rf "$OUT"
mkdir -p "$OUT"

if [ ! -f "$BIN" ]; then
  echo "missing $BIN; run extract_whws_inner.py first" >&2
  exit 2
fi

file "$BIN" | tee "$OUT/file.txt"
sha256sum "$BIN" | tee "$OUT/sha256.txt"
readelf -h "$BIN" > "$OUT/readelf-h.txt" 2>&1 || true
readelf -S "$BIN" > "$OUT/readelf-S.txt" 2>&1 || true
readelf -sW "$BIN" > "$OUT/readelf-symbols.txt" 2>&1 || true
readelf -rW "$BIN" > "$OUT/readelf-relocs.txt" 2>&1 || true
strings -a -t x "$BIN" > "$OUT/strings-tx.txt"
objdump -M intel -d "$BIN" > "$OUT/objdump-d.txt" 2>&1 || true

{
  echo "== focus strings =="
  for p in \
    '"type"' "auth" "message" "process" "admin" "whale" "member" \
    "not allowed" "auth required" "unknown type" "bad request" "ready" \
    "token" "username" "role" "ffmpeg" "readflag" "small.jpg" "PATH="; do
    echo "-- $p"
    grep -F -n "$p" "$OUT/strings-tx.txt" || true
  done
} | tee "$OUT/focus-strings.txt"

if command -v r2 >/dev/null 2>&1; then
  r2 -q -e bin.relocs.apply=true -e bin.cache=true -A \
    -c 'izz' \
    -c 'axt @@ str.*' \
    -c 'afl' \
    -c 'q' "$BIN" > "$OUT/r2-analysis.txt" 2>&1 || true
fi

python3 "$ATTEMPT/whws_inner_static_summarize.py" "$OUT" | tee "$OUT/summary.txt"
