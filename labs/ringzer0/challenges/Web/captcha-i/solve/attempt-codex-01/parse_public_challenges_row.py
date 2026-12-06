#!/usr/bin/env python3
import re
import sys
from html import unescape
from pathlib import Path

OUT = Path(__file__).resolve().parent
BODY = OUT / "writeup_surface_6.body"


def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def main():
    text = BODY.read_text(errors="replace")
    for needle in ["Captcha I", "challenges/138", "10138", "619"]:
        print(f"{needle}: {text.find(needle)}")
    pos = text.find("/challenges/138")
    if pos == -1:
        return 1
    snippet = text[max(0, pos - 2000) : pos + 3000]
    (OUT / "public_challenges_captcha_i_context.html").write_text(snippet)
    print("--- html context ---")
    print(snippet)
    print("--- text context ---")
    print(unescape(strip_tags(snippet)))
    print("--- links near context ---")
    for href, label in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', snippet, re.I | re.S):
        print(href, "=>", unescape(strip_tags(label)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
