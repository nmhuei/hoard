#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p static-tool-audit

{
  echo "== tools =="
  for t in cppcheck flawfinder clang++ g++; do
    if command -v "$t" >/dev/null 2>&1; then
      echo "$t: $(command -v "$t")"
      "$t" --version 2>&1 | head -n 2 || true
    else
      echo "$t: missing"
    fi
  done
} > static-tool-audit/tools.txt

if command -v cppcheck >/dev/null 2>&1; then
  cppcheck --enable=all --inconclusive --std=c++17 \
    -Isrc/services/proxy/include \
    --suppress=missingIncludeSystem \
    src/services/proxy/src src/services/proxy/include \
    > static-tool-audit/cppcheck.stdout 2> static-tool-audit/cppcheck.stderr || true
else
  echo "cppcheck missing" > static-tool-audit/cppcheck.stderr
fi

if command -v flawfinder >/dev/null 2>&1; then
  flawfinder --quiet --dataonly --context src/services/proxy \
    > static-tool-audit/flawfinder.txt 2>&1 || true
else
  echo "flawfinder missing" > static-tool-audit/flawfinder.txt
fi

if command -v g++ >/dev/null 2>&1; then
  g++ -std=c++17 -fanalyzer -Wall -Wextra -Wpedantic \
    -Isrc/services/proxy/include -Isrc/services/proxy/vendor/zlib \
    -c src/services/proxy/src/policy/policy.cpp \
    -o static-tool-audit/policy.analyzer.o \
    > static-tool-audit/gcc_policy.stdout 2> static-tool-audit/gcc_policy.stderr || true
  g++ -std=c++17 -fanalyzer -Wall -Wextra -Wpedantic \
    -Isrc/services/proxy/include -Isrc/services/proxy/vendor/zlib \
    -c src/services/proxy/src/http/message.cpp \
    -o static-tool-audit/message.analyzer.o \
    > static-tool-audit/gcc_message.stdout 2> static-tool-audit/gcc_message.stderr || true
  g++ -std=c++17 -fanalyzer -Wall -Wextra -Wpedantic \
    -Isrc/services/proxy/include -Isrc/services/proxy/vendor/zlib \
    -c src/services/proxy/src/main.cpp \
    -o static-tool-audit/main.analyzer.o \
    > static-tool-audit/gcc_main.stdout 2> static-tool-audit/gcc_main.stderr || true
fi

python3 - <<'PY'
from pathlib import Path
import json

base = Path("static-tool-audit")
interesting = {}
for path in sorted(base.glob("*")):
    if path.suffix == ".o":
        continue
    text = path.read_text(errors="replace")
    lines = []
    for line in text.splitlines():
        low = line.lower()
        if any(k in low for k in ["error", "warning", "memcpy", "overflow", "null", "bounds", "leak", "uninit", "danger", "style", "performance", "portability"]):
            lines.append(line)
    interesting[path.name] = lines[:200]

Path("static_tool_audit_summary.json").write_text(json.dumps(interesting, indent=2, sort_keys=True))
print(json.dumps(interesting, indent=2, sort_keys=True))
PY
