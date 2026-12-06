#!/usr/bin/env bash
set -euo pipefail

cd /work
bin="extracted/922cb8ea8a0ef26b7cd18388b10fd70d"
readelf -h "$bin" > elf_header.txt
readelf -sW "$bin" > elf_symbols.txt
readelf -rW "$bin" > elf_relocs.txt
objdump -d -Mintel "$bin" > elf_disasm.txt
objdump -s -j .rodata "$bin" > elf_rodata.txt
nm -an "$bin" > elf_nm.txt
{
  echo "== symbols of interest =="
  grep -Ei ' main$|scanf|printf|puts|strcmp|memcmp|strlen' elf_symbols.txt || true
  echo
  echo "== nm functions =="
  grep -E ' [Tt] ' elf_nm.txt || true
  echo
  echo "== main disassembly =="
  objdump -d -Mintel "$bin" --disassemble=main || true
  echo
  echo "== rodata =="
  cat elf_rodata.txt
} | tee static_summary.txt
