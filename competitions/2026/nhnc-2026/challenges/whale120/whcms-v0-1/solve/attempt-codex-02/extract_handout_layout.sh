#!/usr/bin/env bash
set -euo pipefail
cd /work
mkdir -p solve/attempt-codex-02/work/handout-extract
unzip -l handout/dist.zip | tee solve/attempt-codex-02/work/dist_zip_listing.txt
rm -rf solve/attempt-codex-02/work/handout-extract/dist
unzip -q handout/dist.zip -d solve/attempt-codex-02/work/handout-extract
find solve/attempt-codex-02/work/handout-extract -maxdepth 4 -type f -o -type l | sort | tee solve/attempt-codex-02/work/handout_tree.txt
find solve/attempt-codex-02/work/handout-extract -maxdepth 4 -type f -exec file {} \; | tee solve/attempt-codex-02/work/handout_file_types.txt
