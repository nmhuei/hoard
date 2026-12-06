#!/usr/bin/env bash
set -euo pipefail

pcap="work/inventory/extract/9c70d92df25f0c124f04eaa190f7aa65.pcap"
out="work/http"
rm -rf "$out"
mkdir -p "$out/objects" "$out/streams"

{
  echo "== tools =="
  command -v tshark || true
  tshark -v | head -n 3 || true
  echo
  echo "== endpoints =="
  tshark -r "$pcap" -q -z conv,tcp || true
  echo
  echo "== HTTP requests =="
  tshark -r "$pcap" -Y 'http.request' -T fields \
    -e frame.number -e ip.src -e ip.dst -e tcp.stream -e http.host -e http.request.method -e http.request.uri \
    | tee "$out/requests.tsv"
  echo
  echo "== HTTP responses =="
  tshark -r "$pcap" -Y 'http.response' -T fields \
    -e frame.number -e ip.src -e ip.dst -e tcp.stream -e http.response.code -e http.content_type -e http.content_length \
    | tee "$out/responses.tsv"
  echo
  echo "== cookies/auth/post fields =="
  tshark -r "$pcap" -Y 'http.cookie || http.authorization || http.file_data || urlencoded-form' -T fields \
    -e frame.number -e tcp.stream -e http.host -e http.request.uri -e http.cookie -e http.authorization -e urlencoded-form.key -e urlencoded-form.value \
    || true
} > "$out/summary.txt" 2>&1

tshark -r "$pcap" --export-objects "http,$out/objects" >/tmp/export-objects.log 2>&1 || true

cut -f4 "$out/requests.tsv" | sort -nu | while read -r s; do
  [ -n "$s" ] || continue
  tshark -r "$pcap" -q -z "follow,tcp,ascii,$s" > "$out/streams/stream-$s.txt" 2>/dev/null || true
done

{
  echo "== exported objects =="
  find "$out/objects" -maxdepth 2 -type f -print0 | sort -z | while IFS= read -r -d '' f; do
    printf "\n-- %s --\n" "$f"
    file "$f"
    stat -c 'size=%s' "$f"
    strings -a -n 4 "$f" | grep -Eai 'FLAG-|flag|ring|zer0|chuck|secret|hidden|where|key|pass' || true
  done
  echo
  echo "== stream hints =="
  grep -RInaE 'FLAG-|flag|ring|zer0|chuck|secret|hidden|where|key|pass|base64|rot|md5|sha1' "$out/streams" "$out/objects" 2>/dev/null || true
} > "$out/artifacts.txt" 2>&1

cat "$out/summary.txt"
cat "$out/artifacts.txt"
