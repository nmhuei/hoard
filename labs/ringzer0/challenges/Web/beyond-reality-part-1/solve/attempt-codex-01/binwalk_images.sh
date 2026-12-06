#!/bin/sh
set -eu
cd "$(dirname "$0")"
for f in image*_q100.jpg; do
  echo "== $f"
  binwalk "$f" || true
done
