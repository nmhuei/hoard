#!/usr/bin/env bash
set -euo pipefail

cd /work
BIN=solve/attempt-codex-01/extracted/polys
LIBC=solve/attempt-codex-01/extracted/libc.so.6
LD=solve/attempt-codex-01/extracted/ld-linux-x86-64.so.2

echo '== files =='
file "$BIN" "$LIBC" "$LD"
echo

echo '== checksec =='
checksec --file="$BIN" || true
echo

echo '== dynamic =='
readelf -W -l "$BIN" | sed -n '1,120p'
echo
readelf -W -s "$BIN" | grep -E 'FUNC|OBJECT' | sed -n '1,160p'
echo

echo '== strings =='
strings -a "$BIN" | sed -n '1,240p'
echo

echo '== bundled scripts =='
sed -n '1,200p' solve/attempt-codex-01/extracted/Dockerfile
echo '--- compose ---'
sed -n '1,120p' solve/attempt-codex-01/extracted/docker-compose.yml
echo '--- start ---'
sed -n '1,120p' solve/attempt-codex-01/extracted/start.sh
