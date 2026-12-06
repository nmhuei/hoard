#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p disk_analysis
img=proton_files/of.img

echo "=== file/sha ==="
file "$img"
sha256sum "$img"

echo "=== partition tables ==="
fdisk -l "$img" | tee disk_analysis/fdisk.txt || true
parted -s "$img" unit s print | tee disk_analysis/parted.txt || true
mmls "$img" | tee disk_analysis/mmls.txt || true

echo "=== global flag strings ==="
strings -a -n 5 "$img" | tee disk_analysis/of.strings.txt | grep -aE 'NHNC\\{|flag|Kira|kira|password|secret|note|0x0|Death|death|LUKS|BitLocker|Veracrypt|TrueCrypt' || true

echo "=== fsstat/fls ==="
while read -r start desc; do
  [ -n "$start" ] || continue
  echo "--- offset $start $desc ---"
  fsstat -o "$start" "$img" > "disk_analysis/fsstat_${start}.txt" 2>&1 || true
  fls -r -p -o "$start" "$img" > "disk_analysis/fls_${start}.txt" 2>&1 || true
  sed -n '1,120p' "disk_analysis/fsstat_${start}.txt" || true
  grep -aiE 'flag|NHNC|kira|note|secret|password|png|txt|zip|7z|jpg|jpeg|pdf|doc' "disk_analysis/fls_${start}.txt" || true
done <<'EOF'
2048 p1
EOF
