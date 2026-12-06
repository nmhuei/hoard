#!/usr/bin/env python3
import re
import urllib.request

BASE = "https://ringzer0ctf.com"
WRITEUP_IDS = [492, 1061, 1163]
CHAL_ID = 104

def get(url, limit=200000):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-recon-codex/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = resp.read(limit)
        return resp.status, resp.geturl(), resp.headers.get("content-type"), data.decode("utf-8", "replace")

def summarize(url, text, status, final, ctype):
    title = re.search(r"<title>(.*?)</title>", text, re.I | re.S)
    print(f"=== {url}\nstatus={status} final={final} type={ctype} len={len(text)} title={(title.group(1).strip() if title else '')}")
    links = sorted(set(re.findall(r'''(?:href|src)=["']([^"']+)["']''', text, re.I)))
    interesting = [l for l in links if any(x in l.lower() for x in ("write", "challenge", "download", "api", "104", "492", "1061", "1163", "admin", "portal"))]
    print("interesting_links=", interesting[:80])
    forms = re.findall(r"<form[\\s\\S]{0,1200}?</form>", text, re.I)
    print("forms_count=", len(forms))
    for form in forms[:3]:
        print(re.sub(r"\\s+", " ", form)[:1000])
    for needle in ("Admin Portal", "Username Password", "writeup", "download", "FLAG-"):
        idx = text.lower().find(needle.lower())
        print(f"needle {needle!r} idx={idx}")
        if idx >= 0:
            print(re.sub(r"\\s+", " ", text[max(0, idx-300):idx+700])[:1200])

seed_urls = [
    f"{BASE}/api",
    f"{BASE}/api/",
    f"{BASE}/api/docs",
    f"{BASE}/tools",
    f"{BASE}/challenges/writeups/{CHAL_ID}",
    f"{BASE}/api/challenge/writeups/{CHAL_ID}",
]
for wid in WRITEUP_IDS:
    seed_urls += [
        f"{BASE}/writeup/{wid}",
        f"{BASE}/writeups/{wid}",
        f"{BASE}/writeup/view/{wid}",
        f"{BASE}/writeups/view/{wid}",
        f"{BASE}/writeup/download/{wid}",
        f"{BASE}/writeups/download/{wid}",
        f"{BASE}/download/writeup/{wid}",
        f"{BASE}/api/writeup/{wid}",
        f"{BASE}/api/writeup/info/{wid}",
        f"{BASE}/api/writeup/download/{wid}",
        f"{BASE}/api/writeups/{wid}",
    ]

seen = set()
for url in seed_urls:
    if url in seen:
        continue
    seen.add(url)
    try:
        status, final, ctype, text = get(url)
    except Exception as exc:
        print(f"=== {url}\nERROR {type(exc).__name__}: {exc}")
        continue
    if ctype and "json" in ctype:
        print(f"=== {url}\nstatus={status} final={final} type={ctype} len={len(text)}")
        print(text[:3000])
        continue
    summarize(url, text, status, final, ctype)
