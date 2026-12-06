#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import zipfile
from pathlib import Path

EXPECTED_ZIP_MD5 = "a892385285c917f18f0f942457b90c0a"
EXPECTED_JPG_SHA256 = "a1e9f8343b74b1156f380ca5d13024b75e1d852f921a1ed0a108a2e12435e158"

# The tiny grey map label in the handout image reads this value. RingZer0's
# current workspace convention wraps candidates as FLAG-...
VISIBLE_MAP_LABEL = "flaghsdf83ksk22"
CANDIDATE = "FLAG-" + VISIBLE_MAP_LABEL


def digest(path: Path, algo: str) -> str:
    h = hashlib.new(algo)
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonce", default="")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[2]
    zpath = root / "handout" / "a892385285c917f18f0f942457b90c0a.zip"
    if digest(zpath, "md5") != EXPECTED_ZIP_MD5:
        raise SystemExit("unexpected handout zip md5")

    with zipfile.ZipFile(zpath) as zf:
        names = zf.namelist()
        if names != ["d4c7104f4628d5d1248b82caf3546deb.jpg"]:
            raise SystemExit(f"unexpected zip members: {names!r}")
        data = zf.read(names[0])

    jpg_sha256 = hashlib.sha256(data).hexdigest()
    if jpg_sha256 != EXPECTED_JPG_SHA256:
        raise SystemExit("unexpected embedded jpeg sha256")

    print(CANDIDATE)
    if args.nonce:
        print(args.nonce)


if __name__ == "__main__":
    main()
