#!/usr/bin/env bash
set -euo pipefail
cd /work
ATTEMPT='competitions/ringzer0/challenges/Pwnage Linux/remote-auth/solve/attempt-codex-01'
OUT="$ATTEMPT/intake_cookie_path_probe.out"
: > "$OUT"
{
  echo "== workspace cookie/intake env references, excluding session logs =="
  rg -n --hidden --no-ignore -S "PHPSESSID|RINGZER0|ringzer0.*cookie|--cookie|download_automation" \
    toolkit competitions/ringzer0 .claude .codex 2>/dev/null \
    -g '!**/session.log' -g '!**/fetch-*.body' -g '!**/*.png' -g '!**/*.zip' || true
  echo "== likely non-secret helper files =="
  find . -maxdepth 5 -type f \( -iname '*ringzer0*' -o -iname '*cookie*' -o -iname '*ctfd*' -o -iname '*platform*' \) \
    -not -path '*/Library/*' -not -path '*/.git/*' -print 2>/dev/null || true
} | tee "$OUT"
