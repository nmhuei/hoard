#!/usr/bin/env bash
set -euo pipefail

ROOT=/work
ATT="$ROOT/solve/attempt-codex-01"
OUT="$ATT/out"
ZIP="$ROOT/handout/2ab1a5fef5bb723ac5cde7724270de50.zip"

rm -rf "$OUT"
mkdir -p "$OUT/unzip" "$OUT/derived"

unzip -o "$ZIP" -d "$OUT/unzip" >/tmp/unzip.log
cp /tmp/unzip.log "$OUT/unzip.log"

find "$OUT/unzip" -maxdepth 3 -type f -print0 | while IFS= read -r -d '' f; do
  echo "== $f =="
  file "$f"
  ls -l "$f"
done | tee "$OUT/file_listing.txt"

audio=$(find "$OUT/unzip" -type f | head -n 1)
echo "$audio" > "$OUT/audio_path.txt"

ffprobe -hide_banner "$audio" > "$OUT/ffprobe.txt" 2>&1 || true
mediainfo "$audio" > "$OUT/mediainfo.txt" 2>&1 || true
exiftool "$audio" > "$OUT/exiftool.txt" 2>&1 || true
strings -a "$audio" > "$OUT/strings.txt" || true

ffmpeg -y -hide_banner -loglevel warning -i "$audio" "$OUT/derived/original.wav"
ffmpeg -y -hide_banner -loglevel warning -i "$OUT/derived/original.wav" -af areverse "$OUT/derived/reverse.wav"
ffmpeg -y -hide_banner -loglevel warning -i "$OUT/derived/original.wav" -af "asetrate=44100*0.5,aresample=44100" "$OUT/derived/slow_half.wav" || true
ffmpeg -y -hide_banner -loglevel warning -i "$OUT/derived/original.wav" -af "asetrate=44100*2,aresample=44100" "$OUT/derived/fast_double.wav" || true
ffmpeg -y -hide_banner -loglevel warning -i "$OUT/derived/reverse.wav" -af "asetrate=44100*0.5,aresample=44100" "$OUT/derived/reverse_slow_half.wav" || true
ffmpeg -y -hide_banner -loglevel warning -i "$OUT/derived/reverse.wav" -af "asetrate=44100*2,aresample=44100" "$OUT/derived/reverse_fast_double.wav" || true

for wav in "$OUT"/derived/*.wav; do
  base=$(basename "$wav" .wav)
  sox "$wav" -n stat > "$OUT/derived/$base.sox_stat.txt" 2>&1 || true
  sox "$wav" -n spectrogram -o "$OUT/derived/$base.spectrogram.png" || true
done

echo "Analysis output: $OUT"
