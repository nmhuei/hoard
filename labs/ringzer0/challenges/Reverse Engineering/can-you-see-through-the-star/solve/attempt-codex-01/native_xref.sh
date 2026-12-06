#!/usr/bin/env bash
set -euo pipefail

cd /work
exe="solve/attempt-codex-01/extract/ff5749e901595df1b04c3055d64df615.exe"
out="solve/attempt-codex-01/native"
mkdir -p "$out"

echo "[rabin-info]"
rabin2 -I "$exe" | tee "$out/rabin_info.txt"

echo "[rabin-strings]"
rabin2 -zz "$exe" | tee "$out/rabin_strings.txt" | sed -n '1,220p'

echo "[rabin-imports]"
rabin2 -i "$exe" | tee "$out/rabin_imports.txt" | sed -n '1,220p'

echo "[r2-analysis]"
r2 -q -e scr.color=false -e anal.hasnext=true -A "$exe" <<'R2' | tee "$out/r2_keydump.txt"
aaa
izz~FLAG,Generate,masked,Crack,button
afl
axt @@ str.FLAG-
axt @@ str.Generate_Flag
s entry0
pdf
s 0x00401000
pd 700
R2
