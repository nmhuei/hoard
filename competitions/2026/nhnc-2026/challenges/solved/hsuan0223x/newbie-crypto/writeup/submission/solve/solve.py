#!/usr/bin/env python3
"""newbie-crypto (hsuan0223x, NHNC 2026) — AES-CTR nonce-reuse solver.

Standalone: reads directly from ../../../handout/chal.zip (dist/chall.py + dist/output.txt),
recovers the reused CTR keystream from the known guest-ticket plaintexts, and decrypts the
admin ticket containing the flag. No key/service access needed.

Usage: python3 solve.py
"""
import ast
import io
import json
import re
import zipfile
from pathlib import Path

HANDOUT_ZIP = Path(__file__).resolve().parents[3] / "handout" / "chal.zip"


def encode_ticket(ticket):
    return json.dumps(ticket, separators=(",", ":")).encode()


def make_guest_ticket(name, seat):
    return encode_ticket(
        {
            "event": "modern-crypto-101",
            "role": "guest",
            "name": name,
            "seat": seat,
            "note": "enjoy the workshop",
        }
    )


def recover_attendees(chall_src):
    tree = ast.parse(chall_src)
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "ATTENDEES":
                    return ast.literal_eval(node.value)
    raise RuntimeError("ATTENDEES not found in chall.py")


def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def main():
    with zipfile.ZipFile(HANDOUT_ZIP) as zf:
        chall_src = zf.read("dist/chall.py").decode()
        output_txt = zf.read("dist/output.txt").decode()

    values = {}
    for line in output_txt.splitlines():
        m = re.match(r"(guest_cipher_\d+|admin_cipher) = ([0-9a-f]+)$", line)
        if m:
            values[m.group(1)] = bytes.fromhex(m.group(2))

    streams = []
    for i, (name, seat) in enumerate(recover_attendees(chall_src)):
        pt = make_guest_ticket(name, seat)
        ct = values[f"guest_cipher_{i}"]
        streams.append(xor_bytes(ct, pt))

    max_len = max(map(len, streams))
    stream = bytearray(b"?" * max_len)
    for pos in range(max_len):
        known = {s[pos] for s in streams if pos < len(s)}
        if len(known) == 1:
            stream[pos] = known.pop()

    admin = xor_bytes(values["admin_cipher"], stream)
    print(admin.decode())
    m = re.search(rb"NHNC\{[^}]+\}", admin)
    if m:
        print("FLAG=" + m.group(0).decode())
    else:
        raise SystemExit("flag pattern not found")


if __name__ == "__main__":
    main()
