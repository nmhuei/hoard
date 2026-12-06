#!/usr/bin/env bash
set -euo pipefail

ATTEMPT="solve/attempt-codex-02"
BIN="$ATTEMPT/work/handout-extract/dist/bin/whws"
OUT="$ATTEMPT/work/whws-static-state"

rm -rf "$OUT"
mkdir -p "$OUT"

if [ ! -f "$BIN" ]; then
  echo "missing $BIN" >&2
  exit 2
fi

{
  echo "== file =="
  file "$BIN" || true
  echo
  echo "== sha256 =="
  sha256sum "$BIN" || true
  echo
  echo "== tools =="
  for t in readelf objdump strings rabin2 r2; do
    if command -v "$t" >/dev/null 2>&1; then echo "$t: $(command -v "$t")"; else echo "$t: missing"; fi
  done
} | tee "$OUT/summary.txt"

readelf -h "$BIN" > "$OUT/readelf-h.txt" 2>&1 || true
readelf -S "$BIN" > "$OUT/readelf-S.txt" 2>&1 || true
readelf -sW "$BIN" > "$OUT/readelf-symbols.txt" 2>&1 || true
readelf -rW "$BIN" > "$OUT/readelf-relocs.txt" 2>&1 || true

strings -a -t x "$BIN" > "$OUT/strings-tx.txt"
strings -a "$BIN" > "$OUT/strings.txt"

PATTERNS=(
  "not allowed"
  "auth required"
  "unknown type"
  "bad request"
  "\"type\""
  "process"
  "message"
  "auth"
  "ready"
  "member"
  "admin"
  "whale"
  "ffmpeg"
  "readflag"
)

{
  echo "== literal offsets =="
  for p in "${PATTERNS[@]}"; do
    echo "-- $p"
    grep -F -n "$p" "$OUT/strings-tx.txt" || true
  done
} | tee "$OUT/literal-offsets.txt"

objdump -M intel -d "$BIN" > "$OUT/objdump-d.txt" 2>&1 || true
objdump -M intel -D "$BIN" > "$OUT/objdump-D.txt" 2>&1 || true

{
  echo "== nearby string table windows =="
  for p in "${PATTERNS[@]}"; do
    echo "### $p"
    grep -F -B8 -A8 "$p" "$OUT/strings-tx.txt" || true
  done
} > "$OUT/string-windows.txt"

if command -v rabin2 >/dev/null 2>&1; then
  rabin2 -I "$BIN" > "$OUT/rabin2-I.txt" 2>&1 || true
  rabin2 -S "$BIN" > "$OUT/rabin2-S.txt" 2>&1 || true
  rabin2 -zz "$BIN" > "$OUT/rabin2-zz.txt" 2>&1 || true
fi

if command -v r2 >/dev/null 2>&1; then
  r2 -Aq -c 'aaa' -c 'iz~not allowed' -c 'iz~auth required' -c 'iz~unknown type' -c 'iz~bad request' -c 'axt @@ str.*' -c 'q' "$BIN" > "$OUT/r2-string-xrefs.txt" 2>&1 || true
  r2 -Aq -c 'afl' -c 'q' "$BIN" > "$OUT/r2-functions.txt" 2>&1 || true
fi

python3 "$ATTEMPT/whws_static_state_summarize.py" "$OUT" | tee "$OUT/state-summary.txt"
