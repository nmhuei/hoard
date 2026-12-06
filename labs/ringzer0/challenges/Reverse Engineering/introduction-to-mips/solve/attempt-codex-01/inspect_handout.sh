#!/usr/bin/env bash
set -euo pipefail

cd /work
mkdir -p solve/attempt-codex-01/work
cd solve/attempt-codex-01/work
rm -rf extracted
mkdir extracted
unzip -o ../../../handout/dbbaf2eedcd6b27bbc205fb3a2b97ecf.zip -d extracted
find extracted -maxdepth 3 -type f -print -exec file {} \;
for f in $(find extracted -type f); do
  echo "===== strings: $f ====="
  strings -a "$f" | sed -n '1,220p'
done
