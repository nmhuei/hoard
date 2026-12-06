#!/usr/bin/env bash
set -euo pipefail

cd /work
bin="solve/attempt-codex-01/extract/IntelligentSoftware"
out="solve/attempt-codex-01"

echo "[+] checksec/readelf"
(checksec --file="$bin" || true) 2>&1 | tee "$out/checksec.txt"
readelf -a "$bin" > "$out/readelf.txt"
nm -an "$bin" > "$out/nm.txt"
objdump -d -Mintel "$bin" > "$out/objdump.txt"
objdump -s -j .rodata "$bin" > "$out/rodata.txt"

echo "[+] symbols"
grep -E ' get_flag| main| malloc| free| puts| printf' "$out/nm.txt" || true
echo "[+] rodata"
cat "$out/rodata.txt"
echo "[+] main disasm"
awk '/<main>:/,/^$/' "$out/objdump.txt"
echo "[+] get_flag disasm"
awk '/<get_flag>:/,/^$/' "$out/objdump.txt"

echo "[+] sandbox smoke runs"
chmod +x "$bin"
for input in "" "A" "AAAA" "1" "FLAG"; do
  echo "--- input: $input"
  printf '%s\n' "$input" | timeout 2 "$bin" || true
done
