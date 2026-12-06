#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/../.." && pwd)"
out="${1:-.cache/initramfs}"
rm -rf "$out"
mkdir -p "$out"
cd "$out"
gzip -dc "$root/handout/pwn_3in1/artifacts/initramfs.cpio.gz" | cpio -idm --quiet
