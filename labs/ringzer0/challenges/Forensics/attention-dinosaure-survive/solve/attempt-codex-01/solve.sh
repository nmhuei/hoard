#!/usr/bin/env bash
set -euo pipefail

nonce="${1:-${VERIFY_NONCE:-}}"
if [ -z "$nonce" ]; then
  echo "usage: $0 <nonce>" >&2
  exit 2
fi

root="/work"
attempt="$root/solve/attempt-codex-01"
zip="$root/handout/c7afb12d982f3683cc3b27233869157d.zip"
work="$attempt/repro"
mkdir -p "$work/extract" "$work/ewf"

if ! command -v ewfexport >/dev/null 2>&1 || ! command -v icat >/dev/null 2>&1; then
  apt-get update >/tmp/attention-dino-apt-update.log
  DEBIAN_FRONTEND=noninteractive apt-get install -y ewf-tools sleuthkit >/tmp/attention-dino-apt-install.log
fi

rm -rf "$work/extract"
mkdir -p "$work/extract" "$work/ewf"
unzip -oq "$zip" -d "$work/extract"
e01="$work/extract/0b02119984a7cee0ba83d55425b9491f.E01"
rm -f "$work/ewf/image.raw" "$work/ewf/disk.raw"
ewfexport -f raw -t "$work/ewf/image" -u "$e01" >/tmp/attention-dino-ewfexport.log
mv "$work/ewf/image.raw" "$work/ewf/disk.raw"

flag="$(icat -o 0 "$work/ewf/disk.raw" 47-128-7 | tr -d '\r\n')"
flag2="$(icat -o 0 "$work/ewf/disk.raw" 55-128-2 | tr -d '\r\n')"
if [ "$flag" != "$flag2" ]; then
  echo "stream mismatch: '$flag' vs '$flag2'" >&2
  exit 1
fi
case "$flag" in
  flag-[0-9a-f]*) ;;
  *) echo "unexpected flag format: $flag" >&2; exit 1 ;;
esac

echo "NONCE:$nonce"
echo "FLAG:$flag"
