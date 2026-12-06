#!/usr/bin/env bash
set -euo pipefail

echo "[tooling]"
for bin in sqlcmd tsql sqsh isql nc nmap python3; do
  if command -v "$bin" >/dev/null 2>&1; then
    printf '%s=%s\n' "$bin" "$(command -v "$bin")"
  else
    printf '%s=missing\n' "$bin"
  fi
done

echo "[python modules]"
python3 - <<'PY'
mods = ["pymssql", "pyodbc", "sqlalchemy", "impacket", "tds"]
for mod in mods:
    try:
        __import__(mod)
        print(f"{mod}=ok")
    except Exception as exc:
        print(f"{mod}=missing:{type(exc).__name__}")
PY
