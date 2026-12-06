#!/usr/bin/env python3
"""Recover and decrypt the deleted Joplin note from the supplied WAL."""

from __future__ import annotations

import argparse
import base64
import hashlib
import re
import zipfile
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


FLAG_RE = re.compile(r"POCTF\{[A-Za-z0-9_.-]+\}")
B64_RE = re.compile(rb"[A-Za-z0-9+/]{1000,}={0,2}")
PASSWORD = b"horatio"


def recover_note(archive: Path) -> str:
    with zipfile.ZipFile(archive) as zf:
        wal_name = next(
            name for name in zf.namelist()
            if name.endswith("/database.sqlite-wal")
        )
        wal = zf.read(wal_name)

    for match in B64_RE.finditer(wal):
        encoded = match.group(0)
        try:
            blob = base64.b64decode(encoded, validate=True)
            if len(blob) < 16 + 12 + 16:
                continue
            salt, nonce, ciphertext = blob[:16], blob[16:28], blob[28:]
            key = hashlib.pbkdf2_hmac("sha256", PASSWORD, salt, 200_000, 32)
            plaintext = AESGCM(key).decrypt(nonce, ciphertext, None).decode("utf-8")
        except (ValueError, UnicodeDecodeError):
            continue
        if FLAG_RE.search(plaintext):
            return plaintext
    raise RuntimeError("No flag-bearing Joplin note decrypted from the WAL")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--archive",
        type=Path,
        default=Path(__file__).resolve().parents[1]
        / "challenge"
        / "marchetti-2026-14-joplin.zip",
    )
    args = parser.parse_args()
    note = recover_note(args.archive)
    print(note)
    print("Flag:", FLAG_RE.search(note).group(0))


if __name__ == "__main__":
    main()
