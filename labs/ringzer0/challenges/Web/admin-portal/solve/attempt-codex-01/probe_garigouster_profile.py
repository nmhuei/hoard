#!/usr/bin/env python3
import re
import urllib.parse
import urllib.request

URL = "https://ringzer0ctf.com/profile/646/garigouster"
text = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "ctf-recon-codex/1.0"}), timeout=25).read().decode("utf-8", "replace")
print("len", len(text))
for needle in ("Admin Portal", "RZTOC-l104", "l104", "writeup", "FLAG-"):
    idx = text.find(needle)
    print("needle", needle, idx)
    if idx >= 0:
        print(re.sub(r"\\s+", " ", text[max(0, idx-1000):idx+1500])[:3000])
links = re.findall(r'''href=["']([^"']+)["'][^>]*>(.*?)</a>''', text, re.I | re.S)
for href, label in links:
    clean = re.sub(r"<[^>]+>", " ", label)
    clean = re.sub(r"\\s+", " ", clean).strip()
    if any(x in href.lower() + clean.lower() for x in ("104", "admin", "rztoc", "write", "pdf", "wu")):
        print("LINK", urllib.parse.urljoin(URL, href), clean)
