#!/usr/bin/env python3
import os
import re
import sys
import urllib.request

URL = "https://ringzer0ctf.com/challenges/243"


def main() -> int:
    nonce = sys.argv[1] if len(sys.argv) > 1 else "nonce-missing"
    cookie = os.environ.get("RINGZERO_COOKIE", "")
    req = urllib.request.Request(
        URL,
        headers={
            "User-Agent": "Mozilla/5.0 CTF intake",
            "Cookie": cookie,
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = resp.read().decode("utf-8", "replace")
        final_url = resp.geturl()
    print(f"NONCE={nonce}")
    print(f"FINAL_URL={final_url}")
    print(f"STATUS_BODY_LEN={len(body)}")
    for pat in [r"FLAG-[A-Za-z0-9_{}./+=:-]+", r"challenges\.ringzer0ctf\.com[:/][^\s\"'<]+", r"https?://[^\s\"'<]+"]:
        hits = sorted(set(re.findall(pat, body)))
        print(f"PATTERN={pat} COUNT={len(hits)}")
        for hit in hits[:50]:
            print(hit)
    with open("challenge_243.html", "w", encoding="utf-8") as f:
        f.write(body)
    text = re.sub(r"<script.*?</script>", " ", body, flags=re.I | re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.I | re.S)
    text = re.sub(r"<[^>]+>", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    with open("challenge_243.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("WROTE=challenge_243.html challenge_243.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
