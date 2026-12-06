#!/usr/bin/env python3
import re
from html import unescape
from pathlib import Path

BASE = Path(__file__).resolve().parent
WRITEUPS = BASE / "ringzer0_public_surfaces" / "https_ringzer0ctf.com_writeups.body"
CH297 = BASE / "ringzer0_public_surfaces" / "https_ringzer0ctf.com_challenges_297.body"


def clean(s):
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", unescape(s)).strip()


def main():
    html = WRITEUPS.read_text(errors="replace")
    links = []
    for m in re.finditer(r'href="(/challenges/wu/(\d+)/\?doc=(\d+))"[^>]*>(.*?)</a>', html, re.S):
        links.append((int(m.group(2)), int(m.group(3)), clean(m.group(4)), m.group(1)))
    print(f"writeup_links={len(links)}")
    for row in links:
        if row[0] == 297 or "297" in row[2]:
            print("MATCH297", row)
    for row in links[:40]:
        print("HEAD", row)
    print("ids_280_310")
    for row in links:
        if 280 <= row[0] <= 310:
            print(row)

    ch = CH297.read_text(errors="replace")
    print("challenge297_page_markers")
    for pat in [
        r"(?i).{0,120}(?:login|invalid|hacking skill|APT|itgovernance|flag|FLAG-|writeup).{0,200}",
        r"/challenges/wu/[^\"'<>\s]+",
        r"name=\"[^\"]+\"",
        r"action=\"[^\"]*\"",
    ]:
        seen = set()
        for m in re.finditer(pat, ch, re.S):
            s = clean(m.group(0))
            if s not in seen:
                seen.add(s)
                print("CH297", s[:500])
            if len(seen) >= 20:
                break


if __name__ == "__main__":
    main()
