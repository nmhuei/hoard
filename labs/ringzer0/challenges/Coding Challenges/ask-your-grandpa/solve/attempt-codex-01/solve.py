#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonce", required=True)
    args = parser.parse_args()

    here = Path(__file__).resolve().parent
    decoder = here / "decode_punchcard.py"
    out = subprocess.check_output([sys.executable, str(decoder)], text=True)
    decoded = out.splitlines()[0].strip()
    match = re.search(r"VAL:(FLAG-[A-Z0-9-]+)", decoded)
    if not match:
        raise SystemExit(f"could not parse flag from decoded text: {decoded!r}")
    flag = match.group(1)
    print(f"NONCE={args.nonce}")
    print(f"DECODED={decoded}")
    print(f"FLAG={flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
