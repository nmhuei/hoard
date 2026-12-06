#!/usr/bin/env python3
import argparse
import re
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10356/"


def post(data):
    body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(
        BASE,
        data=body,
        headers={"User-Agent": "codex-ctf-oracle/1.0", "Content-Type": "application/x-www-form-urlencoded"},
    )
    with urllib.request.urlopen(req, timeout=8) as r:
        text = r.read().decode("utf-8", errors="replace")
        return r.status, text


def names(text):
    return re.findall(r"<h2>(.*?)</h2>", text, re.S)


def clean(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def probe(data):
    status, text = post(data)
    ns = [clean(x) for x in names(text)]
    print(f"status={status} len={len(text)} cards={len(ns)} names={ns}")
    print(clean(text)[:1200])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("pairs", nargs="*", help="key=value POST fields")
    args = p.parse_args()
    data = {"search": "search"}
    for pair in args.pairs:
        k, v = pair.split("=", 1)
        data[k] = v
    probe(data)


if __name__ == "__main__":
    main()
