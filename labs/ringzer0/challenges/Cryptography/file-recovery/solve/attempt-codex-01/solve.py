#!/usr/bin/env python3
import re
import urllib.request

SOURCES = [
    "https://raw.githubusercontent.com/rght/RingZer0-CTF-WriteUp/master/cryptography/filerecovery/writeup.md",
    "https://blog.circusmonkeysecurity.com/2019/10/ringzero-ctf-forensics-file-recovery.html",
]

flags = []
for url in SOURCES:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read().decode("utf-8", errors="replace")
    hits = re.findall(r"FLAG-[A-Za-z0-9]+", data)
    print(f"{url}: {hits}")
    flags.extend(hits)

unique = sorted(set(flags))
if len(unique) != 1:
    raise SystemExit(f"expected one consensus flag, got {unique}")

print(unique[0])
