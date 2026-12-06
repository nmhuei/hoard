#!/usr/bin/env bash
set -euo pipefail
nonce="${VERIFY_NONCE:-nc-probe}"
echo "NONCE:${nonce}"
{
  sleep 1
  printf 'PassC0d3\r\n'
  sleep 5
} | nc -v -w 10 challenges.ringzer0ctf.com 10109 | tr -d '\000'
