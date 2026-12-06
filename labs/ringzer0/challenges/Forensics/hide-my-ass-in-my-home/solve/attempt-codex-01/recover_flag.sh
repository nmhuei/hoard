#!/usr/bin/env bash
set -euo pipefail

nonce="${1:?usage: recover_flag.sh NONCE}"
cd /work

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
unzip -qq handout/68789bfba0a2a675cab56db26e5d5bba.zip -d "$tmp/root"

swap="$tmp/root/.me.swp"
echo "NONCE=$nonce"
echo "SOURCE=.me.swp"
file "$swap"

raw="$(strings -a "$swap" | grep -Eo 'Flag-[[:alnum:]]+|FLAG-[[:alnum:]]+' | head -n 1)"
if [[ -z "$raw" ]]; then
  echo "ERROR=no-flag"
  exit 1
fi

echo "RAW_FLAG=$raw"
echo "NORMALIZED_FLAG=${raw/Flag-/FLAG-}"
echo "HEX_CONTEXT"
grep -abo "$raw" "$swap" | head -n 1 | while IFS=: read -r off _; do
  start=$(( off > 32 ? off - 32 : 0 ))
  dd if="$swap" bs=1 skip="$start" count=96 2>/dev/null | xxd -g1
done
