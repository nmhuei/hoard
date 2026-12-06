#!/usr/bin/env bash
set -euo pipefail

root="/work"
attempt="$root/solve/attempt-codex-01"
raw="$attempt/work/ewf/disk.raw"
out="$attempt/work/ads"
mkdir -p "$out"

if [ ! -f "$raw" ]; then
  apt-get update >/tmp/apt-update.log
  DEBIAN_FRONTEND=noninteractive apt-get install -y ewf-tools sleuthkit >/tmp/apt-install.log
  e01="$attempt/work/extract/0b02119984a7cee0ba83d55425b9491f.E01"
  mkdir -p "$attempt/work/ewf"
  ewfexport -f raw -t "$attempt/work/ewf/image" -u "$e01" >/tmp/ewfexport.log
  mv "$attempt/work/ewf/image.raw" "$raw"
fi

echo "== ADS directory entries =="
fls -rp -o 0 "$raw" | grep -a ':flag.txt' | tee "$out/ads_entries.txt"

echo "== extract known ADS streams =="
for spec in \
  '47-128-7|4_Dinosaure.txt_flag.txt' \
  '55-128-2|recycle_R2N8R8J.txt_flag.txt'
do
  inode="${spec%%|*}"
  name="${spec##*|}"
  echo "-- icat $inode -> $name"
  icat -o 0 "$raw" "$inode" | tee "$out/$name"
  echo
  xxd -g1 "$out/$name"
done

echo "== normalized candidate scan =="
grep -aEio 'flag-[0-9a-f]+' "$out"/* | tee "$out/candidates.txt"
