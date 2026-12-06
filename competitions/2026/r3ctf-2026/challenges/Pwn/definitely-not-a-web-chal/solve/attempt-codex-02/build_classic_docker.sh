#!/usr/bin/env bash
set -euo pipefail

ATTEMPT="/Users/jeromequeck/CTF/competitions/r3ctf-2026/challenges/Pwn/definitely-not-a-web-chal/solve/attempt-codex-02"
CTX="$ATTEMPT/handout_extracted"

export DOCKER_BUILDKIT=0
docker build --platform linux/amd64 -t r3ctf-definitely-not-a-web-chal-codex02-classic "$CTX"
