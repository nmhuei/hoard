#!/usr/bin/env python3
import json
import re
from urllib.parse import urljoin

import requests

ROOT = "https://ringzer0ctf.com"
API = ROOT + "/api/challenge/writeups/327"

s = requests.Session()
s.headers.update({"User-Agent": "ctf-workspace-readonly-recon"})

api = s.get(API, timeout=15)
print("api", api.status_code, api.headers.get("content-type"), len(api.content))
data = api.json()
users = data.get("data", {}).get("users", [])
print("users", len(users))

for u in users:
    user = u["user"]
    uid = user["id"]
    name = user["username"]
    print(f"== user {uid} {name}")
    profile_urls = [
        f"{ROOT}/profile/{uid}/{name}",
        f"{ROOT}/profile/{uid}",
        f"{ROOT}/users/{uid}",
    ]
    seen_links = set()
    for url in profile_urls:
        r = s.get(url, timeout=12, allow_redirects=True)
        print("profile", url, "->", r.status_code, r.url, r.headers.get("content-type"), len(r.content))
        text = r.text
        for href in re.findall(r'href=["\']([^"\']+)["\']', text, flags=re.I):
            full = urljoin(r.url, href)
            if any(x in full.lower() for x in ["write", "327", "beyond", "download"]):
                seen_links.add(full)
        snippets = re.findall(r"(.{0,80}(?:Beyond Reality|327|write.?up|Write.?Up).{0,120})", text, flags=re.I | re.S)
        for snip in snippets[:5]:
            print("snippet", re.sub(r"\s+", " ", snip)[:240])
    for link in sorted(seen_links):
        print("link", link)
