#!/usr/bin/env python3
from pathlib import Path
from urllib.request import Request, urlopen

url = "https://ringzer0ctf.com/challenges/31"
out = Path(__file__).with_name("challenge31.html")
req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urlopen(req, timeout=20) as r:
    data = r.read()
out.write_bytes(data)
print(f"wrote {out} bytes={len(data)}")
