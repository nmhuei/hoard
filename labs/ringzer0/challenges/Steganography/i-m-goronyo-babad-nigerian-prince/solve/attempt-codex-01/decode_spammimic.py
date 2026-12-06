#!/usr/bin/env python3
from __future__ import annotations

import html
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
OUT = Path(__file__).resolve().with_name("decode_spammimic.out")


def extract_spam() -> str:
    text = README.read_text()
    m = re.search(r">\s*(Dear .*?)\n\n## Handout", text, re.S)
    if not m:
        raise SystemExit("could not find quoted spam block in README")
    lines = []
    for line in m.group(1).splitlines():
        line = re.sub(r"^>\s?", "", line)
        lines.append(line)
    return "\n".join(lines).strip()


def decode_spam(spam: str) -> str:
    data = urllib.parse.urlencode({"cyphertext": spam}).encode()
    req = urllib.request.Request(
        "https://www.spammimic.com/decode.cgi",
        data=data,
        headers={
            "User-Agent": "Mozilla/5.0 (CTF local reproducibility script)",
            "Content-Type": "application/x-www-form-urlencoded",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = resp.read().decode("utf-8", "replace")
    OUT.write_text(body)
    plain = re.sub(r"<[^>]+>", "\n", body)
    plain = html.unescape(plain)
    lines = [ln.strip() for ln in plain.splitlines() if ln.strip()]
    vals = re.findall(r'name=plaintext value="([^"]*)"', body)
    if vals:
        return html.unescape(vals[0])
    raise SystemExit("could not parse decoded plaintext")


def to_flag(decoded: str) -> str:
    decoded = decoded.strip()
    if decoded.startswith("FLAG-"):
        return decoded
    m = re.fullmatch(r"the flag is (.+)", decoded, re.I)
    if m:
        return "FLAG-" + m.group(1).strip()
    raise SystemExit(f"decoded text did not match expected flag phrase: {decoded!r}")


def main() -> int:
    spam = extract_spam()
    decoded = decode_spam(spam)
    print(to_flag(decoded))
    return 0


if __name__ == "__main__":
    sys.exit(main())
