#!/usr/bin/env bash
set -euo pipefail

ROOT=/work
ATT="$ROOT/competitions/r3ctf-2026/challenges/Game/funnygame/solve/attempt-codex-01"
GAME="$ATT/extracted"
OUT="$ATT/cpp2il_out"
LOG="$ATT/logs/cpp2il.log"

mkdir -p "$OUT" "$ATT/logs"
rm -rf "$OUT"/*

cd "$ROOT"
tools/game/cpp2il/Cpp2IL \
  --game-path "$GAME" \
  --exe-name FunnyGame \
  --skip-analysis \
  --output-root "$OUT" \
  --verbose \
  >"$LOG" 2>&1

find "$OUT" -maxdepth 4 -type f | sort > "$ATT/logs/cpp2il_files.txt"
