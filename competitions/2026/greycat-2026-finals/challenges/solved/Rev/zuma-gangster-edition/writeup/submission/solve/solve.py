#!/usr/bin/env python3
"""
Zuma Gangster Edition — Grey Cat 2026 Finals, Rev (1000 pts)

Recovers the flag by decrypting the 80-byte AES-CBC ciphertext embedded in
game.exe, using the known 24-byte Zuma clear-event key and the 16-byte
PBKDF2 salt extracted from the binary.

Usage (inside sandbox/box <challenge-dir>):
  python3 solve.py

Requires: pycryptodome  (pip install pycryptodome)
"""
from __future__ import annotations

from hashlib import pbkdf2_hmac
from pathlib import Path
import re

from Crypto.Cipher import AES

# Path inside the sandbox mount point
EXE = Path("/work/handout/dist-zuma_gangster_edition/game.exe")

# 24-byte key assembled by Zuma clear-event sequence (recovered by beam search)
KEY = bytes.fromhex("000848402820000024a242a40a04a0c04860b02870b40858")


def main() -> None:
    exe = EXE.read_bytes()

    # PBKDF2 parameters (all extracted from static binary offsets)
    salt = exe[0x39D0 : 0x39D0 + 16]   # b"no_LLM_to_help_u"
    iv   = exe[0x39C0 : 0x39C0 + 16]   # 16 zero bytes
    ct   = exe[0x5000 : 0x5000 + 80]   # AES-CBC ciphertext

    # Derive the AES-192 key
    dk = pbkdf2_hmac("sha256", KEY, salt, 0x1E8480, 24)  # 2,000,000 iterations

    # Decrypt and extract flag
    pt = AES.new(dk, AES.MODE_CBC, iv).decrypt(ct)
    m = re.search(rb"grey\{.*?\}", pt)
    if not m:
        raise SystemExit("flag not found — check key/salt/offsets")
    print(m.group(0).decode())


if __name__ == "__main__":
    main()
