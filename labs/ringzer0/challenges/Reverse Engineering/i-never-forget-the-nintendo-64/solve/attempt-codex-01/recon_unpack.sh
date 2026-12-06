#!/usr/bin/env bash
set -euo pipefail

cd /work
mkdir -p extracted
sha256sum challenge.zip | tee recon_sha256.txt
unzip -o challenge.zip -d extracted | tee recon_unzip.txt
find extracted -maxdepth 3 -type f -print0 | xargs -0 -I{} sh -c 'printf "\n== %s ==\n" "$1"; file "$1"; ls -l "$1"' sh {} | tee recon_files.txt
find extracted -maxdepth 3 -type f -print0 | xargs -0 strings -a -n 4 > recon_strings_all.txt || true
grep -aEin 'FLAG-|flag|ring|zer0|nintendo|n64|password|key|secret' recon_strings_all.txt | tee recon_strings_hits.txt || true
