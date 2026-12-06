#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p logs
{
  echo "== il2cpp tools =="
  for t in Il2CppDumper il2cppdumper il2cppinspector il2cpp_header_to_ghidra.py ghidra_analyzeHeadless radare2 r2 rabin2 strings objdump llvm-objdump; do
    printf "%-28s" "$t"
    command -v "$t" || true
  done
  echo
  echo "== python packages of interest =="
  python3 - <<'PY'
mods = ["lief", "pefile", "capstone", "r2pipe", "UnityPy"]
for m in mods:
    try:
        __import__(m)
        print(m, "ok")
    except Exception as e:
        print(m, "missing", type(e).__name__)
PY
} | tee logs/tool_probe.txt
