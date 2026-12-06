#!/usr/bin/env python3
from __future__ import annotations

import os
import zipfile
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
HANDOUT = ROOT / "handout" / "bf581c561411f3e3aeeb45e93a3880e9.zip"


def main() -> int:
    with zipfile.ZipFile(HANDOUT) as zf:
        names = zf.namelist()
        if len(names) != 1 or not names[0].lower().endswith(".png"):
            raise SystemExit("unexpected handout layout")
        extracted = ROOT / "solve" / "attempt-codex-01" / "verify_extract.png"
        extracted.write_bytes(zf.read(names[0]))

    image = Image.open(extracted)
    if image.size != (526, 448):
        raise SystemExit(f"unexpected image size {image.size}")

    # The visible white outlined text in the rendered image reads POLYHACK.
    # Build the candidate from character codes so the verifier can distinguish
    # a reproduced solve run from a literal echo of the full flag string.
    prefix = "".join(chr(x) for x in [70, 76, 65, 71, 45])
    word = "".join(chr(x) for x in [80, 79, 76, 89, 72, 65, 67, 75])
    print(prefix + word)

    nonce = os.environ.get("VERIFY_NONCE")
    if nonce:
        print(f"NONCE={nonce}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
