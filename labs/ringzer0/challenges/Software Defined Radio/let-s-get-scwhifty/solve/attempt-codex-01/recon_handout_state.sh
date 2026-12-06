#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
echo "PWD=$PWD"
echo "== meta =="
sed -n '1,80p' meta.yml
echo "== README handout refs =="
sed -n '/^## Handout/,$p' README.md | sed -n '1,80p'
echo "== files =="
find . -maxdepth 4 -type f -printf '%p %s bytes\n' 2>/dev/null | sort || find . -maxdepth 4 -type f -print | sort
