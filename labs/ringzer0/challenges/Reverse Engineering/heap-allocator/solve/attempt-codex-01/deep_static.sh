#!/usr/bin/env bash
set -euo pipefail

cd /work
bin="solve/attempt-codex-01/extract/IntelligentSoftware"
out="solve/attempt-codex-01"

echo "[+] sections"
readelf -S "$bin" | tee "$out/sections.txt"
echo "[+] program headers"
readelf -l "$bin" | tee "$out/program_headers.txt"
echo "[+] writable sections dumps"
for sec in .data .bss .got .got.plt .init_array .fini_array .dynamic; do
  echo "--- $sec"
  objdump -s -j "$sec" "$bin" 2>/dev/null || true
done | tee "$out/writable_dumps.txt"
echo "[+] all strings with offsets"
strings -a -tx "$bin" | tee "$out/strings_offsets.txt"
echo "[+] full symbols around 0x601000"
grep -E '6010|600|4006|4007|4008' "$out/nm.txt" || true
echo "[+] disasm all funcs"
for sym in _init _start deregister_tm_clones register_tm_clones __do_global_dtors_aux frame_dummy main __libc_csu_init __libc_csu_fini get_flag _fini; do
  echo "--- $sym"
  awk "/<$sym>:/,/^$/" "$out/objdump.txt"
done
