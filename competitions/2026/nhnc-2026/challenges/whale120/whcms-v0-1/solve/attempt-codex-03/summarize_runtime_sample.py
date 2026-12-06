#!/usr/bin/env python3
import hashlib
import json
import re
import sys
from pathlib import Path


def h(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return b""


def main() -> None:
    root = Path(sys.argv[1])
    pub = load(root / "app/config/uov_public.bin")
    priv = load(root / "run/whcms/uov_private.json")
    secret = load(root / "run/whcms/signer_secret")
    text_priv = priv.decode(errors="replace")
    ids = sorted(set(re.findall(r"[0-9a-fA-F]{32}", text_priv)))
    out = {
        "root": str(root),
        "signer_secret_len": len(secret),
        "signer_secret_hex": secret.hex(),
        "signer_secret_ascii": secret.decode(errors="replace"),
        "public_key_len": len(pub),
        "public_key_sha256": h(pub) if pub else "",
        "private_key_len": len(priv),
        "private_key_sha256": h(priv) if priv else "",
        "private_key_32hex_candidates": ids[:20],
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
