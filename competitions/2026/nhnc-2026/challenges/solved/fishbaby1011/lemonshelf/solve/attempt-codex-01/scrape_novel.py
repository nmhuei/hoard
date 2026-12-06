#!/usr/bin/env python3
import html
import re
from pathlib import Path
from urllib.parse import urljoin

import requests

BASE = "http://chal2.teagod.tech:3000/"
OUT = Path(__file__).with_suffix("").parent / "novel"
OUT.mkdir(exist_ok=True)


def visible_text(page):
    page = re.sub(r"<script.*?</script>", "", page, flags=re.I | re.S)
    page = re.sub(r"<style.*?</style>", "", page, flags=re.I | re.S)
    page = re.sub(r"<br\s*/?>", "\n", page, flags=re.I)
    page = re.sub(r"</(p|h[1-6]|section|div|article|li)>", "\n", page, flags=re.I)
    text = re.sub(r"<[^>]+>", "", page)
    text = html.unescape(text)
    lines = [re.sub(r"\s+", " ", x).strip() for x in text.splitlines()]
    return "\n".join(x for x in lines if x)


def main():
    s = requests.Session()
    index = s.get(urljoin(BASE, "/books/lemontea"), timeout=10).text
    links = sorted(set(re.findall(r'href="(/books/lemontea/chapter/\d+)"', index)), key=lambda x: int(x.rsplit("/", 1)[1]))
    print(f"chapters={links}")
    all_text = []
    for link in links:
        r = s.get(urljoin(BASE, link), timeout=10)
        (OUT / (link.rsplit("/", 1)[1] + ".html")).write_text(r.text, encoding="utf-8", errors="replace")
        text = visible_text(r.text)
        (OUT / (link.rsplit("/", 1)[1] + ".txt")).write_text(text, encoding="utf-8", errors="replace")
        print(f"\n=== {link} status={r.status_code} len={len(r.text)} textlen={len(text)} ===")
        print(text[:2000])
        for m in re.finditer(r"NHNC\{[^}]+\}|[A-Za-z0-9+/=]{24,}|[A-Fa-f0-9]{32,}", text):
            print(f"HIT {m.group(0)}")
        lines = text.splitlines()
        print("line_initials=" + "".join(line[:1] for line in lines if line))
        all_text.append(text)
    joined = "\n".join(all_text)
    (OUT / "all.txt").write_text(joined, encoding="utf-8", errors="replace")
    print("\n=== global checks ===")
    print("NHNC matches:", re.findall(r"NHNC\{[^}]+\}", joined))
    ascii_runs = re.findall(r"[ -~]{8,}", joined)
    print("ascii_runs:")
    for run in ascii_runs[:200]:
        print(run)
    # Try simple acrostics over non-empty lines and paragraphs.
    lines = [x.strip() for x in joined.splitlines() if x.strip()]
    for label, seq in [("first", [x[0] for x in lines]), ("last", [x[-1] for x in lines])]:
        sseq = "".join(seq)
        print(f"{label}_chars_len={len(sseq)}")
        print(sseq[:1000])


if __name__ == "__main__":
    main()
