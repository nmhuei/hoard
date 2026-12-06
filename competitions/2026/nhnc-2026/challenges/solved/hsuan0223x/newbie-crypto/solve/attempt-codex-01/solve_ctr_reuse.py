#!/usr/bin/env python3
import ast
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "solve" / "attempt-codex-01" / "extracted" / "dist"
OUT = DIST / "output.txt"
CHALL = DIST / "chall.py"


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


def recover_attendees():
    src = CHALL.read_text()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "ATTENDEES":
                    return ast.literal_eval(node.value)
    raise RuntimeError("ATTENDEES not found")


def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def main():
    values = {}
    for line in OUT.read_text().splitlines():
        m = re.match(r"(guest_cipher_\d+|admin_cipher) = ([0-9a-f]+)$", line)
        if m:
            values[m.group(1)] = bytes.fromhex(m.group(2))

    streams = []
    for i, (name, seat) in enumerate(recover_attendees()):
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
