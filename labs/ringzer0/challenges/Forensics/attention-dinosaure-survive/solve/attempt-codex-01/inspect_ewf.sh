#!/usr/bin/env bash
set -euo pipefail

root="/work"
attempt="$root/solve/attempt-codex-01"
e01="$attempt/work/extract/0b02119984a7cee0ba83d55425b9491f.E01"
out="$attempt/work/ewf"
mkdir -p "$out"

echo "== tool availability =="
for t in ewfinfo ewfexport ewfmount mmls fsstat fls ils icat tsk_recover fiwalk; do
  printf "%-12s" "$t"
  command -v "$t" || true
done

echo "== ewfinfo =="
ewfinfo "$e01" || true

echo "== export raw =="
rm -f "$out/image.raw"
if command -v ewfexport >/dev/null 2>&1; then
  ewfexport -f raw -t "$out/image" -u "$e01"
  mv "$out/image.raw" "$out/disk.raw"
else
  echo "ewfexport missing"
  exit 1
fi
raw="$out/disk.raw"

echo "== raw file =="
ls -l "$raw"
file "$raw"
md5sum "$raw"
sha256sum "$raw"

echo "== partition table =="
mmls "$raw" || true

echo "== fs probes at common offsets =="
for off in 0 63 128 2048; do
  echo "-- offset sectors $off"
  fsstat -o "$off" "$raw" 2>&1 | sed -n '1,80p' || true
  fls -rp -o "$off" "$raw" 2>&1 | sed -n '1,160p' || true
done

echo "== strings flag-ish =="
strings -a -n 4 "$raw" | grep -aEi 'FLAG-|flag|ring|dino|survive|password|pass|\.pdf|\.txt|\.jpg|\.png' | head -300 || true

echo "== recover files offset 0 =="
rm -rf "$out/recovered"
mkdir -p "$out/recovered"
tsk_recover -a -o 0 "$raw" "$out/recovered" || true
find "$out/recovered" -maxdepth 5 -type f -print0 |
  while IFS= read -r -d '' f; do
    echo "-- recovered ${f#$out/recovered/}"
    ls -l "$f"
    file "$f"
    strings -a -n 4 "$f" | head -60 || true
  done
