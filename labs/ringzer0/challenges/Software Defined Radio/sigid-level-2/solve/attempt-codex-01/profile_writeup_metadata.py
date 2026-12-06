#!/usr/bin/env python3
import html
import json
import re
import urllib.request


USERS = [
    (8551, "mantz"),
    (18915, "Sale134"),
    (21514, "theindian"),
    (22070, "alxbl"),
    (22953, "madness"),
    (14785, "sagefault"),
    (18533, "gdenhez"),
]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ctf-public-profile-recon/1.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")


def compact(s):
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def main():
    api = json.loads(fetch("https://ringzer0ctf.com/api/challenge/writeups/137/50"))
    print("API_USERS")
    for u in api["data"]["users"]:
        print(u["user"])
    print("API_WRITEUPS")
    for cat in api["data"]["categories"]:
        for chal in cat["category"]["challenges"]:
            for w in chal["challenge"].get("writeUps", []):
                print(w["writeUp"])

    for uid, name in USERS:
        url = f"https://ringzer0ctf.com/profile/{uid}/{name}"
        print(f"=== PROFILE {name} {url}")
        try:
            text = fetch(url)
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")
            continue
        rows = re.findall(r"<tr>(.*?)</tr>", text, re.S | re.I)
        for row in rows:
            if "/challenges/wu/137/" not in row and "SigID Level 2" not in row and "sigid" not in row.lower():
                continue
            clean = compact(re.sub(r"<[^>]+>", " ", row))
            hrefs = re.findall(r'href="([^"]+)"', row, re.I)
            print("ROW", clean)
            for href in hrefs:
                print("HREF", href)
        for pat in [
            r"[^\"'>\\s]*sigid[^\"'<\\s]*",
            r"[^\"'>\\s]*137[^\"'<\\s]*\\.pdf",
            r"[^\"'>\\s]*ruby[^\"'<\\s]*",
        ]:
            hits = sorted(set(re.findall(pat, text, re.I)))
            if hits:
                print("HITS", pat, hits[:20])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
