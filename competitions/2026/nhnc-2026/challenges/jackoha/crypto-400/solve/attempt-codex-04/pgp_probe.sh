#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
out="pgp_probe_report.txt"
: > "$out"
find candidates interleaved_candidates -maxdepth 1 -type f -name '*.bin' -print0 |
  while IFS= read -r -d '' f; do
    desc="$(file -b "$f" || true)"
    case "$desc" in
      *OpenPGP*)
        {
          echo "== $f =="
          echo "file: $desc"
          if command -v gpg >/dev/null 2>&1; then
            { gpg --list-packets "$f" 2>&1 || true; } | head -80
          else
            echo "gpg unavailable"
          fi
          echo
        } >> "$out"
        ;;
    esac
  done
echo "$out"
