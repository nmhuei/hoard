#!/usr/bin/env bash
set -euo pipefail

attempt_dir="$(cd "$(dirname "$0")" && pwd)"
wasm="$attempt_dir/direct_semicolon/12.body"
out_dir="$attempt_dir/wasm_analysis"
mkdir -p "$out_dir"

file "$wasm" | tee "$out_dir/file.txt"
xxd "$wasm" > "$out_dir/auth_component.hex"

if command -v wasm2wat >/dev/null 2>&1; then
  wasm2wat "$wasm" -o "$out_dir/auth_component.wat" || true
fi
if command -v wasm-objdump >/dev/null 2>&1; then
  wasm-objdump -x "$wasm" > "$out_dir/wasm_objdump_x.txt" || true
  wasm-objdump -d "$wasm" > "$out_dir/wasm_objdump_d.txt" || true
fi
if command -v wasm-decompile >/dev/null 2>&1; then
  wasm-decompile "$wasm" -o "$out_dir/auth_component.decompiled" || true
fi

printf '\nGenerated files:\n'
find "$out_dir" -maxdepth 1 -type f -print | sort
printf '\nStrings:\n'
strings -a "$wasm" | tee "$out_dir/strings.txt"
