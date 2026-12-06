#!/usr/bin/env python3
import html
import re
from urllib.parse import quote_from_bytes

import requests

BASE = "http://challenges.ringzer0ctf.com:10191/"


def clean(text):
    text = html.unescape(text)
    return re.sub(r"<[^>]*>", "\n", text)


def post_raw(label, body, ctype="application/x-www-form-urlencoded"):
    r = requests.post(BASE, data=body, headers={"Content-Type": ctype}, timeout=10)
    print(f"\n== {label} status={r.status_code} len={len(r.content)} ==")
    txt = clean(r.text)
    idx = txt.find("---------------------------------------")
    print(txt[idx-200:idx+2000] if idx >= 0 else txt[-2500:])


def main():
    programs = {
        "debug": b"\x17\n",
        "put_debug": b"\x19\xf0\x48\n\x17\n",
        "ascii_hex_debug": b"17\n",
        "percent_text_debug": b"%17%0a",
    }
    for name, prog in programs.items():
        post_raw(name + "_urlencoded", "opcode=" + quote_from_bytes(prog))
        post_raw(name + "_latin1", b"opcode=" + prog)
    # Also try GET because the statement says "Use url encoding to send your payload".
    for name, prog in programs.items():
        url = BASE + "?opcode=" + quote_from_bytes(prog)
        r = requests.get(url, timeout=10)
        print(f"\n== GET {name} status={r.status_code} len={len(r.content)} ==")
        txt = clean(r.text)
        idx = txt.find("---------------------------------------")
        print(txt[idx-200:idx+2000] if idx >= 0 else txt[-2000:])


if __name__ == "__main__":
    main()
