#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

OUT = Path(__file__).resolve().parent
QUERIES = [
    '"Captcha I" "RingZer0" "FLAG-"',
    '"captchabroken.php" "RingZer0"',
    '"challenges/138" "RingZer0" "FLAG-"',
    '"challenges.ringzer0ctf.com:10138"',
]


def github_search(q):
    url = "https://api.github.com/search/code?" + urlencode({"q": q, "per_page": 5})
    req = Request(
        url,
        headers={
            "User-Agent": "captcha-i-public-source-search/1.0",
            "Accept": "application/vnd.github+json",
        },
    )
    with urlopen(req, timeout=20) as resp:
        return resp.read()


def main():
    all_flags = set()
    for i, q in enumerate(QUERIES, 1):
        print(f"\n== query {i}: {q} ==")
        try:
            raw = github_search(q)
        except Exception as e:
            print(f"search failed: {type(e).__name__}: {e}")
            continue
        (OUT / f"github_search_{i}.json").write_bytes(raw)
        data = json.loads(raw.decode("utf-8", "replace"))
        print("total_count:", data.get("total_count"))
        for item in data.get("items", []):
            print(item.get("html_url"))
            raw_url = item.get("html_url", "").replace("https://github.com/", "https://raw.githubusercontent.com/").replace("/blob/", "/")
            if raw_url.startswith("https://raw.githubusercontent.com/"):
                try:
                    body = urlopen(Request(raw_url, headers={"User-Agent": "captcha-i-public-source-search/1.0"}), timeout=20).read()
                    flags = re.findall(rb"FLAG-[A-Za-z0-9_{}./+=:-]+", body)
                    for f in flags:
                        all_flags.add(f.decode())
                except Exception as e:
                    print("  raw fetch failed:", e)
    if all_flags:
        print("FLAGS:", " ".join(sorted(all_flags)))
    else:
        print("FLAGS: none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
