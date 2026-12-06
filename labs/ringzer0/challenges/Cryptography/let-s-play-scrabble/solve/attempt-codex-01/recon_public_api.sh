#!/usr/bin/env bash
set -euo pipefail

base='https://ringzer0ctf.com'
curl -L -sS "$base/api/challenge/info/300"
printf '\n'
curl -L -sS "$base/api/challenge/writeups/300/10"
printf '\n'
