#!/bin/sh
set -eu

cd /work
mkdir -p solve/attempt-codex-01/extracted
unzip -o handout/966b688defd2819d8354f08b821dc349.zip -d solve/attempt-codex-01/extracted

echo "== extracted files =="
find solve/attempt-codex-01/extracted -maxdepth 3 -type f -print

echo "== file types =="
find solve/attempt-codex-01/extracted -type f -exec file {} \;

echo "== strings =="
find solve/attempt-codex-01/extracted -type f -maxdepth 3 -print | while IFS= read -r f; do
  echo "-- $f --"
  strings -a "$f" | sed -n '1,200p'
done
