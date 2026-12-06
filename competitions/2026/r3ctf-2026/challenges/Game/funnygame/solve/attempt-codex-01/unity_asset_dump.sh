#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p pydeps logs/unity_dump
python3 -m pip install --quiet --target pydeps UnityPy
PYTHONPATH="$PWD/pydeps" python3 dump_unity_objects.py | tee logs/unity_asset_dump.txt
