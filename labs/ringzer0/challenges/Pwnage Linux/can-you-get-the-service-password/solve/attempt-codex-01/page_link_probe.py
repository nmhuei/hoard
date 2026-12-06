#!/usr/bin/env python3
import re
import urllib.request

URL = "https://ringzer0ctf.com/challenges/109"
req = urllib.request.Request(URL, headers={"User-Agent": "ctf-workspace-readonly-intake"})
with urllib.request.urlopen(req, timeout=20) as r:
    body = r.read().decode("utf-8", "replace")
print(f"status-page-len={len(body)}")
for pat in [
    r'https?://[^"\\\']+',
    r'href=["\\\']([^"\\\']+)["\\\']',
    r'06ca482245c6435f2b13ee56e19762e5[^<"\\\']*',
    r'FLAG-[A-Za-z0-9_{}\\-]+',
]:
    print(f"--- pattern {pat} ---")
    for m in re.findall(pat, body):
        s = m if isinstance(m, str) else m[0]
        if "ringzer0" in s or "download" in s.lower() or "06ca" in s or "FLAG-" in s:
            print(s[:500])
