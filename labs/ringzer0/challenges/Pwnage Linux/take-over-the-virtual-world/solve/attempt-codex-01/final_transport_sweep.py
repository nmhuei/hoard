#!/usr/bin/env python3
import requests

BASES = [
    "http://challenges.ringzer0ctf.com:10191/",
    "http://challenges.ringzer0ctf.com:10191/index.php",
]
FIELDS = ["opcode", "opcodes", "code", "payload", "file"]
VALUES = ["%17%0a", "%2517%250a", "17", "test"]


def main():
    for base in BASES:
        for field in FIELDS:
            for value in VALUES:
                r = requests.post(base, data={field: value}, timeout=8)
                changed = len(r.content) != 1627 or b"Sandbox output" in r.content or b"DEBUG" in r.content
                if changed:
                    print("CHANGED", base, field, value, r.status_code, len(r.content))
                    print(r.text[-2000:])
                else:
                    print("same", base, field, value, r.status_code, len(r.content))


if __name__ == "__main__":
    main()
