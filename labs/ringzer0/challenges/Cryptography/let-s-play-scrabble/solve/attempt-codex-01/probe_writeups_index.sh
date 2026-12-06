#!/usr/bin/env bash
set -euo pipefail

outdir="$(dirname "$0")/writeups_index_probe"
mkdir -p "$outdir"

urls=(
  'https://ringzer0ctf.com/writeups'
  'https://ringzer0ctf.com/writeups?search=scrabble'
  'https://ringzer0ctf.com/writeups?search=Scrabble'
  'https://ringzer0ctf.com/writeups?challenge=300'
  'https://ringzer0ctf.com/writeups/300'
  'https://ringzer0ctf.com/writeups?page=1'
  'https://ringzer0ctf.com/writeups?page=2'
  'https://ringzer0ctf.com/writeups?page=3'
  'https://ringzer0ctf.com/writeups?lite=1'
)

i=0
for url in "${urls[@]}"; do
  name="$(printf '%02d_%s' "$i" "$url" | sed 's#[^A-Za-z0-9_.-]#_#g' | cut -c1-140)"
  body="$outdir/$name.body"
  headers="$outdir/$name.headers"
  curl -L -sS -A 'Mozilla/5.0' -D "$headers" "$url" -o "$body"
  printf '[%02d] %s bytes=%s\n' "$i" "$url" "$(wc -c < "$body")"
  perl -0777 -ne 'while(/.{0,120}(?:Scrabble|challenges\/wu\/300|10163|10176|10476|12352|ch300|dysleixa_300|Lets_Play_Scrabble).{0,220}/gis){$m=$&;$m=~s/\s+/ /g; print "  $m\n"}' "$body" | head -20
  i=$((i + 1))
done
