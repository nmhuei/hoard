#!/usr/bin/env python3
import re
import urllib.request

url = "https://ringzer0ctf.com/home/api"
body = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "ctf-workspace-readonly-intake"}), timeout=20).read().decode("utf-8", "replace")
for m in re.finditer(r"https://ringzer0ctf\\.com/api/[^\\s<]+", body):
    print(m.group(0))
print("--- challenge mentions ---")
for term in ["api/challenges", "api/category", "challenge"]:
    i = body.lower().find(term.lower())
    if i >= 0:
        print(body[max(0, i - 300):i + 700].replace("\n", " ")[:1200])
