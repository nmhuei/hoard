#!/usr/bin/env bash
set -euo pipefail

cd /work
ATT="solve/attempt-codex-03"
mkdir -p "$ATT/disasm03"
objdump -M intel -d --start-address=0x402e80 --stop-address=0x403520 "$ATT/courier_payload.elf" > "$ATT/disasm03/main_gate_402e80_403520.txt"
objdump -M intel -d --start-address=0x4016b5 --stop-address=0x401a20 "$ATT/courier_payload.elf" > "$ATT/disasm03/heap_tape_helpers.txt"
objdump -M intel -d --start-address=0x4023f5 --stop-address=0x402e90 "$ATT/courier_payload.elf" > "$ATT/disasm03/main_pre_gate_4023f5_402e90.txt"
readelf -S "$ATT/courier_payload.elf" > "$ATT/disasm03/sections.txt"
strings -tx "$ATT/courier_payload.elf" > "$ATT/disasm03/strings.txt"
printf 'wrote %s\n' "$ATT/disasm03"
