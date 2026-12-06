#!/usr/bin/env python3
import html
import os
import re

ROOT = os.path.dirname(__file__)
SRC = os.path.join(ROOT, "writeup_profile_probe")


def main():
    for name in sorted(os.listdir(SRC)):
        path = os.path.join(SRC, name)
        data = open(path, "rb").read().decode("utf-8", "replace")
        if "challenges/wu/333" not in data and "Let's Get Scwhifty" not in data:
            continue
        print("FILE", path)
        for m in re.finditer(r'<a\s+href="(/challenges/wu/333/\?doc=(\d+))">([^<]+)</a>', data, re.I):
            print("WRITEUP", m.group(2), html.unescape(m.group(3)).strip(), "href", m.group(1))
        for m in re.finditer(r".{0,180}(?:Let's Get Scwhifty|/challenges/wu/333|doc=12326|doc=12721|doc=12728).{0,240}", data, re.I | re.S):
            print("SNIP", re.sub(r"\s+", " ", html.unescape(m.group(0)))[:520])


if __name__ == "__main__":
    main()
