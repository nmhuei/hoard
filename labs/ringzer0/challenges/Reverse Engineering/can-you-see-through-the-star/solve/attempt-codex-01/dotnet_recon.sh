#!/usr/bin/env bash
set -euo pipefail

cd /work
exe="solve/attempt-codex-01/extract/ff5749e901595df1b04c3055d64df615.exe"
out="solve/attempt-codex-01/dotnet"
mkdir -p "$out"

echo "[tooling]"
for t in monodis pedump ikdasm ilspycmd strings exiftool binwalk 7z python3; do
  command -v "$t" && "$t" --version 2>&1 | head -5 || true
done

echo "[pe-dotnet]"
pedump "$exe" > "$out/pedump.txt" 2>&1 || true
sed -n '1,220p' "$out/pedump.txt"

echo "[monodis-assembly]"
monodis --assembly "$exe" > "$out/assembly.txt" 2>&1 || true
cat "$out/assembly.txt"

echo "[monodis-typedef]"
monodis --typedef "$exe" > "$out/typedef.txt" 2>&1 || true
cat "$out/typedef.txt"

echo "[monodis-method]"
monodis --method "$exe" > "$out/method.txt" 2>&1 || true
sed -n '1,260p' "$out/method.txt"

echo "[monodis-full]"
monodis "$exe" > "$out/full.il" 2>&1 || true
grep -nE "FLAG|flag|password|Button|Click|Text|YesNoMaybe|Form1|crackme|Mouse|Key|Star|star|MD5|SHA|Base64|Convert|Equals|==|Wrong|Correct" "$out/full.il" | head -300 || true

echo "[resources]"
monodis --mresources "$exe" > "$out/mresources.txt" 2>&1 || true
cat "$out/mresources.txt"
