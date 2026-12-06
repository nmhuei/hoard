#!/usr/bin/env python3
import html
import re
from urllib.parse import quote_from_bytes

import requests

BASE = "http://challenges.ringzer0ctf.com:10191/"

PROGRAMS = {
    "debug": b"\x17\n",
    "put48_debug": b"\x19\xf0\x48\n\x17\n",
    "clear_debug": b"\x16\xf0\n\x17\n",
    "invalid_warning": b"\x99\n",
}


def clean(t):
    t = html.unescape(t)
    t = re.sub(r"<[^>]+>", "\n", t)
    return re.sub(r"\n\s*\n+", "\n", t)


def main():
    for name, payload in PROGRAMS.items():
        assert b"\x00" not in payload
        for mode in ("decoded", "literal"):
            enc = quote_from_bytes(payload)
            body = "opcode=" + (requests.utils.quote(enc, safe="") if mode == "literal" else enc)
            r = requests.post(BASE, data=body, headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=10)
            print(f"\n== {name} {mode} status={r.status_code} len={len(r.content)} body={body!r} ==")
            print(clean(r.text)[-2000:])


if __name__ == "__main__":
    main()
