#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

python3 solve/attempt-codex-02/extract_whws_inner.py \
  --bin solve/attempt-codex-03/work/dist-extract/dist/bin/whws \
  --outdir solve/attempt-codex-03/whws_inner \
  | tee solve/attempt-codex-03/whws_inner_extract.out
