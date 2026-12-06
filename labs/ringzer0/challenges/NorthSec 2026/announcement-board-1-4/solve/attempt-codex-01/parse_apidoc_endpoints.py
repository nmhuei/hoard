#!/usr/bin/env python3
import html
import re
import urllib.request

url = "https://ringzer0ctf.com/apidoc"
body = urllib.request.urlopen(url, timeout=10).read().decode("utf-8", "replace")
text = html.unescape(re.sub(r"<[^>]+>", "\n", body))
text = re.sub(r"\n{3,}", "\n\n", text)

for line in text.splitlines():
    if re.search(r"\b/api\b|challenge|apikey|username|flag|spawn", line, re.I):
        s = " ".join(line.split())
        if s:
            print(s[:220])

print("=== URL-ish tokens ===")
for m in sorted(set(re.findall(r"/api/[A-Za-z0-9_?&=/.-]+|/api\b|/challenges/[0-9]+", body))):
    print(html.unescape(m))
