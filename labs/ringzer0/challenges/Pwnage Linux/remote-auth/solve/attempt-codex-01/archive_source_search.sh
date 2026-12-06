#!/usr/bin/env bash
set -euo pipefail
ROOT=/work/competitions/ringzer0/challenges/Pwnage\ Linux/remote-auth
CTF=/work
if [ -d /work/solve/attempt-codex-01 ]; then
  ROOT=/work
fi
OUT="$ROOT/solve/attempt-codex-01/archive_source_search.out"
: > "$OUT"
{
  echo "== exact local text hits =="
  rg -n --hidden --no-ignore -S \
    "5925aa85f2884be6e84cda12342d4d2b|Remote Auth|Rao password|CRISCO Shell|Rao Management|chal_sploit01|10181" \
    "$CTF/competitions/ringzer0" "$CTF/reference" 2>/dev/null || true

  echo "== archive members with exact-ish names =="
  find "$CTF/competitions/ringzer0" "$CTF/reference" -type f \( -name '*.zip' -o -name '*.tar' -o -name '*.tar.gz' -o -name '*.tgz' \) 2>/dev/null |
  while IFS= read -r f; do
    case "$f" in
      *.zip)
        if unzip -l "$f" 2>/dev/null | rg -i "remote|auth|rao|crisco|sploit|181|5925"; then
          echo "-- $f"
        fi
        ;;
      *.tar|*.tar.gz|*.tgz)
        if tar -tf "$f" 2>/dev/null | rg -i "remote|auth|rao|crisco|sploit|181|5925"; then
          echo "-- $f"
        fi
        ;;
    esac
  done

  echo "== candidate binaries by strings =="
  find "$CTF/competitions/ringzer0" -type f -maxdepth 8 2>/dev/null |
  while IFS= read -r f; do
    if file "$f" 2>/dev/null | rg -q "ELF|executable|shared object"; then
      if strings -a "$f" 2>/dev/null | rg -q "CRISCO|Rao|Rao password|Management"; then
        echo "-- $f"
        strings -a "$f" | rg "CRISCO|Rao|password|flag|FLAG"
      fi
    fi
  done
} | tee -a "$OUT"
